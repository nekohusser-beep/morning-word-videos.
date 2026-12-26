# shotgrid.sh TAG COLS -> out/TAG_grid*.jpg one frame per shot
R=nekohusser-beep/morning-word-videos.; S=/tmp/claude-0/-home-claude-morning-word-videos-/f9f4dbda-2e2d-5cc5-9a28-a446eb6393f3/scratchpad
cd $S; d=out/g_$1; rm -rf $d; mkdir -p $d
bash rel.sh $1 | grep -E "preview-480p.mp4|shots_used" | while read id n s; do gh api repos/$R/releases/assets/$id -H "Accept: application/octet-stream" > $d/$( [[ $n == *mp4 ]] && echo p.mp4 || echo su.json); done
cd $d; python3 - <<'P'
import json,subprocess
S=json.load(open('su.json'))
for k,s in enumerate(S):
    t=(s['t0']+s['t1'])/2
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i','p.mp4','-frames:v','1','-vf',f"scale=-2:240,drawtext=text='{k} {s['clip']}':x=4:y=4:fontsize=13:fontcolor=yellow:box=1:boxcolor=black",f'f{k:03d}.jpg'])
print(len(S))
P
ffmpeg -v error -y -pattern_type glob -i 'f*.jpg' -vf tile=${2}x10 -frames:v 1 ../${1}_grid.jpg
