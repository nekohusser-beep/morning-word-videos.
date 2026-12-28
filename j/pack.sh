#!/bin/bash
# pack clips not sent yet into mkv and PUT. $1.. = upload urls
cd /content/out; touch sent.txt; F=($(ls *_t?.mp4 | grep -vxFf sent.txt)); U=("$@"); K=${#U[@]}; S=$(( (${#F[@]}+K-1)/K ))
for ((n=0;n<K;n++)); do G=(${F[@]:n*S:S}); [ ${#G[@]} -eq 0 ] && continue; a=(); m=(); i=0; for f in "${G[@]}"; do a+=(-i $f); m+=(-map $i); i=$((i+1)); echo "PACK $n $f"; done
ffmpeg -y -loglevel error "${a[@]}" "${m[@]}" -c copy ../k$n.mkv; ls -la ../k$n.mkv
curl -s -w "PUT $n %{http_code}\n" -o /dev/null -X PUT --data-binary @../k$n.mkv -H 'Content-Type: video/x-matroska' "${U[$n]}" | tee -a ../put.log; tail -1 ../put.log | grep -q " 20" && printf '%s\n' "${G[@]}" >> sent.txt; done
echo PACK DONE
