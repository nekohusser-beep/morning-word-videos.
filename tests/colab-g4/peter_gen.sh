#!/bin/bash
# generate only. $1 = raw base. env: CAP minutes, SM/SC scene files (set SM=none or SC=none to skip), TAKES, SEEDTAG
B=$1; cd /content; curl -sfL $B/run_g4.py -o r.py
export IMG_BASE=$B/img_peter/ CAP_MIN=${CAP:-45} TAKES=${TAKES:-1}
SM=${SM:-scenes_peter_m.txt}; SC=${SC:-scenes_peter_c.txt}
[ $SM != none ] && SCENES_URL=$B/$SM TAG=m$ST ISTR=${IS:-0.7} IMGC=${IC:-35} python3 r.py
[ $SC != none ] && SCENES_URL=$B/$SC TAG=c$ST ISTR=0.9 IMGC=18 python3 r.py
ls -la out/*.mp4; echo SCRIPT DONE
