#!/usr/bin/env python3
"""social-pack: turns a card's YouTube description into a TikTok or Instagram caption (Neko, Nov 29 2026:
"cater to the social media that we're dealing with").

What changes per platform (sources checked Nov 29 2026):
- Instagram caps hashtags at 5 per post/reel (since Dec 2025). Saves and shares are the strongest signals,
  links in captions are not clickable, so we name the channel. Tags: #christianreels in place of #shorts.
- TikTok works like a search engine: the first line of the caption should hold the words people type
  (morning prayer / night prayer + the verse). 3-5 niche hashtags beat #fyp (no proven effect).
  Tag: #christiantiktok in place of #shorts. Links are not clickable either.
- YouTube-only bits are removed: #shorts, YouTube links.
Idempotent: running it on an already adapted caption returns it unchanged.

  python3 tools/social-pack/captions.py queue/ready   # rewrites tiktok/instagram text in every card
"""
import glob, json, re, sys

MARK = "​"  # zero-width marker at the end: caption already adapted
TAGS = {
    ("tiktok", "morning"): ["#morningprayer", "#bibleverse", "#christiantiktok", "#prayer", "#kjv"],
    ("tiktok", "night"): ["#nightprayer", "#bibleversesforsleep", "#christiantiktok", "#prayer", "#kjv"],
    ("instagram", "morning"): ["#morningprayer", "#bibleverse", "#christianreels", "#prayer", "#kjv"],
    ("instagram", "night"): ["#nightprayer", "#bibleversesforsleep", "#christianreels", "#prayer", "#kjv"],
}
CTA = {
    "tiktok": "Follow for a verse every morning and every night.",
    "instagram": "Save this for later, and follow for a verse every morning and night.",
}
LINK_LINE = {
    "tiktok": "Full sleep readings: Blessed Prayers on YouTube.",
    "instagram": "Full sleep readings: Blessed Prayers on YouTube.",
}


def kind_of(text, title=""):
    t = title.lower()
    if "morning" in t:
        return "morning"
    if any(w in t for w in ("night", "sleep", "bedtime")):
        return "night"
    first = text.strip().lower()
    return "morning" if first.startswith("good morning") else "night" if "tonight" in first or "sleep" in first else "morning"


def verse_ref(text):
    m = re.search(r"\"\s*([1-3]?\s?[A-Z][a-z]+(?: of [A-Z][a-z]+)? \d+:\d+(?:-\d+)?) \(KJV\)", text)
    if m:
        return m.group(1)
    m = re.search(r"([1-3]?\s?[A-Z][a-z]+ \d+:\d+(?:-\d+)?) \(KJV\)", text)
    return m.group(1) if m else ""


def adapt(platform, text, title=""):
    if platform not in ("tiktok", "instagram") or text.endswith(MARK):
        return text
    kind = kind_of(text, title)
    lines = text.rstrip().splitlines()
    out = []
    for ln in lines:
        s = ln.strip()
        if s.startswith("#"):  # old hashtag line goes; new one is added at the end
            continue
        if "youtube.com" in s or "youtu.be" in s:
            out.append(LINK_LINE[platform])
            continue
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    ref = verse_ref(text)
    head = ("Night prayer before sleep" if kind == "night" else "Morning prayer for today") + (" | %s KJV" % ref if ref else "")
    body = "\n".join(out)
    # AI disclosure stays last before the tags
    ai = ""
    m = re.search(r"\n*(Narration: AI-generated voice\. The Word is real\.)\s*$", body)
    if m:
        ai, body = m.group(1), body[:m.start()].rstrip()
    parts = [head, "", body, "", CTA[platform]]
    if ai:
        parts += ["", ai]
    parts += ["", " ".join(TAGS[(platform, kind)])]
    return "\n".join(parts) + MARK


def adapt_card(card):
    if card.get("own_captions"):  # midday cartoons and extras keep the captions they came with (Dec 17 2026)
        return card
    title = card.get("channels", {}).get("youtube", {}).get("title", "")
    changed = False
    for p in ("tiktok", "instagram"):
        c = card.get("channels", {}).get(p)
        if c and "text" in c:
            new = adapt(p, c["text"], title)
            if new != c["text"]:
                c["text"], changed = new, True
    return changed


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else "queue/ready") + "/*.json")):
        card = json.load(open(f))
        if adapt_card(card):
            json.dump(card, open(f, "w"), ensure_ascii=False, indent=1)
            n += 1
    print("adapted", n, "cards")
