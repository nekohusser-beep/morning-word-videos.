#!/bin/bash
# $1 raw base. env: SHEET=url of still sheet, SC=scene file, ST=tag, IS/IC strength and compression
B=$1; cd /content; curl -sfL $B/run_g4.py -o r.py; curl -sfL $B/prep_zion.py -o prep.py; curl -sfL $B/${SC:-scenes_zion.txt} -o sc.txt
curl -sfL "$SHEET" -o sheet.jpg; python3 prep.py sheet.jpg /content/st || exit 1
sed -i 's/^NEG = .*/NEG = "cartoon, painting, illustration, video game, cgi, blurry, low quality, warped, flicker, text, watermark, subtitles, talking, open mouth, lip sync, deformed face, extra fingers"/; s/20261226/int(os.environ.get("SEED","20261228"))/' r.py
export IMG_BASE=file:///content/st/ SCENES_URL=file:///content/sc.txt TAG=${ST:-a} CAP_MIN=${CAP:-60} TAKES=${TAKES:-1} ISTR=${IS:-0.9} IMGC=${IC:-18}
python3 r.py; ls -la out/*.mp4; echo SCRIPT DONE
