# retakes with more motion, then pack and PUT to $1
B=https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./59e09edd41cb4e694ab7381905982cd925187066/tests/colab-g4
curl -sfL $B/run_g4.py -o /content/r2.py; cd /content
export SCENES_URL=$B/scenes_storm_v3b.txt IMG_BASE=$B/img/ CAP_MIN=38 TAKES=1
TAG=m ISTR=0.7 IMGC=35 python3 r2.py; TAG=n ISTR=0.5 IMGC=40 python3 r2.py
cd out; a=(); m=(); i=0; for f in *m_t1.mp4 *n_t1.mp4; do a+=(-i $f); m+=(-map $i); i=$((i+1)); echo $f; done
ffmpeg -y -loglevel error "${a[@]}" "${m[@]}" -c copy ../d.mkv; ls -la ../d.mkv
curl -s -w "PUT %{http_code}\n" -o /dev/null -X PUT --data-binary @../d.mkv -H 'Content-Type: video/x-matroska' "$1"
