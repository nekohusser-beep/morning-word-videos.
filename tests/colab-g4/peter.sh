#!/bin/bash
# Peter on the water. $1 = raw base url of this folder, $2.. = upload urls (one per pack). Env ONLY=regex limits shots, TAKE=suffix
B=$1; shift; cd /content; curl -sfL $B/run_g4.py -o r.py
export IMG_BASE=$B/img_peter/ CAP_MIN=${CAP:-45} TAKES=${TAKES:-1}
SCENES_URL=$B/${SM:-scenes_peter_m.txt} TAG=m ISTR=${IS:-0.7} IMGC=${IC:-35} python3 r.py
[ -z "$MONLY" ] && SCENES_URL=$B/scenes_peter_c.txt TAG=c ISTR=0.9 IMGC=18 python3 r.py
cd out; ls -la *.mp4; n=0; pack(){ a=(); m=(); i=0; for f in "$@"; do a+=(-i $f); m+=(-map $i); i=$((i+1)); echo "PACK $n $f"; done; ffmpeg -y -loglevel error "${a[@]}" "${m[@]}" -c copy ../k$n.mkv; }
F=($(ls *_t?.mp4 | grep -E "${ONLY:-.}")); U=("$@"); K=${#U[@]}; S=$(( (${#F[@]}+K-1)/K ))
for ((n=0;n<K;n++)); do G=(${F[@]:n*S:S}); [ ${#G[@]} -eq 0 ] && continue; pack ${G[@]}; ls -la ../k$n.mkv; curl -s -w "PUT $n %{http_code}\n" -o /dev/null -X PUT --data-binary @../k$n.mkv -H 'Content-Type: video/x-matroska' "${U[$n]}"; done
echo SCRIPT DONE
