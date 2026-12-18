#!/bin/bash
# InfiniteTalk (Apache-2.0) lip-sync test on a free Kaggle T4. Where'd You Get That skit. $0.
set -x
SHA=${SHA:-main}; B=https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./$SHA
W=/tmp/it; OUT=/kaggle/working/it; mkdir -p $OUT
cd /tmp && [ -d it ] || git clone -q --depth 1 https://github.com/MeiGen-AI/InfiniteTalk it
cd $W && git checkout -q -- . 
curl -sL $B/tests/kaggle-infinitetalk/xformers_shim.py -o /tmp/xs.py && python /tmp/xs.py
for p in "misaki[en]" easydict ftfy dashscope imageio-ffmpeg scikit-image loguru pyloudnorm optimum-quanto==0.2.6 scenedetect moviepy==1.0.3 decord librosa demucs; do pip install -q "$p" >/dev/null 2>&1 || pip install -q --no-deps "$p" >/dev/null 2>&1 || echo "PIPFAIL $p"; done; python -c "import optimum.quanto" || echo "PIPFAIL quanto import"; pip install -q --no-deps "xfuser>=0.4.1" 2>&1|tail -1; pip install -q yunchang distvae 2>&1|tail -1
python -c "import torch,xformers;print('torch',torch.__version__,'xformers',xformers.__version__)"
curl -sL $B/tests/kaggle-infinitetalk/patch_attn.py -o /tmp/pa.py && python /tmp/pa.py $W
python - <<'PY'
from huggingface_hub import snapshot_download as sd, hf_hub_download as hd
sd("Wan-AI/Wan2.1-I2V-14B-480P", local_dir="/tmp/it/weights/Wan2.1-I2V-14B-480P", ignore_patterns=["diffusion_pytorch_model*","models_t5*","*.mp4","examples/*","assets/*"])
sd("TencentGameMate/chinese-wav2vec2-base", local_dir="/tmp/it/weights/chinese-wav2vec2-base")
hd("TencentGameMate/chinese-wav2vec2-base","model.safetensors",revision="refs/pr/1",local_dir="/tmp/it/weights/chinese-wav2vec2-base")
sd("MeiGen-AI/InfiniteTalk", local_dir="/tmp/it/weights/InfiniteTalk", allow_patterns=["quant_models/infinitetalk_single_int8_lora.*","quant_models/t5_fp8.safetensors","quant_models/t5_map_fp8.json","quant_models/quant.json"])
PY
ls -la weights/InfiniteTalk/quant_models; du -sh weights/*; df -h /tmp | tail -1
mkdir -p in && for f in skb.png skc.png; do curl -sL $B/tests/kaggle-ltx/img/$f -o in/$f; done
curl -sL $B/tools/ki-promo/masters/KI-Ad2-WhereDidYouGetThat.mp4 -o in/ad2.mp4
curl -sL $B/tests/kaggle-infinitetalk/segs.json -o in/segs.json
ffmpeg -v error -y -i in/ad2.mp4 -vn -ac 2 -ar 44100 in/ad2.wav
python -m demucs --two-stems vocals -n htdemucs -o in/sep in/ad2.wav 2>&1|tail -1
python - <<'PY'
import json,subprocess
for n,img,a,b,p in json.load(open('/tmp/it/in/segs.json')):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i','/tmp/it/in/sep/htdemucs/ad2/vocals.wav','-ac','1','-ar','16000',f'/tmp/it/in/{n}.wav'],check=True)
    json.dump({"prompt":p,"cond_video":f"/tmp/it/in/{img}","cond_audio":{"person1":f"/tmp/it/in/{n}.wav"}},open(f'/tmp/it/in/{n}.json','w'))
PY
curl -sL $B/tests/kaggle-infinitetalk/importfix.sh -o /tmp/if.sh && bash /tmp/if.sh
QT=weights/InfiniteTalk/quant_models/infinitetalk_single_int8_lora.safetensors
for n in ${PICK:-b1 c1 b2 b3 c2 b4}; do
  date; python generate_infinitetalk.py --ckpt_dir weights/Wan2.1-I2V-14B-480P --wav2vec_dir weights/chinese-wav2vec2-base \
   --infinitetalk_dir weights/InfiniteTalk/single/infinitetalk.safetensors --input_json in/$n.json --size infinitetalk-480 \
   --sample_steps ${STEPS:-8} --sample_shift 2 --mode streaming --motion_frame 9 --quant int8 --quant_dir $QT --num_persistent_param_in_dit 0 \
   --sample_audio_guide_scale 2 --sample_text_guide_scale 1 --save_file $OUT/it_$n 2>&1 2>&1 | grep -v -i warn | tail -25
done
ls -la $OUT; date
