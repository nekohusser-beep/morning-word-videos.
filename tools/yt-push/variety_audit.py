#!/usr/bin/env python3
"""Variety audit for the Blessed Prayers YouTube feed (Neko Dec 2 2026: "Let's not do the same mistakes over
and over again"). Successor to the Nov 27 video-kits variety_audit, pointed at the whole channel feed.

Looks at everything that is on, or headed to, the channel:
  - reports/yt-push/recent.json          last 3 days of uploads + scheduled privates (yt-push recent)
  - tools/yt-push/uploads/bp/*.json      upload jobs not yet sent
  - tools/yt-push/uploads/bp/done/*.json what we uploaded in the last 30 days (history)
  - queue/ready/*.json                   the cards still in stock (YouTube copy)
  - Buffer YouTube scheduled posts       only when BUFFER_API_KEY is set

Checks
  DOUBLE      (FAIL) same verse or same title on YouTube within 36 h of each other
  VERSE-30D   (WARN) same verse again within 30 days
  SAME-LOOK   (WARN) more than 4 posts in a row with the same title pattern, or the same first line
                     of description within 7 days

--fix  removes the extra copy BEFORE it goes out: a Buffer YouTube post that repeats a yt-push card is
       deleted from Buffer (the yt-push upload carries it), and an upload job that repeats something already
       on YouTube is moved to tools/yt-push/hold/bp/ and logged. Nothing public is ever touched.

  python3 tools/yt-push/variety_audit.py [--fix] [--report reports/variety-audit/<date>.md]
Exit 1 when a DOUBLE is still left after fixing.
"""
import argparse, datetime as dt, glob, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
TOOLS = os.path.join(REPO, "tools")
UTC = dt.timezone.utc
NOW = dt.datetime.now(UTC)
DOUBLE_WINDOW = dt.timedelta(hours=36)
VERSE_WINDOW = dt.timedelta(days=30)
RUN_MAX = 4
VERSE_RE = re.compile(r"\b((?:[123]\s?)?[A-Z][a-z]+(?:\s(?:of\s)?[A-Z][a-z]+)?)\s(\d{1,3}):(\d{1,3}(?:[-–]\d{1,3})?)")


def when(s):
    if not s:
        return None
    try:
        t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=UTC)


def verse(*texts):
    for t in texts:
        m = VERSE_RE.search(t or "")
        if m:
            book = m.group(1).replace("Psalms", "Psalm")
            return "%s %s:%s" % (book, m.group(2), m.group(3).replace("–", "-"))
    return None


def pattern(title):
    # "Night Prayer Today | Psalm 63:6 KJV" -> "night prayer today"
    t = (title or "").split("|")[0]
    t = VERSE_RE.sub("", t)
    return re.sub(r"[^a-z ]", "", t.lower()).strip()


def item(src, ref, title, desc, at, fixable=None):
    return {"src": src, "ref": ref, "title": title or "", "desc": desc or "", "at": at,
            "verse": verse(title, desc), "pattern": pattern(title),
            "opener": (desc or "").strip().splitlines()[0].strip().lower() if (desc or "").strip() else "",
            "fix": fixable}


def load():
    out = []
    # Videos pulled private and replaced by a new upload (Dec 25 2026 voice fix) are not "already on YouTube".
    rp = os.path.join(REPO, "tools/yt-push/retired.json")
    retired = set(json.load(open(rp, encoding="utf-8")).get("video_ids", [])) if os.path.exists(rp) else set()
    p = os.path.join(REPO, "reports/yt-push/recent.json")
    if os.path.exists(p):
        for v in json.load(open(p, encoding="utf-8")).get("videos", []):
            if v.get("kind") != "short" or v.get("id") in retired:
                continue
            out.append(item("youtube", v["id"], v.get("title"), "", when(v.get("publish_at_utc") or v.get("published_utc"))))
    for f in sorted(glob.glob(os.path.join(REPO, "tools/yt-push/uploads/bp/*.json"))):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        out.append(item("upload-job", os.path.relpath(f, REPO), j.get("title"), j.get("description"),
                        when(j.get("publish_at_utc")), fixable=("job", f)))
    for f in sorted(glob.glob(os.path.join(REPO, "tools/yt-push/uploads/bp/done/*.json"))):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        j = j.get("job", j) if isinstance(j, dict) else j
        if not isinstance(j, dict):
            continue
        at = when(j.get("publish_at_utc"))
        if not at or NOW - at > VERSE_WINDOW:
            continue
        vid = (j.get("result") or {}).get("video_id")
        if vid in retired:
            continue
        if vid and any(i["src"] == "youtube" and i["ref"] == vid for i in out):
            continue  # the same upload, already counted from the live list
        out.append(item("uploaded", os.path.basename(f), j.get("title"), j.get("description"), at))
    for f in sorted(glob.glob(os.path.join(REPO, "queue/ready/*.json"))):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        y = (j.get("channels") or {}).get("youtube")
        if y:
            out.append(item("stock", os.path.basename(f), y.get("title"), y.get("text"), when(j.get("due"))))
    if os.environ.get("BUFFER_API_KEY"):
        sys.path.insert(0, TOOLS)
        from buffer import gql, ORG, CHANNELS
        q = """query($org: OrganizationId!, $ch: [ChannelId!]) { posts(first: 100, input: {organizationId: $org,
               filter: {channelIds: $ch, status: [scheduled]}}) { edges { node { id dueAt text } } } }"""
        d = gql(q, {"org": ORG, "ch": [CHANNELS["youtube"]]})
        for e in d["posts"]["edges"] or []:
            n = e["node"]
            first = (n.get("text") or "").splitlines()
            out.append(item("buffer-youtube", n["id"], "", n.get("text"), when(n.get("dueAt")), fixable=("buffer", n["id"])))
    return [i for i in out if i["at"]]


def audit(items):
    fails, warns = [], []
    items.sort(key=lambda i: i["at"])
    # DOUBLE: same verse (or same title) within 36 h. The copy to remove is the fixable one, else the later one.
    for a_i, a in enumerate(items):
        for b in items[a_i + 1:]:
            if b["at"] - a["at"] > DOUBLE_WINDOW:
                break
            same = (a["verse"] and a["verse"] == b["verse"]) or (a["title"] and a["title"] == b["title"])
            if not same:
                continue
            if a["src"] == "stock" or b["src"] == "stock":
                continue  # stock is checked against itself under VERSE-30D
            extra = b if b["fix"] else (a if a["fix"] else b)
            keep = a if extra is b else b
            fails.append({"kind": "DOUBLE", "verse": a["verse"] or a["title"], "keep": keep, "extra": extra})
    # VERSE-30D
    last = {}
    for i in items:
        v = i["verse"]
        if not v:
            continue
        if v in last and dt.timedelta(hours=36) < i["at"] - last[v]["at"] <= VERSE_WINDOW:
            warns.append("VERSE-30D %s again on %s (last %s, %s)" % (
                v, i["at"].astimezone(ET()).strftime("%b %d"), last[v]["at"].astimezone(ET()).strftime("%b %d"), i["src"]))
        last[v] = i
    # SAME-LOOK: run of identical title pattern (YouTube-facing items only, one per slot)
    run, prev = 0, None
    for i in [x for x in items if x["src"] != "buffer-youtube" and x["pattern"]]:
        run = run + 1 if i["pattern"] == prev else 1
        prev = i["pattern"]
        if run == RUN_MAX + 1:
            warns.append("SAME-LOOK %d+ in a row titled '%s...' through %s" % (
                run, i["pattern"], i["at"].astimezone(ET()).strftime("%b %d")))
    # SAME-LOOK: one title pattern taking over the feed in any 7-day stretch (last 7 days, next 7 days)
    for lo, hi, name in ((NOW - dt.timedelta(days=7), NOW, "last 7 days"), (NOW, NOW + dt.timedelta(days=7), "next 7 days")):
        win = [x for x in items if x["src"] in ("youtube", "uploaded", "upload-job", "stock") and lo <= x["at"] < hi]
        if len(win) >= 6:
            fam = {}
            for x in win:
                key = "morning" if "morning" in x["pattern"] else "night" if ("night" in x["pattern"] or "sleep" in x["pattern"]) else x["pattern"]
                fam[key] = fam.get(key, 0) + 1
            other = len(win) - fam.get("morning", 0) - fam.get("night", 0)
            if other == 0:
                warns.append("SAME-LOOK %s: all %d Shorts are the morning/night verse card, nothing else in the mix" % (name, len(win)))
    openers = {}
    for i in items:
        o = i["opener"]
        if len(o) < 12:
            continue
        if o in openers and i["at"] - openers[o]["at"] <= dt.timedelta(days=7) and i["verse"] != openers[o]["verse"]:
            warns.append("SAME-LOOK opener '%s' repeats within 7 days (%s)" % (o[:60], i["at"].astimezone(ET()).strftime("%b %d")))
        openers[o] = i
    return fails, warns


def ET():
    from zoneinfo import ZoneInfo
    return ZoneInfo("America/New_York")


def fix(f):
    kind, ref = f["extra"]["fix"] or (None, None)
    if kind == "buffer":
        sys.path.insert(0, TOOLS)
        from buffer import gql
        d = gql("mutation($i: DeletePostInput!) { deletePost(input: $i) { ... on DeletePostSuccess { id } "
                "... on MutationError { message } } }", {"i": {"id": ref}})
        return "deleted Buffer YouTube copy %s (%s)" % (ref, d.get("deletePost"))
    if kind == "job":
        hold = os.path.join(REPO, "tools/yt-push/hold/bp")
        os.makedirs(hold, exist_ok=True)
        shutil.move(ref, os.path.join(hold, os.path.basename(ref)))
        return "held upload job %s (already on YouTube: %s)" % (os.path.basename(ref), f["keep"]["ref"])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--report")
    a = ap.parse_args()
    items = load()
    fails, warns = audit(items)
    lines = ["# Variety audit %s ET" % NOW.astimezone(ET()).strftime("%Y-%m-%d %I:%M %p"),
             "", "Checked %d items (YouTube live/scheduled, upload jobs, 30-day history, stock, Buffer YouTube)." % len(items), ""]
    left = []
    for f in fails:
        x = f["extra"]
        line = "DOUBLE %s: %s %s at %s repeats %s %s" % (
            f["verse"], x["src"], x["ref"], x["at"].astimezone(ET()).strftime("%b %d %I:%M %p"), f["keep"]["src"], f["keep"]["ref"])
        done = fix(f) if a.fix else None
        if done:
            line += " -> FIXED: " + done
        elif x["src"] in ("youtube", "uploaded"):
            line += " -> already public, left as is"
        else:
            left.append(line)
        lines.append("- " + line)
    for w in sorted(set(warns)):
        lines.append("- " + w)
    if not fails and not warns:
        lines.append("- CLEAN: no doubles, no repeated verses, no same-look runs.")
    text = "\n".join(lines) + "\n"
    print(text)
    if a.report:
        os.makedirs(os.path.dirname(a.report), exist_ok=True)
        open(a.report, "w", encoding="utf-8").write(text)
    if left:
        open(os.path.join(REPO, "variety_alert.txt"), "w").write("Doubles headed to YouTube: " + "; ".join(l[:90] for l in left))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
