#!/bin/bash
# auto.sh URL... : each time N new clips are ready (or the run is over) send one pack to the next url. Pack number and names go to /content/packs.log
cd /content; N=${N:-6}; k=$(cat pk 2>/dev/null || echo 0)
for u in "$@"; do while :; do c=$(ls out/*_t1.mp4 2>/dev/null | xargs -n1 basename 2>/dev/null | grep -vxFf <(cat out/sent.txt 2>/dev/null; echo zzz) | wc -l); [ $c -ge $N ] && break; grep -q "ALL DONE\|time guard" r.log && [ $c -gt 0 ] && break; sleep 5; done
bash pack.sh "$u" > pk.log 2>&1; k=$((k+1)); echo $k > pk; echo "PACK$k $(grep ^PACK pk.log | awk '{print $3}' | sed 's/_t1.mp4//' | tr '\n' ' ') $(tail -1 put.log)" | tee -a packs.log; done; echo AUTO OVER
