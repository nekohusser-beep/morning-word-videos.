#!/bin/bash
# InfiniteTalk (Apache-2.0) lip-sync test on a free Kaggle T4. Where'd You Get That skit. $0.
set -x
SHA=${SHA:-main}; B=https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./$SHA
W=/tmp/it; OUT=/kaggle/working/it; mkdir -p $OUT
cd /tmp && [ -d it ] || git clone -q --depth 1 https://github.com/MeiGen-AI/InfiniteTalk it
cd $W
TV=$(python -c "import torch;print(torch.__version__.split('+')[0])"); echo "kaggle torch $TV"
case $TV in 2.4.1) XV=0.0.28.post1;; 2.5.1) XV=0.0.28.post3;; 2.6.0) XV=0.0.29.post3;; 2.7.0) XV=0.0.30;; 2.7.1) XV=0.0.31.post1;; 2.8.0) XV=0.0.32.post2;; *) XV="";; esac
if [ -n "$XV" ]; then pip install -q --no-deps xformers==$XV 2>&1|tail -2; else pip install -q xformers 2>&1|tail -2; fi
pip install -q misaki[en] easydict ftfy dashscope imageio-ffmpeg scikit-image loguru pyloudnorm optimum-quanto==0.2.6 scenedetect moviepy==1.0.3 decord librosa "xfuser>=0.4.1" demucs 2>&1|tail -1
python -c "import torch,xformers;print('torch',torch.__version__,'xformers',xformers.__version__)"
curl -sL $B/tests/kaggle-infinitetalk/patch_attn.py -o /tmp/pa.py && python /tmp/pa.py $W
python - <<'PY'
from huggingface_hub import snapshot_download as sd, hf_hub_download as hd
sd("Wan-AI/Wan2.1-I2V-14B-480P", local_dir="/tmp/it/weights/Wan2.1-I2V-14B-480P", ignore_patterns=["diffusion_pytorch_model*","*.mp4","examples/*","assets/*"])
sd("TencentGameMate/chinese-wav2vec2-base", local_dir="/tmp/it/weights/chinese-wav2vec2-base")
hd("TencentGameMate/chinese-wav2vec2-base","model.safetensors",revision="refs/pr/1",local_dir="/tmp/it/weights/chinese-wav2vec2-base")
sd("MeiGen-AI/InfiniteTalk", local_dir="/tmp/it/weights/InfiniteTalk", allow_patterns=["single/*","quant_models/*single_fp8*","quant_models/*t5*"])
PY
ls -la weights/InfiniteTalk/quant_models weights/InfiniteTalk/single; df -h /tmp | tail -1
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
QT=$(ls weights/InfiniteTalk/quant_models/*single_fp8*.safetensors | head -1)
for n in ${PICK:-b1 c1 b2 b3 c2 b4}; do
  date; python generate_infinitetalk.py --ckpt_dir weights/Wan2.1-I2V-14B-480P --wav2vec_dir weights/chinese-wav2vec2-base \
   --infinitetalk_dir weights/InfiniteTalk/single/infinitetalk.safetensors --input_json in/$n.json --size infinitetalk-480 \
   --sample_steps ${STEPS:-30} --mode streaming --motion_frame 9 --quant fp8 --quant_dir $QT --num_persistent_param_in_dit 0 \
   --sample_audio_guide_scale 4 --sample_text_guide_scale 5 --use_teacache --save_file $OUT/it_$n 2>&1 | grep -v Warn | tail -15
done
ls -la $OUT; date
