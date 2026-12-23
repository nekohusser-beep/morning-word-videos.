#!/bin/bash
n=$1; id=$2; best=""
for res in uhd_3840_2160 uhd_4096_2160 uhd_2560_1440 hd_2560_1440 hd_1920_1080 hd_2048_1080 hd_1920_1012 hd_1920_1018 hd_1920_1088 hd_1280_720 hd_1366_720; do
  for fps in 25 30 24 50 60; do u="https://videos.pexels.com/video-files/$id/$id-${res}_${fps}fps.mp4"
    c=$(curl -s -o /dev/null -w '%{http_code}' -I -A Mozilla/5.0 --max-time 10 "$u"); if [ "$c" = 200 ]; then best=$u; break 2; fi; done; done
echo "$n|$id|$best"
