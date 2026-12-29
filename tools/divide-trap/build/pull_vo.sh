#!/bin/bash
cd /home/claude/dt; mkdir -p takes
for k in 0 1 2 3 4 5 6 7; do
  gh api "repos/nekohusser-beep/morning-word-videos./contents?ref=tmp-dt-vo-$k" --jq '.[].name' 2>/dev/null | grep flac | while read n; do
    [ -s "takes/$n" ] || gh api "repos/nekohusser-beep/morning-word-videos./contents/$n?ref=tmp-dt-vo-$k" -H "Accept: application/vnd.github.raw" > "takes/$n"
  done
done
ls takes | wc -l
