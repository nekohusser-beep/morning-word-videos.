import os,time,numpy as np,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
K=os.environ['K']; who,d=K[0],int(K[1])
T={
'W':"Girl, stop it. You did not just send me that. I'm dead. I am literally dead. Somebody come get her, because I cannot breathe.",
'M':"Man, look at all this traffic. I have been up since four o'clock this morning. This job is killing me. And I still have two more hours to go.",
'T':"Lord, I just cleaned this kitchen. I have not sat down one time all day. These kids are driving me crazy. I just need five minutes to myself.",
'G':"Look at you, sweet baby. Grandma has been praying for you a long time. Lord, bless this child, and keep him all his days. Thank you, Jesus. Thank you.",
'C':"Good afternoon, sir. Right this way, please. This one cooks just like your grandmother. This one has not missed a day at the gym in six years. And this one runs her own company. Sir, we do not carry her here, and nobody else does either.",
'B':"I appreciate you showing me around, ma'am, and every one of them is beautiful. But let me be honest with you. I want one who has all of it, and she has to love God. That matters to me more than anything.",
'A':"Fear not, Daniel: for from the first day that thou didst set thine heart to understand, and to chasten thyself before thy God, thy words were heard, and I am come for thy words. But the prince of the kingdom of Persia withstood me one and twenty days: but, lo, Michael, one of the chief princes, came to help me."}
I={
'W':["African American woman, 28 years old, from Atlanta. Natural Black American voice and rhythm. Medium-low pitched, warm, full chest voice with a little rasp. She is cracking up on the couch, laughing through the words, talking to her best friend. Grown woman, never girlish, never high pitched.",
     "A grown Black woman in her late twenties with a rich, warm, medium-low voice and an African American Southern accent. Relaxed and funny, chuckling while she talks, like she is on the phone with her cousin. Real everyday speech."],
'M':["African American man, 48 years old, a mechanic from North Carolina. Natural Black Southern accent. Very deep, heavy, gravelly bass voice. Worn out, slow, talking low to himself in his truck after a double shift, with a heavy sigh.",
     "A middle-aged Black working man with a low, rough, tired baritone and an African American Southern accent. Slow and heavy, fed up, rubbing his face in traffic. Low pitch the whole time, never excited, never high."],
'T':["African American mother, 36 years old. Natural Black American voice, medium-low pitch, warm but worn out. She is exhausted at the end of the day, speaking slowly with a long sigh, half talking to herself in a messy kitchen. Grown woman, never girlish.",
     "A tired Black woman in her late thirties with a low, slightly husky voice and an African American accent. Drained, flat out of patience, breathing out as she talks, still loving. Low pitch, slow, real."],
'G':["African American grandmother, 74 years old, from the deep South, a church mother. Aged voice, low and a little shaky with a soft rasp, slow Black Southern accent. She is praying quietly over a newborn asleep in her arms, tender and full of faith.",
     "An elderly Black Southern woman in her seventies with a deep, weathered, honeyed voice and a slow church rhythm. Soft, close, loving, an old woman's natural quaver, whispering a prayer over her grandbaby."],
'C':["Asian American woman, 60 years old, head saleswoman in a grand old luxury store. Mature, low, refined voice, slow and exact, polite and a little dry. An older woman's voice with age in it, never young, never bubbly.",
     "A dignified older Asian woman about sixty with a cool, low, elegant voice and very precise English. Calm, unhurried, quietly amused, speaking to a customer. Mature and slightly husky."],
'B':["African American man, 36 years old, well dressed, from Charlotte. Natural Black American voice, smooth deep baritone, relaxed and sincere, respectful, talking face to face with an older saleswoman.",
     "A Black man in his mid thirties with a warm, low, chesty baritone and an African American accent. Calm, honest, a little shy about it, thinking before he speaks. Real conversation."],
'A':["A mighty angel in the form of a Middle Eastern man. Very deep, powerful, resonant voice with a light Hebrew accent, slow and majestic, calm authority with kindness in it, speaking to a frightened old man.",
     "A Middle Eastern warrior about forty with a deep, strong, noble voice and a slight Israeli accent, every word clear. Commanding but gentle, slow, full of weight, like thunder held back."]}
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32); os.makedirs('out',exist_ok=True)
for s in range(5):
    torch.manual_seed(1600+100*d+s); t0=time.time(); w,sr=m.generate_voice_design(text=T[who],language="English",instruct=I[who][d])
    x=np.asarray(w[0],np.float32).reshape(-1); sf.write(f"out/{who}{d}{s}.wav",x,int(sr)); print(K,s,len(x)/sr,round(time.time()-t0),flush=True)
