"""Sort Blessed Prayers comments with Kev (local server on 127.0.0.1:8009).
Input: kev/inbox/*.json  -> list of {"id":..., "author":..., "video":..., "text":...} (or plain strings)
Output: kev/out/<name>.md (readable) and kev/out/<name>.json (raw answers). Confidence < 0.8 = "CHECK" (a human looks)."""
import json, sys, pathlib, urllib.request, time
Q = json.loads(pathlib.Path("tools/kev/comment-triage.json").read_text())
ORDER = ["buyer", "question", "hostile", "testimony", "spam"]  # buyers first: traffic to existing listings
def ask(text):
    body = json.dumps({"state": text, "model": "kev-latest", "questions": Q}).encode()
    req = urllib.request.Request("http://127.0.0.1:8009/v1/systemone", body, {"content-type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=300))
def main(files):
    out = pathlib.Path("kev/out"); out.mkdir(parents=True, exist_ok=True)
    for f in files:
        f = pathlib.Path(f); items = json.loads(f.read_text())
        rows = []
        for it in items:
            it = {"text": it} if isinstance(it, str) else it
            t0 = time.time(); a = ask(it["text"])["answers"]
            k, r = a["kind"], a["reply"]
            rows.append({**it, "kind": k["choice"], "conf": round(k["confidence"], 2), "p": k["probabilities"],
                         "reply": r["choice"], "flag": "OK" if k["confidence"] >= 0.8 else "CHECK", "sec": round(time.time() - t0, 2)})
        rows.sort(key=lambda x: (ORDER.index(x["kind"]), -x["conf"]))
        (out / (f.stem + ".json")).write_text(json.dumps(rows, indent=1))
        md = [f"# Kev comment sort: {f.stem}", "", "| kind | conf | reply | flag | comment |", "|---|---|---|---|---|"]
        md += [f"| {x['kind']} | {x['conf']} | {x['reply']} | {x['flag']} | {x.get('author','')}: {x['text'][:140].replace('|','/')} |" for x in rows]
        (out / (f.stem + ".md")).write_text("\n".join(md) + "\n")
        print("\n".join(md))
if __name__ == "__main__":
    main(sys.argv[1:])
