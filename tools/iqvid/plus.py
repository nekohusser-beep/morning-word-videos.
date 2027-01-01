#!/usr/bin/env python3
"""IQ Vid Plus (Dec 24 2026): the vidIQ features IQ Vid was missing. Our own code, YouTube Data API reads only.
  breakouts "topic one|topic two"   Shorts from the last 90 days beating their OWN channel's typical Short, with length bands
  ideas "topic one|topic two"       today's 5 ideas to make, ranked: what is breaking out NOW on small channels, the title shape and the length
  rivals "@handle|@handle"          rival board: last 30 days, typical views, best uploads
  audit                              our channel: 30 days vs the 30 before, by length, hour and title style; best and worst
  history                            our title/thumbnail changes and views a day before and after (needs 2+ snapshots)
  forecast "Title" --sec 34 --hour 19   likely range from our own closest past Shorts
Runs in .github/workflows/iqvid.yml. audit/history/forecast also run offline from reports/yt-push/.
Nothing here writes to YouTube. Numbers are public counts, not click rate or retention."""
import argparse, datetime as dt, json, os, re, statistics as st, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "tools", "yt-push")]
INV = os.path.join(REPO, "reports", "yt-push", "inventory.json")
HIST = os.path.join(REPO, "reports", "iqvid", "own-history.jsonl")
NOW = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
BANDS = [(0, 16, "0-16 s"), (17, 30, "17-30 s"), (31, 60, "31-60 s"), (61, 120, "61-120 s"), (121, 181, "2-3 min")]
med = lambda v: st.median(v) if v else 0
band = lambda s: next((n for a, b, n in BANDS if a <= s <= b), "long")
when = lambda s: dt.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")


def et(d):
    """UTC -> New York without needing tzdata on the runner."""
    y = d.year
    sun = lambda m, n: dt.datetime(y, m, 1) + dt.timedelta(days=(6 - dt.datetime(y, m, 1).weekday()) % 7 + 7 * (n - 1))
    return d - dt.timedelta(hours=4 if sun(3, 2) + dt.timedelta(hours=7) <= d < sun(11, 1) + dt.timedelta(hours=6) else 5)


def api():
    import yt_push as y
    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if key:
        c = y.YT(key=key)
        if c.get("videos", {"part": "id", "id": "dQw4w9WgXcQ"})[0] == 200:
            return c
    tok = y.get_token(allow_device=False)
    if not tok:
        sys.exit("no working YouTube read access")
    return y.YT(token=tok)


def secs(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = [int(x or 0) for x in m.groups()] if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def videos(yt, ids):
    out = []
    for i in range(0, len(ids), 50):
        c, js = yt.get("videos", {"part": "snippet,contentDetails,statistics", "id": ",".join(ids[i:i + 50])})
        if c != 200:
            print("video read failed", c, str(js)[:160]); continue
        for v in js.get("items", []):
            s, k = v["snippet"], v.get("statistics", {})
            if "viewCount" not in k:
                continue
            out.append(dict(id=v["id"], title=s["title"], ch=s["channelTitle"], chid=s["channelId"], at=s["publishedAt"],
                            sec=secs(v["contentDetails"].get("duration")), views=int(k["viewCount"]),
                            likes=int(k.get("likeCount", 0)), age=max((NOW - when(s["publishedAt"])).total_seconds() / 86400, .04)))
    return out


def channels(yt, ids):
    out = {}
    for i in range(0, len(ids), 50):
        c, js = yt.get("channels", {"part": "snippet,statistics", "id": ",".join(ids[i:i + 50]), "maxResults": 50})
        for v in js.get("items", []) if c == 200 else []:
            k = v["statistics"]
            out[v["id"]] = dict(subs=None if k.get("hiddenSubscriberCount") else int(k.get("subscriberCount", 0)), name=v["snippet"]["title"])
    return out


def uploads(yt, chid, kind="UUSH", n=30):
    """UUSH = Shorts only, UULF = long only, UU = everything."""
    c, js = yt.get("playlistItems", {"part": "contentDetails", "playlistId": kind + chid[2:], "maxResults": n})
    return [i["contentDetails"]["videoId"] for i in js.get("items", [])] if c == 200 else []


def breakouts(q, a):
    import iqvid as iq
    yt, res, L = api(), [], []
    for topic in q.split("|"):
        topic = topic.strip(); ids = []
        qs = [topic] + list(iq.expand(topic, deep=False))[:a.extra]
        for s in qs:
            for sp in ("EgQIAxAJ", "EgQIBBAJ", "EgQIBRAJ", "EgIQCQ%3D%3D"):   # Shorts: this week, month, year, any
                try:
                    ids += [r["id"] for r in iq.serp(s, pages=a.pages, sp=sp)[0]]
                except Exception as e:  # noqa
                    print("search failed", s, sp, e)
                time.sleep(.4)
        ids = list(dict.fromkeys(ids))
        c = [v for v in videos(yt, ids) if 0 < v["sec"] <= 181 and 1 <= v["age"] <= a.days]
        ch = channels(yt, list({v["chid"] for v in c}))
        c = [v for v in c if (ch.get(v["chid"], {}).get("subs") or 0) <= a.maxsubs and not (a.skip and re.search(a.skip, v["title"], re.I))]
        c.sort(key=lambda v: -v["views"])
        base = {}
        for v in c:
            if v["chid"] not in base and len(base) < a.channels:
                own = [x for x in videos(yt, uploads(yt, v["chid"])) if x["age"] >= 2]
                base[v["chid"]] = own
        for v in c:
            own = [x["views"] for x in base.get(v["chid"], []) if x["id"] != v["id"]]
            v["subs"] = ch.get(v["chid"], {}).get("subs")
            v["typical"] = med(own) if len(own) >= 5 else None
            v["x"] = round(v["views"] / max(v["typical"], 1), 1) if v["typical"] is not None else None
            v["perday"] = round(v["views"] / v["age"])
        c = [v for v in c if v["x"] is not None]
        win = sorted([v for v in c if v["x"] >= 3 and v["views"] >= a.minviews], key=lambda v: -v["views"])
        L += ["=== SHORTS BREAKING OUT: %s | channels up to %s subs, last %d days ===" % (topic, f"{a.maxsubs:,}", a.days),
              "found %d ids, %d scored, %d breakouts (3x their own typical Short and %s+ views)" % (len(ids), len(c), len(win), f"{a.minviews:,}"),
              "", "views | x own typical | views/day | subs | length | title [channel] link"]
        L += ["%8s | %6sx | %6s | %6s | %3ds | %s [%s] https://youtube.com/shorts/%s" % (f"{v['views']:,}", v["x"], f"{v['perday']:,}",
              f"{v['subs'] or 0:,}", v["sec"], v["title"][:80], v["ch"][:24], v["id"]) for v in win[:a.top]]
        # Hit RATE by length: every recent Short of these channels, not only the winners, so it is not just survivors.
        allv = [(x, med([y["views"] for y in own if y["id"] != x["id"]])) for own in base.values() if len(own) >= 6 for x in own]
        L += ["", "Length check on ALL recent Shorts from these channels (each against its own channel's typical):", "length | Shorts | median vs typical | share at 3x or more"]
        rate = {}
        for lo, hi, n in BANDS:
            r = [x["views"] / max(m, 1) for x, m in allv if lo <= x["sec"] <= hi]
            rate[n] = dict(n=len(r), median=round(med(r), 2), hit=round(100 * sum(z >= 3 for z in r) / len(r)) if r else None)
            L.append("%8s | %5d | %5sx | %s%%" % (n, rate[n]["n"], rate[n]["median"], rate[n]["hit"]))
        L += ["(channels picked because one of their Shorts showed up in search, so read this as a lead to test, not proof)", ""]
        res.append(dict(topic=topic, searches=qs, breakouts=win, length=rate))
    return res, L


SHAPES = [("number list", r"^\W*(top\s+)?\d+\s+\w+"), ("how to", r"\bhow (to|i|we)\b"), ("question", r"\?|^(why|what|who|when|is|can|did|does)\b"),
          ("stop / mistake", r"\b(stop|never|don'?t|mistakes?|wrong)\b"), ("story", r"\b(he|she|they|his|her)\b"), ("free / new tool", r"\b(free|new|just (dropped|killed|released))\b")]
shape = lambda t: next((n for n, r in SHAPES if re.search(r, t, re.I)), "plain statement")


def rank_ideas(wins, n=5):
    """Pure math, no lookups: same input, same order. Beats its own channel (capped so one freak does not win),
    still moving today, and recent. One idea per channel, so five ideas are five different proofs."""
    import math
    for v in wins:
        v["shape"] = shape(v["title"])
        v["idea_score"] = round(min(v["x"], 30) * math.log10(v["perday"] + 10) / math.sqrt(v["age"] + 7), 2)
    out, seen = [], set()
    for v in sorted(wins, key=lambda v: (-v["idea_score"], v["id"])):
        if v["chid"] in seen: continue
        seen.add(v["chid"]); out.append(v)
        if len(out) == n: break
    return out


def ideas(q, a):
    full, L = breakouts(q, a)
    wins = list({v["id"]: dict(v, topic=r["topic"]) for r in full for v in r["breakouts"]}.values())
    pick = rank_ideas(wins)
    if not pick:
        return dict(ideas=[], full=full), ["No breakouts in this window. Widen it: --days 180 --minviews 2000"] + L
    count = lambda k: sorted(((sum(v[k] == z for v in wins), z) for z in {v[k] for v in wins}), key=lambda p: (-p[0], str(p[1])))
    for v in wins: v["len_band"] = band(v["sec"])
    top, ln = count("shape")[0], count("len_band")[0]
    H = ["=== TODAY'S IDEAS: %s ===" % q, "From %d breakouts on channels under %s subs, last %d days. Take the idea and the shape, never the wording." % (len(wins), f"{a.maxsubs:,}", a.days), ""]
    for i, v in enumerate(pick, 1):
        H += ["%d. [%s] %s" % (i, v["shape"], v["title"][:90]), "   %sx its channel's normal, %s views, %s a day, %ds, %.0f days old | https://youtube.com/shorts/%s" % (v["x"], f"{v['views']:,}", f"{v['perday']:,}", v["sec"], v["age"], v["id"])]
    H += ["", "Most common winning shape: %s (%d of %d). Most common length: %s (%d of %d)." % (top[1], top[0], len(wins), ln[1], ln[0], len(wins)),
          "ONE NEXT STEP: make idea 1 in our own words, %s." % pick[0]["len_band"] if "len_band" in pick[0] else "ONE NEXT STEP: make idea 1 in our own words.", ""]
    return dict(ideas=pick, full=full), H + L


def rivals(q, a):
    yt, res, L = api(), [], ["=== RIVAL BOARD (last 30 days) ===", "channel | subs | Shorts: posts, typical, best | long: posts, typical, best"]
    top = []
    for h in q.split("|"):
        h = h.strip()
        c, js = yt.get("channels", {"part": "snippet,statistics", **({"id": h} if h.startswith("UC") else {"forHandle": h})})
        if c != 200 or not js.get("items"):
            L.append("%s | not found" % h); continue
        it = js["items"][0]; row = dict(name=it["snippet"]["title"], id=it["id"], subs=int(it["statistics"].get("subscriberCount", 0)))
        for k, p in (("shorts", "UUSH"), ("long", "UULF")):
            v = [x for x in videos(yt, uploads(yt, it["id"], p, 50)) if x["age"] <= 30]
            row[k] = dict(posts=len(v), typical=med([x["views"] for x in v]), best=max([x["views"] for x in v], default=0))
            top += v
        res.append(row)
        L.append("%s | %s | %s | %s" % (row["name"], f"{row['subs']:,}", *["%d, %s, %s" % (row[k]["posts"], f"{row[k]['typical']:,.0f}", f"{row[k]['best']:,}") for k in ("shorts", "long")]))
    top.sort(key=lambda v: -v["views"])
    L += ["", "Their best uploads this month:"] + ["%s | %ds | %s [%s] https://youtu.be/%s" % (f"{v['views']:,}", v["sec"], v["title"][:85], v["ch"], v["id"]) for v in top[:a.top]]
    return dict(rivals=res, top=top[:a.top]), L


def lane(t):
    t = t.lower()
    if re.search(r"adhd|skip\b|coworker", t): return "comedy"
    if re.search(r"\bagents?\b|ko-?fi|kingdom impact|hoodie|apparel|shirt|jacket|marketing", t): return "promo"
    return "faith"


def own():
    d = json.load(open(INV, encoding="utf-8"))
    now, V = when(d["made_utc"]), []
    for v in d["videos"]:
        p = when(v["published_utc"])
        V.append(dict(v, age=(now - p).total_seconds() / 86400, et=et(p), lane=lane(v["title"]), short=0 < v["seconds"] <= 181))
    return V


def audit(q, a):
    V, L, out = own(), ["=== OUR CHANNEL AUDIT (public counts) ==="], {}
    for kind, f in (("Shorts", True), ("Long", False)):
        r = [v for v in V if v["short"] == f and v["lane"] != "promo"]
        # posts need 3 days to settle; the older window has had longer to collect views, so say so
        A = [v for v in r if 3 <= v["age"] < 33]; B = [v for v in r if 33 <= v["age"] < 63]
        L.append("%s: %d posts, typical %d views, best %d | 30 days before: %d posts, typical %d, best %d" % (kind, len(A), med([v["views"] for v in A]),
                 max([v["views"] for v in A], default=0), len(B), med([v["views"] for v in B]), max([v["views"] for v in B], default=0)))
    S = [v for v in V if v["short"] and v["lane"] == "faith" and 3 <= v["age"] <= a.days]
    def cut(name, key):
        g = {}
        for v in S: g.setdefault(key(v), []).append(v["views"])
        L.extend(["", "Faith Shorts, last %d days, by %s (posts, typical views, share over 300):" % (a.days, name)])
        for k, w in sorted(g.items(), key=lambda x: -med(x[1])):
            L.append("  %-26s %3d | %5d | %3d%%%s" % (k, len(w), med(w), 100 * sum(x > 300 for x in w) / len(w), "" if len(w) >= 8 else "  (too few to trust)"))
        out[name] = {k: dict(n=len(w), typical=med(w)) for k, w in g.items()}
    cut("length", lambda v: band(v["seconds"]))
    cut("time posted (ET)", lambda v: "%s" % ("morning 4-10 AM" if 4 <= v["et"].hour < 10 else "midday 10 AM-4 PM" if 10 <= v["et"].hour < 16 else "evening 4-11 PM" if 16 <= v["et"].hour < 23 else "overnight"))
    perday = {}
    for v in S: perday[v["et"].date()] = perday.get(v["et"].date(), 0) + 1
    cut("faith Shorts that day", lambda v: "%s a day" % min(perday[v["et"].date()], 4) + ("+" if perday[v["et"].date()] >= 4 else ""))
    def style(v):
        t = v["title"].lower()
        return ("night / sleep prayer" if re.search(r"night prayer|sleep", t) else "morning prayer / verse" if re.search(r"morning|start your day", t)
                else "question" if "?" in t else "verse reference first" if re.match(r"^[1-3]?\s?[a-z]+ \d+:\d+", t) else "other")
    cut("title style", style)
    s = sorted(S, key=lambda v: -v["views"])
    L += ["", "Best:"] + ["  %d | %ds | %s | %s" % (v["views"], v["seconds"], v["et"].strftime("%b %d %I:%M %p"), v["title"][:80]) for v in s[:8]]
    ok = {k: x for k, x in out["length"].items() if x["n"] >= 8}
    if ok:
        b = max(ok, key=lambda k: ok[k]["typical"])
        L += ["", "ONE NEXT STEP: make the next faith Shorts %s long (typical %d views, the best length with enough posts to trust)." % (b, ok[b]["typical"])]
    return out, L


def forecast(q, a):
    S = [v for v in own() if v["short"] and v["age"] >= 7 and v["lane"] == lane(q) and v["age"] <= 100]
    words = set(re.findall(r"[a-z]{4,}", q.lower()))
    for v in S:
        w = set(re.findall(r"[a-z]{4,}", v["title"].lower()))
        v["d"] = abs(v["seconds"] - a.sec) / 20 + min(abs(v["et"].hour - a.hour), 24 - abs(v["et"].hour - a.hour)) / 6 - 2 * len(words & w) / max(len(words), 1) + v["age"] / 60
    n = sorted(S, key=lambda v: v["d"])[:15]
    if len(n) < 8:
        return {}, ["Not enough of our own Shorts like this to forecast."]
    x = sorted(v["views"] for v in n); lo, mid, hi = x[len(x) // 4], med(x), x[(3 * len(x)) // 4]
    return dict(low=lo, mid=mid, high=hi), ["FORECAST from our 15 closest Shorts: %d to %d views, middle %d" % (lo, hi, mid), "Closest:"] + ["  %d | %ds | %s" % (v["views"], v["seconds"], v["title"][:80]) for v in n[:6]]


def snapshot():
    """Called by yt-push inventory/recent. One line per read: id -> [views, title, thumbnail tag] for the last 60 days."""
    import urllib.request
    d = json.load(open(INV, encoding="utf-8")); now, row = when(d["made_utc"]), {}
    for v in d["videos"]:
        if (now - when(v["published_utc"])).days > 60: continue
        try:
            tag = urllib.request.urlopen(urllib.request.Request("https://i.ytimg.com/vi/%s/hqdefault.jpg" % v["id"], method="HEAD"), timeout=8).headers.get("ETag", "")
        except Exception:  # noqa
            tag = ""
        row[v["id"]] = [v["views"], v["title"], tag.strip('"')]
    os.makedirs(os.path.dirname(HIST), exist_ok=True)
    rows = [l for l in open(HIST, encoding="utf-8")] if os.path.exists(HIST) else []
    if rows and json.loads(rows[-1])["at"][:13] == d["made_utc"][:13]: rows.pop()
    rows.append(json.dumps(dict(at=d["made_utc"], v=row), ensure_ascii=False, separators=(",", ":")) + "\n")
    open(HIST, "w", encoding="utf-8").writelines(rows[-120:])
    print("snapshot:", len(row), "videos,", len(rows), "reads kept")


def history(q, a):
    H = [json.loads(l) for l in open(HIST, encoding="utf-8")] if os.path.exists(HIST) else []
    L, res = ["=== OUR TITLE AND THUMBNAIL CHANGES (%d reads) ===" % len(H)], []
    if len(H) < 2:
        return res, L + ["One read so far. The next read starts the before and after."]
    for p, c in zip(H, H[1:]):
        for i, (views, t, th) in c["v"].items():
            o = p["v"].get(i)
            if not o: continue
            kind = "+".join(k for k, z in (("title", o[1] != t), ("thumbnail", bool(o[2] and th and o[2] != th))) if z)
            if kind: res.append(dict(id=i, kind=kind, seen=c["at"], old=o[1], new=t, at_views=views))
    def rate(i, a0, b0):
        x = [(when(h["at"]), h["v"][i][0]) for h in H if i in h["v"] and a0 <= h["at"] <= b0]
        return round((x[-1][1] - x[0][1]) / max((x[-1][0] - x[0][0]).total_seconds() / 86400, .04), 1) if len(x) > 1 else None
    for r in res:
        r["before"], r["after"] = rate(r["id"], "", r["seen"]), rate(r["id"], r["seen"], "9")
        L.append("%s | %s | views/day before %s, after %s | %s -> %s" % (r["seen"][:10], r["kind"], r["before"], r["after"], r["old"][:60], r["new"][:60]))
    return res, L + ([] if res else ["No changes seen between reads."])


def main():
    p = argparse.ArgumentParser(); p.add_argument("mode", choices=["breakouts", "ideas", "rivals", "audit", "history", "forecast", "snapshot"])
    p.add_argument("query", nargs="?", default=""); p.add_argument("--out", default="")
    p.add_argument("--extra", type=int, default=3); p.add_argument("--pages", type=int, default=2); p.add_argument("--days", type=int, default=90)
    p.add_argument("--maxsubs", type=int, default=50000); p.add_argument("--minviews", type=int, default=5000)
    p.add_argument("--channels", type=int, default=50); p.add_argument("--top", type=int, default=30)
    p.add_argument("--skip", default=r"mantra|krishna|shiva|hanuman|buddh|quran|allah|sanatan|मंत्र", help="breakouts: drop titles matching this (other faiths)")
    p.add_argument("--sec", type=int, default=30); p.add_argument("--hour", type=int, default=19)
    a = p.parse_args()
    if a.mode == "snapshot": return snapshot()
    res, L = globals()[a.mode](a.query, a)
    print("\n".join(L))
    if a.out:
        json.dump(res, open(a.out + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
        open(a.out + ".txt", "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
