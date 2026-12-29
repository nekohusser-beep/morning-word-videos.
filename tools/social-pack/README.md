# social-pack (Nov 29 2026)
The TikTok + Instagram side of the daily cards. YouTube has yt-push and IQ Vid; these two had nothing,
so they got YouTube's caption word for word (with #shorts and dead YouTube links).

captions.py rewrites the caption per platform (feeder.py runs it on every card before posting):
- first line = the words people search: "Morning prayer for today | <verse> KJV" / "Night prayer before sleep | <verse> KJV"
- TikTok: 5 niche tags incl. #christiantiktok, follow line. Instagram: 5 tags max (Instagram's cap since Dec 2025),
  #christianreels, "Save this" line (saves + shares drive Reels reach).
- #shorts and YouTube links removed (not clickable there); AI disclosure line kept.

Who posts: Buffer (TikTok blessedprayers48, Instagram blessed.prayers2025). YouTube cards go by yt-push.
Next pieces (not built yet): trend-sound + cover-frame pick per platform, TT/IG numbers into the daily readout,
OpenReply (Instagram comment-to-DM, waits on a free Meta developer app in Neko's name, Finish List B32).
