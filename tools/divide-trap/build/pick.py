import json, re, difflib, glob, os, shutil, numpy as np, soundfile as sf
T = json.load(open('tx_takes.json')); L = json.load(open('/home/claude/morning-word-videos._/tools/divide-trap/tr_lines.json'))
NUM = {'80': 'eighty'}
TEMPO = 0.95
def norm(w):
    w = w.lower().replace('’', "'"); w = re.sub(r"[^a-z0-9']", '', w).strip("'"); w = NUM.get(w, w)
    return w.replace("'", '')
out = {}; rep = []
os.makedirs('vo', exist_ok=True)
for l in L:
    want = l['text'].split(); wn = [norm(w) for w in want]
    cands = []
    for k in sorted(T):
        if not k.startswith(l['name'] + '_t'): continue
        heard = [w for w in T[k]['words'] if norm(w['text'])]
        hn = [norm(w['text']) for w in heard]
        ratio = difflib.SequenceMatcher(None, wn, hn).ratio()
        a, sr = sf.read(f'takes_trim/{k}.wav'); dur = len(a) / sr
        cands.append((k, ratio, dur, heard, hn))
    exact = [c for c in cands if c[4] == wn]
    pool = exact or sorted(cands, key=lambda c: -c[1])[:1]
    med = float(np.median([c[2] for c in pool]))
    pool = [c for c in pool if c[2] >= 0.8 * med] or pool
    k, ratio, dur, heard, hn = max(pool, key=lambda c: c[2])
    # map every script word to a time (exact = 1:1; otherwise interpolate through the matches)
    ts = [None] * len(wn)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wn, hn).get_opcodes():
        if tag == 'equal':
            for d in range(i2 - i1): ts[i1 + d] = (heard[j1 + d]['start'], heard[j1 + d]['end'])
    known = [i for i, t in enumerate(ts) if t]
    for i in range(len(ts)):
        if ts[i] is None:
            lo = max([x for x in known if x < i], default=None); hi = min([x for x in known if x > i], default=None)
            t0 = ts[lo][1] if lo is not None else 0.0; t1 = ts[hi][0] if hi is not None else dur
            n0 = lo if lo is not None else -1; n1 = hi if hi is not None else len(ts)
            st = t0 + (t1 - t0) * (i - n0 - 1) / max(n1 - n0 - 1, 1); ts[i] = (st, st + (t1 - t0) / max(n1 - n0 - 1, 1))
    import subprocess
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'takes_trim/{k}.wav', '-af', f'atempo={TEMPO}', '-ar', '24000', f"vo/{l['name']}.wav"], check=True)
    ts = [(t[0] / TEMPO, t[1] / TEMPO) for t in ts]
    a, sr = sf.read(f"vo/{l['name']}.wav"); dur = len(a) / sr; e = np.abs(a); idx = np.where(e > 0.04 * e.max())[0]
    lead = idx[0] / sr; tail = (len(a) - idx[-1]) / sr
    heard2 = [[w, round(t[0], 3), round(t[1], 3)] for w, t in zip(want, ts)]
    heard2[0][1] = round(lead, 3); heard2[-1][2] = round(dur - tail, 3)
    out[l['name']] = {'dur': round(dur, 3), 'lead': round(lead, 3), 'tail': round(tail, 3), 'heard': heard2, 'take': k}
    rep.append(f"{l['name']:5s} {k:10s} exact={len(exact)}/{len(cands)} dur={dur:.2f} wps={len(wn) / (dur - lead - tail):.2f} | " + ' '.join(hn))
json.dump(out, open('align.json', 'w'), indent=1)
print('\n'.join(rep))
tot = sum(v['dur'] - v['lead'] - v['tail'] for v in out.values()); nw = sum(len(v['heard']) for v in out.values())
print('talking seconds', round(tot, 2), 'words', nw, 'wps', round(nw / tot, 2))
