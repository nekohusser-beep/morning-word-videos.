"""Voice gate for every finished video, run by every route that sends a video out (Neko Dec 25 2026:
"The voice naturalizer should be ran on all videos as part of the quality check").

    from check import gate_video          # tools/voice-gate on sys.path
    ok, why = gate_video("/path/video.mp4", label="job or card name")

Runs gate.py on the file's audio (UTMOS naturalness on 10 s windows + flatness). Results are kept in
tools/voice-gate/ledger.json by the file's sha256, so a file gated once (by the feeder, a build, or the
uploader) is not gated again, and there is a record that every video that went out was checked.
CLI: python3 check.py FILE [FILE ...]   (exit 1 if any FAIL)
"""
import hashlib, json, os, subprocess, sys, tempfile, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "ledger.json")


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _ledger():
    try:
        return json.load(open(LEDGER, encoding="utf-8"))
    except Exception:
        return {}


def gate_video(path, label=""):
    """Returns (True, summary) on PASS, (False, reason) on FAIL or when the gate could not run.
    A gate that cannot run is a FAIL: nothing goes out unchecked."""
    sha = _sha(path)
    led = _ledger()
    if sha in led:
        r = led[sha]
        return r["pass"], ("cached: " + r["summary"])
    out = tempfile.mktemp(suffix=".json")
    p = subprocess.run([sys.executable, os.path.join(HERE, "gate.py"), out, path], capture_output=True, text=True)
    try:
        r = json.load(open(out))[0]
    except Exception:
        return False, "voice gate could not run: " + (p.stderr or p.stdout)[-300:].replace("\n", " ")
    summary = "%s mean %s min %s flat %s%s" % ("PASS" if r["pass"] else "FAIL", r["mos_mean"], r["mos_min"], r["flat"],
                                                ("; " + "; ".join(r["why"])) if r["why"] else "")
    led = _ledger()
    led[sha] = {"pass": r["pass"], "summary": summary, "label": label or os.path.basename(path),
                "mos_mean": r["mos_mean"], "mos_min": r["mos_min"], "flat": r["flat"],
                "time_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    json.dump(led, open(LEDGER, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return r["pass"], summary


if __name__ == "__main__":
    bad = 0
    for f in sys.argv[1:]:
        ok, why = gate_video(f)
        print("PASS" if ok else "FAIL", os.path.basename(f), why)
        bad += not ok
    sys.exit(1 if bad else 0)
