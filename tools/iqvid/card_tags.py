#!/usr/bin/env python3
"""IQ Vid BEFORE the card goes out (Neko, Dec 14 2026: "Why isn't IQ vid being ran before they go out?").

Runs on a GitHub runner (the Claude sandbox cannot reach YouTube). For every card in queue/ready/ that has no
IQ Vid record yet, measures real search phrases for its verse, its first words and its topic, picks the tags,
and writes them into the card: channels.youtube.tags + iqvid {run, when, measured}. tools/feeder.py refuses to
queue a card without that record, and yt_push.py refuses to upload one.

  python3 tools/iqvid/card_tags.py                  all cards in queue/ready with no record
  python3 tools/iqvid/card_tags.py FILE [FILE...]   just these (queue/posted is fine). If the card is already
                                                    uploaded, also writes a yt-push job with the new tags.
A card can name its own topic searches: channels.youtube.seeds = ["prayer for hope", ...]
"""
import glob, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iqvid as iq  # noqa: E402

RUN = os.environ.get("GITHUB_RUN_ID", "local")
BASE = ["kjv bible verses", "kjv", "bible verse of the day", "blessed prayers"]
LANES = {"midday": ["midday prayer for today", "midday prayer", "afternoon prayer", "noon prayer", "prayer at work"],
         "morning": ["morning prayer for today", "morning prayer", "short morning prayer", "good morning prayer"],
         "night": ["night prayer before sleep", "night prayer today", "prayer before bed", "bible verses for sleep"]}
# pain words in the title or first line -> what people search for it
TOPICS = [
    (r"hope", ["prayer for hope", "bible verses about hope"]),
    (r"plate|too much to do|busy", ["prayer when you feel overwhelmed", "prayer for a busy day"]),
    (r"don't know what|decision|which way", ["prayer for wisdom and guidance", "prayer when you don't know what to do"]),
    (r"hard week|new week", ["prayer for the week ahead", "prayer for hard times"]),
    (r"plans", ["prayer when plans fall apart", "god's plan for your life"]),
    (r"time to pray|no time", ["morning prayer before you start your day", "how to pray in the morning"]),
    (r"racing|noise|quiet|still", ["prayer to calm the mind", "prayer for anxiety and overthinking at night"]),
    (r"trouble", ["prayer in times of trouble", "prayer for god's help"]),
    (r"holding it|carrying it", ["prayer to let go and let god", "prayer for strength"]),
    (r"family|kids|children", ["prayer for family protection", "night prayer for family"]),
    (r"waiting", ["prayer while waiting on god", "wait on the lord"]),
    (r"guilt|yesterday", ["prayer for forgiveness", "prayer for guilt and shame"]),
    (r"lonely|empty|heavy|unloved", ["prayer for loneliness", "prayer for a heavy heart"]),
    (r"hurt|broken|heal", ["prayer for a broken heart", "prayer for healing"]),
    (r"afraid|fear|dark|scared", ["prayer when you are afraid", "prayer for protection at night"]),
    (r"worr|anxi", ["prayer for anxiety", "prayer for worry"]),
    (r"tired|weak|strength", ["prayer for strength", "prayer when you are tired"]),
    (r"thank|joy|praise|sing", ["prayer of thanksgiving", "prayer of praise"]),
    (r"money|bill|enough", ["prayer for provision", "prayer for financial help"]),
    (r"work", ["morning prayer before work", "prayer for work"]),
]
XMAS = ["christmas prayer", "christmas bible verses kjv"]
# an autocomplete phrase is used only if every word is one of these or in our own searches (keeps out other faiths,
# languages, preachers' names, songs)
OK = set("a an and the to of for in on at with from my your our me you i god god's jesus lord christ holy spirit prayer "
         "prayers pray praying bible verse verses scripture scriptures kjv psalm christian morning night evening bedtime "
         "bed sleep before today daily short powerful when feel are is peace peaceful calm mind strength healing hope faith comfort "
         "protection guidance wisdom direction anxiety worry fear stress overthinking tonight good day start week new "
         "family home children help trust waiting forgiveness thanksgiving gratitude christmas eve kids deep".split())
BAD = re.compile(r"rest in peace|for the dead")      # funeral searches, not bedtime ones
MAXCHARS = 470


def verse_of(text):
    m = re.search(r'"(.+?)"\s*((?:[1-3] )?[A-Z][a-z]+(?: of [A-Z][a-z]+)?)\s+(\d+):(\d+)(?:-(\d+))?', text, re.S)
    if not m:
        return None, None, None
    book, ch, v = m.group(2).lower(), m.group(3), m.group(4)
    book = "psalm" if book == "psalms" else book
    # whole clause, KJV words untouched; stop at the first punctuation past 4 words
    words, out = m.group(1).split(), []
    for w in words[:9]:
        out.append(re.sub(r"[^A-Za-z']", "", w).lower())
        if re.search(r"[,;:.]$", w) and len(out) >= 4:
            break
    while len(out) > 4 and out[-1] in ("as", "that", "and", "the", "of", "to", "with", "all", "which", "a", "in", "for", "toward"):
        out.pop()
    return "%s %s:%s" % (book, ch, v), "%s %s %s" % (book, ch, v), " ".join(out)


def measure(phrase, cache):
    if phrase not in cache:
        try:
            rows, est = iq.serp(phrase)
            f = iq.features(phrase, rows, est)
        except Exception as e:  # noqa
            print("  no read:", phrase, e)
            f = None
        cache[phrase] = {"kw": phrase, "comp": iq.competition(f), "vpd": f["sum_vpd"] if f else None}
        time.sleep(0.4)
    return cache[phrase]


def tags_for(item, cache):
    y = item["channels"]["youtube"]
    title, text = y.get("title", ""), y["text"]
    ref, ref2, phrase = verse_of(text)
    if not ref:
        return None, "no verse found in the card text"
    lane = "midday" if re.search(r"midday|noon\b", title, re.I) else "night" if re.search(r"night|sleep|eve prayer before", title, re.I) else "morning"
    first = (title.split("|")[0] + " " + text.split("\n")[0]).lower()
    seeds = list(y.get("seeds") or [])
    if not seeds:
        for rx, s in TOPICS:
            if re.search(r"\b(?:%s)" % rx, first):
                seeds += s
    if not seeds and "christmas" not in first:
        seeds = ["night prayer for peace", "prayer to rest in god"] if lane == "night" else ["midday prayer for strength", "prayer for work"] if lane == "midday" else ["morning prayer for strength", "prayer to start your day"]
    seeds = seeds[:4]
    if "christmas" in first:
        seeds += XMAS + (["christmas eve prayer"] if "christmas eve" in first else ["christmas morning prayer"] if lane == "morning" else [])
    wrong = re.compile(r"sleep|night|bedtime|evening|morning" if lane == "midday" else r"sleep|night|bedtime|evening|christmas pray$" if lane == "morning" else r"morning|christmas pray$")
    vocab = OK | {w for s in seeds for w in s.split()}
    cand = list(seeds)
    for s in seeds:
        try:
            got = [k for k in iq.expand(s, deep=False) if set(re.findall(r"[^\s]+", k)) <= vocab and len(k) < 55 and not BAD.search(k) and not wrong.search(k)]
        except Exception as e:  # noqa
            print("  no suggestions:", s, e)
            got = []
        cand += [k for k in got if k != s][:3]
    cand = list(dict.fromkeys(cand + LANES[lane]))
    fixed = [measure(p, cache) for p in (ref, phrase)]
    read = [measure(p, cache) for p in cand]
    good = [m for m in read if m["comp"] is not None]
    if len(good) < 4:
        return None, "IQ Vid read only %d phrases" % len(good)
    # topic phrases first (demand against competition), then the lane's everyday searches
    score = lambda m: (m["vpd"] or 0) ** 0.5 * (100 - m["comp"])  # noqa: E731
    topic = sorted([m for m in good if m["kw"] not in LANES[lane]], key=score, reverse=True)[:6]
    lanes = sorted([m for m in good if m["kw"] in LANES[lane]], key=score, reverse=True)[:3]
    tags = []
    for t in [ref, ref2, phrase] + [m["kw"] for m in topic + lanes] + BASE:
        if t not in tags and len(",".join(tags + [t])) <= MAXCHARS:
            tags.append(t)
    return (tags, fixed + topic + lanes), ""


def update_live(f, item, tags):
    """Card already uploaded: queue a yt-push job so the new tags are on before it goes public."""
    name = str(item.get("posted", {}).get("youtube", "")).replace("yt-push:", "")
    p = os.path.join("tools/yt-push/uploads/bp/done", name)
    if not name or not os.path.exists(p):
        # not uploaded yet: fix the waiting upload job instead
        p = os.path.join("tools/yt-push/uploads/bp", name)
        if name and os.path.exists(p):
            job = json.load(open(p))
            job["tags"], job["iqvid_source"] = tags, "card_tags run %s" % RUN
            json.dump(job, open(p, "w"), ensure_ascii=False, indent=1)
        return
    vid = json.load(open(p)).get("result", {}).get("video_id")
    if vid:
        out = "tools/yt-push/queue/%s-cardtags-%s.json" % (vid, RUN)
        json.dump({"video_id": vid, "tags": tags}, open(out, "w"), ensure_ascii=False, indent=1)
        print("  yt-push job:", out)


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("queue/ready/*.json"))
        # cards the feeder already moved to posted/ whose upload job is still waiting
        for j in glob.glob("tools/yt-push/uploads/bp/*.json"):
            p = "queue/posted/" + os.path.basename(j)[11:]
            if os.path.exists(p):
                files.append(p)
    cache, held = {}, 0
    for f in files:
        item = json.load(open(f))
        y = item.get("channels", {}).get("youtube")
        if not y or (item.get("iqvid") and not sys.argv[1:]):
            continue
        print(os.path.basename(f), "|", y.get("title"))
        got, why = tags_for(item, cache)
        if not got:
            held += 1
            print("  [IQ VID GATE] held:", why)
            continue
        tags, read = got
        y["tags"] = tags
        item["iqvid"] = {"run": RUN, "when": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "measured": read}
        json.dump(item, open(f, "w"), ensure_ascii=False, indent=1)
        print("  ", len(tags), "tags:", ", ".join(tags))
        update_live(f, item, tags)
    print("SUMMARY held=%d" % held)


if __name__ == "__main__":
    main()
