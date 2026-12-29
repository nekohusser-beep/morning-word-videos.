# pushwork.sh TAG -> branch tmp-s1227-work-TAG with voice.wav timeline.json shots.json bed.mp3
set -e; S=/tmp/claude-0/-home-claude-morning-word-videos-/ee397e9b-3446-5804-9173-10485614b990/scratchpad; B=/home/claude/morning-word-videos./reports/sleep-shift/2026-12-27/build
d=$S/wb_$1; rm -rf $d; mkdir -p $d; cp $S/asm_$1/voice.wav $S/asm_$1/timeline.json $d/; cp $B/shots_$1.json $d/shots.json; cp $B/../../2026-12-26/build/bed_cut.mp3 $d/bed.mp3
cd $d; git init -q; git checkout -q -b tmp-s1227-work-$1; git add -A; git -c user.name=claude -c user.email=noreply@anthropic.com commit -qm w; git push -qf https://github.com/nekohusser-beep/morning-word-videos. HEAD:tmp-s1227-work-$1 2>&1 | grep -v remote || true
