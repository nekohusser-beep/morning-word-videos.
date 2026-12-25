#!/usr/bin/env python3
"""Feeder robot: keeps every Buffer channel topped up from the queue, no laptop, no Claude.

Queue = one JSON file per video in queue/ready/  (see queue/README.md for the format).
Each run:
  1. counts what is already scheduled per channel in Buffer
  2. posts the next ready items (soonest due first) to every channel that has room (CAP per channel)
  3. moves an item to queue/posted/ once all its channels are in, with the Buffer post ids
  4. moves items whose due time already passed to queue/stale/
  5. prints a stock report; LOW STOCK when fewer than LOW days of long videos are left

  python3 tools/feeder.py [--dry-run]
Env: BUFFER_API_KEY (secret), CAP (default 10 = Buffer free), LOW (default 3)
"""
import argparse, datetime as dt, glob, json, os, shutil, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(__file__))
from buffer import gql, ORG, CHANNELS, POST_FIELDS  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "social-pack"))
from captions import adapt_card  # noqa: E402  TikTok/Instagram captions (Nov 29 2026)

ET = ZoneInfo("America/New_York")
CAP = int(os.environ.get("CAP", "10"))
LOW = int(os.environ.get("LOW", "3"))
YT_JOBS = "tools/yt-push/uploads/bp"  # YouTube cards go by yt-push, not Buffer (see yt_job)
YT_AHEAD = dt.timedelta(days=int(os.environ.get("YT_AHEAD_DAYS", "3")))
EXTRA = "queue/channels.json"  # optional extra channels, e.g. {"facebook": "<buffer channel id>"}
if os.path.exists(EXTRA):
    CHANNELS.update(json.load(open(EXTRA)))

COUNT = """query($org: OrganizationId!, $ch: [ChannelId!]) {
  posts(first: 100, input: {organizationId: $org, filter: {channelIds: $ch, status: [scheduled]}}) {
    edges { node { id } } } }"""


def scheduled(ch_id):
    d = gql(COUNT, {"org": ORG, "ch": [ch_id]})
    return len(d["posts"]["edges"] or [])


def meta_for(name, c):
    if name == "youtube":
        return {"youtube": {"title": c.get("title") or c["text"].splitlines()[0][:100], "categoryId": "22",
                            "privacy": "public", "madeForKids": False, "notifySubscribers": True,
                            "isAiGenerated": True}}
    if name == "tiktok":
        return {"tiktok": {"isAiGenerated": True}}
    if name == "instagram":
        return {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}
    if name == "facebook":
        return {"facebook": {"type": "reel"}}
    return {}


def post(name, item, c):
    inp = {"channelId": CHANNELS[name], "text": c["text"].rstrip("\u200b"), "schedulingType": "automatic",
           "mode": "customScheduled", "dueAt": item["due"],
           "assets": [{"video": {"url": c.get("video", item["video"])}}], "metadata": meta_for(name, c)}
    d = gql("mutation($i: CreatePostInput!) { createPost(input: $i) { " + POST_FIELDS + " } }", {"i": inp})
    r = d["createPost"]
    if "post" not in r:
        raise RuntimeError(r.get("message", json.dumps(r)))
    return r["post"]["id"]


def item_iq(item):
    return str((item.get("iqvid") or {}).get("run") or "")


def yt_job(f, item, c):
    """Nov 28 2026 fix: Buffer allows only 2 YouTube posts a day on this channel and counts our own
    uploads (long videos, extra Shorts) toward it, so cards kept failing with 'daily posting limit'.
    YouTube cards now become yt-push upload jobs (yt-upload.yml uploads them private with publishAt)."""
    utc = dt.datetime.fromisoformat(item["due"]).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:00Z")
    base = os.path.basename(f)[:-5]
    job = {"video_url": c.get("video", item["video"]), "title": c.get("title") or c["text"].splitlines()[0][:100],
           "description": c["text"], "tags": c["tags"],
           "category_id": "22", "language": "en", "publish_at_utc": utc, "made_for_kids": False, "synthetic": True,
           "iqvid_source": "card_tags run %s" % item["iqvid"]["run"]}
    os.makedirs(YT_JOBS, exist_ok=True)
    out = os.path.join(YT_JOBS, "%s-%s.json" % (utc[:10], base))
    json.dump(job, open(out, "w"), ensure_ascii=False, indent=1)
    return "yt-push:" + os.path.basename(out)


def voice_ok(f, it):
    """VOICE GATE (HARD, Neko Dec 25 2026): the card's video is voice-gated before it goes to ANY channel.
    A FAIL moves the card to queue/held/ with the reason; it is re-voiced, not posted."""
    g = it.get("voice_gate") or {}
    if g.get("pass"):
        return True
    import urllib.request, tempfile
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice-gate"))
    from check import gate_video
    tmp = os.path.join(tempfile.gettempdir(), "card-gate.mp4")
    try:
        import time
        for n in range(4):  # the video host sometimes answers 503 (busy); wait and try again
            try:
                data = urllib.request.urlopen(urllib.request.Request(it["video"], headers={"User-Agent": "feeder"}), timeout=300).read()
                break
            except Exception:
                if n == 3:
                    raise
                time.sleep(15 * (n + 1))
        open(tmp, "wb").write(data)
        ok, why = gate_video(tmp, label=os.path.basename(f))
    except Exception as e:
        print("[VOICE GATE] could not check", os.path.basename(f), e, "; tries again next run")
        return False
    it["voice_gate"] = {"pass": ok, "why": why}
    print("[VOICE GATE]", "PASS" if ok else "FAIL", os.path.basename(f), why)
    if not ok:
        os.makedirs("queue/held", exist_ok=True)
        json.dump(it, open(f.replace("queue/ready/", "queue/held/"), "w"), indent=1)
        os.remove(f)
        return False
    json.dump(it, open(f, "w"), indent=1)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    for d in ("queue/ready", "queue/posted", "queue/stale"):
        os.makedirs(d, exist_ok=True)
    now = dt.datetime.now(ET)
    room = {n: CAP - scheduled(i) for n, i in CHANNELS.items() if n != "youtube"}
    print("room per channel:", room)
    files = []
    for f in glob.glob("queue/ready/*.json"):
        it = json.load(open(f))
        files.append((dt.datetime.fromisoformat(it["due"]), f, it))
    files.sort()
    for due, f, it in files:
        if due <= now + dt.timedelta(minutes=20):
            print("STALE", f)
            if not a.dry_run:
                shutil.move(f, f.replace("queue/ready/", "queue/stale/"))
            continue
        adapt_card(it)
        if not a.dry_run and not voice_ok(f, it):
            continue
        done = it.setdefault("posted", {})
        for name, c in it["channels"].items():
            if name in done:
                continue
            if name == "youtube":
                if due - now > YT_AHEAD:
                    continue
                if not (item_iq(it) and c.get("tags")):
                    # Neko Dec 14 2026: IQ Vid runs BEFORE a card goes out (tools/iqvid/card_tags.py writes the record)
                    print("[IQ VID GATE] held", os.path.basename(f), "no IQ Vid record yet; tries again next run")
                    continue
                if a.dry_run:
                    print("WOULD QUEUE yt-push", os.path.basename(f), it["due"])
                else:
                    done[name] = yt_job(f, it, c)
                    print("QUEUED yt-push", os.path.basename(f), it["due"], done[name])
                continue
            if name not in CHANNELS or room.get(name, 0) <= 0:
                continue
            if a.dry_run:
                print("WOULD POST", name, os.path.basename(f), it["due"])
            else:
                try:
                    done[name] = post(name, it, c)
                    print("POSTED", name, os.path.basename(f), it["due"], done[name])
                except Exception as e:  # keep going; next run retries this channel
                    print("FAILED", name, os.path.basename(f), e)
                    continue
            room[name] -= 1
        if not a.dry_run:
            want = [n for n in it["channels"] if n in CHANNELS or n == "youtube"]
            if all(n in done for n in want):
                json.dump(it, open(f.replace("queue/ready/", "queue/posted/"), "w"), indent=1)
                os.remove(f)
            else:
                json.dump(it, open(f, "w"), indent=1)
    left = [json.load(open(f)) for f in glob.glob("queue/ready/*.json")]
    longs = [x for x in left if x.get("kind") == "long"]
    shorts = [x for x in left if x.get("kind") != "long"]
    days_long = len(longs) / 2  # 2 long videos a day (5 AM + 8:30 PM)
    days_short = len(shorts) / 3  # 3 Shorts a day
    print(f"STOCK: {len(longs)} long ({days_long:.1f} days), {len(shorts)} shorts ({days_short:.1f} days)")
    if min(days_long, days_short) < LOW:
        print("LOW STOCK")
        open("low_stock.txt", "w").write(f"Blessed Prayers stock low: {len(longs)} long videos, {len(shorts)} Shorts left")


if __name__ == "__main__":
    main()
