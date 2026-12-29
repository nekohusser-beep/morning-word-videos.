# Round 7: re-voiced lines (clean ref, 10 steps) + de-air EQ (clean2), keep the current blurred/fixed avatar video.
import json, os, subprocess, sys, shutil
sys.path.insert(0,'/home/claude/svc'); import clean2 as clean
M='/home/claude/ps91m'; AV='/home/claude/ps91av'; O='/home/claude/svc/outc'
tl=json.load(open(M+'/tl.json')); miss=[]
for x in tl:
    if 'f' not in x: continue
    f=x['f']; vc=f'{O}/a103fix.wav' if f=='a103.wav' else f'{O}/{f}'
    src='/home/claude/svc/a103fix.wav' if f=='a103.wav' else f'{M}/{f}'
    if not os.path.exists(vc): miss.append(f); continue
    clean.run(src, vc, f'{M}/nv/{f}', 24000)
assert not miss, miss
shutil.copy(M+'/tl.json', M+'/tl_kokoro.json')
tl2=[dict(x, f='nv/'+x['f']) if 'f' in x else x for x in tl]
json.dump(tl2, open(M+'/tl.json','w'), indent=1)
try:
    subprocess.check_call(['python3','asm_ps91.py','audio'], cwd=M)
finally:
    shutil.copy(M+'/tl_kokoro.json', M+'/tl.json')
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',M+'/Psalm-91-Before-You-Walk-Out-the-Door.mp4','-i',M+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',M+'/master_nekovoice.mp4'])
for k in ['o1','o2','o3','o4','o5','c1','c2','c3','c4','c5','c6','c7']:
    src=f'/home/claude/svc/av/av_{k}.wav'; vc=f'{O}/av_{k}.wav'; cl=f'/home/claude/svc/av/clean_{k}.wav'
    clean.run(src, vc, cl, 24000)
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',f'{AV}/clip_{k}.mp4','-i',cl,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000',f'/tmp/sw_{k}.mp4'])
    os.replace(f'/tmp/sw_{k}.mp4', f'{AV}/clip_{k}.mp4')
subprocess.check_call(['/usr/bin/python3','splice.py','all'], cwd=AV, env=dict(os.environ, MASTER=M+'/master_nekovoice.mp4'))
print('DONE')
