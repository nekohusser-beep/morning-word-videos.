import numpy as np, soundfile as sf, subprocess, os, json
from kokoro import KPipeline
from faster_whisper import WhisperModel
P=KPipeline(lang_code='a'); os.makedirs('out',exist_ok=True)
def say(t,v,sp=1.0): return np.concatenate([a.numpy() if hasattr(a,'numpy') else a for _,_,a in P(t,voice=v,speed=sp)])
def phone(a,lo=280,hi=3500):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'highpass=f={lo},lowpass=f={hi},acompressor=threshold=-20dB:ratio=3:makeup=2','-f','f32le','-'],input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32)
hv=("Hey, our heat quit. It's just blowing cold air, and it's getting chilly in here.","I'm sorry to hear that. Before anything else, do you smell gas, or anything burning?","No, nothing like that. It just won't warm up.","a technician","no heat")
sp=("Hey, our septic tank's backing up. It's coming up in the shower.","I'm sorry, that's a rough way to spend the evening. Is it still coming up right now, or has it stopped?","It stopped once we quit running water.","somebody","septic backup")
B=[("coastal-carolina-air","Coastal Carolina Air Conditioning","New Bern",hv,"eight o'clock tomorrow morning"),("scott-heating-air","Scott Heating and Air Conditioning","Goldsboro",hv,"nine o'clock tomorrow morning"),("jims-liquid-waste","Jim's Liquid Waste","Greenville",sp,"seven thirty Monday morning"),("craven-ag-services","Craven Ag Services","New Bern",sp,"eight o'clock tomorrow morning"),("quinn-heating-cooling","Quinn Heating and Cooling","Goldsboro",hv,"six o'clock tomorrow morning")]
W=WhisperModel('small.en',compute_type='int8'); sil=lambda s:np.zeros(int(24000*s),np.float32)
for slug,name,town,(c1,a2,c2,who,short),when in B:
    L=[("i",f"This is a sample call from I've Got An Agent, in Kinston. Both voices are computer made. Here's how it could sound when somebody calls {name} after hours."),
    ("a",f"Thanks for calling {name}. The office is closed right now, but I can help you. What's going on?"),("c",c1),("a",a2),("c",c2),
    ("a",f"Okay. What's the address, and what's the best number to reach you?"),("c",f"It's one hundred Sample Street, in {town}. And this number's fine."),
    ("a",f"Got it. I'm sending this over right now. I can put you down for {when}, or have {who} call you tonight. Which one's better?"),("c","The appointment's fine."),
    ("a",f"You're down for {when}. I'll text you to confirm. Thanks for calling {name}."),
    ("i",f"Then the owner gets one text. {short.capitalize()}, {town}, booked. Nobody had to stop what they were doing to grab the phone.")]
    x=[]
    for k,t in L:
        a=say(t,{'i':'am_michael','a':'af_heart','c':'am_puck'}[k],{'i':1.0,'a':1.0,'c':1.05}[k]); a=a/np.sqrt(np.mean(a[np.abs(a)>.01]**2))*.09
        if k=='c': a=phone(a); a=a/np.sqrt(np.mean(a[np.abs(a)>.01]**2))*.08
        if k=='a': a=phone(a,140,7000)
        x+=[a,sil(.75 if k=='i' else .42)]
    v=np.concatenate(x); v*=min(1,.9/np.abs(v).max()); sf.write(f'out/{slug}.wav',v,24000)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'out/{slug}.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','128k',f'out/sample-call-{slug}.mp3'],check=True); os.remove(f'out/{slug}.wav')
    open(f'out/{slug}.txt','w').write('SCRIPT\n'+'\n'.join(f'{k}: {t}' for k,t in L)+'\n\nHEARD\n'+' '.join(s.text for s in W.transcribe(f'out/sample-call-{slug}.mp3')[0]))
    print(slug,len(v)/24000)
