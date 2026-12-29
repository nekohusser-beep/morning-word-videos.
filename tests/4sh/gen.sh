#!/bin/bash
# $1 = raw base of tests. Three Shorts, Dec 28 2026. env: SM/SC scene files or none, ST tag, CAP minutes, TAKES
B=$1; cd /content; curl -sfL $B/colab-g4/run_g4.py -o r.py
sed -i 's/^NEG = .*/NEG = "cartoon, painting, illustration, video game, blurry, low quality, warped, flicker, text, watermark, subtitles, logo, talking, lip sync, deformed face, extra fingers, extra limbs, morphing"/; s/20261226/int(os.environ.get("SEED","20261228"))/' r.py
export IMG_BASE=$B/4sh/img/ CAP_MIN=${CAP:-105} TAKES=${TAKES:-1}
SM=${SM:-scenes_4sh_m.txt}; SC=${SC:-scenes_4sh_c.txt}
[ $SC != none ] && SCENES_URL=$B/4sh/$SC TAG=c$ST ISTR=${ISC:-0.9} IMGC=${ICC:-18} python3 r.py
[ $SM != none ] && SCENES_URL=$B/4sh/$SM TAG=m$ST ISTR=${IS:-0.7} IMGC=${IC:-35} python3 r.py
ls -la out/*.mp4; echo SCRIPT DONE
