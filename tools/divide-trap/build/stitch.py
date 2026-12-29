import sys, glob, os, json, cv2, numpy as np
D='/tmp/claude-tool-results/05ae7814-91bb-592f-8890-3d11bf09fdb2/'
used=json.load(open('gem/used.json')) if os.path.exists('gem/used.json') else []
name=sys.argv[1]
pngs=sorted([f for f in glob.glob(D+'*.png') if f not in used], key=lambda f: os.path.basename(f).split('-')[5])
tiles=[cv2.imread(f) for f in pngs]
tiles=[(f,t) for f,t in zip(pngs,tiles) if t is not None and t.shape[:2]==(636,1080)][:4]
assert len(tiles)==4, len(tiles)
import itertools
def err(order):
    return sum(float(np.abs(tiles[order[k]][1][428:636].astype(int)-tiles[order[k+1]][1][0:208].astype(int)).mean()) for k in range(3))
best=min(itertools.permutations(range(4)), key=err); print('order',best,'seam err',round(err(best),2))
assert err(best)<3, 'bad seams'
out=np.zeros((1920,1080,3),np.uint8)
for k,i in enumerate(best): out[428*k:428*k+636]=tiles[i][1]
cv2.imwrite(f'gem/{name}.png',out); json.dump(used+[f for f,_ in tiles],open('gem/used.json','w'))
print(name,'ok')
