import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W,H,FPS=1080,1920,30
F='/usr/share/fonts/truetype/google-fonts/'
FB=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
FM=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
GOLD=(232,180,60)
BEAT=60/152.0; B0=0.07
items=[(1,'Devotional Journal','Instant download'),(5,'Faith Tees','Wear the Word'),(2,'Christian Books','Instant download'),(34,'Hardcover Journals','He is risen'),
(22,'Audiobooks','Listen anywhere'),(9,'Tees','Black & white'),(35,'Canvas Totes','Faith walk'),(23,'Christian Fiction','Instant download'),
(4,'Teen Money Guide','PDF + workbook'),(7,'Tees','Mind your business'),(17,'Fiction','Shimmer in the Dark'),(20,'Books','Mama\'s Boys'),
(3,'For the ADHD brain','Spiritual gifts test'),(26,'Marriage','Married Twice'),(28,'Devotionals','For women'),(33,'Legacy','Generational Wealth'),
(15,'Freedom','One Missed Prayer'),(36,'Fiction','Forgive Me, Father'),(21,'Novel','Built to Carry'),(29,'Boldness','Say Something About My Father'),
(16,'Workbooks','Be Still, My Soul'),(32,'Novel','Dying to Help You'),(27,'Devotional','She Feared the Lord'),(31,'Planner','7-Day Faith Reset'),(18,'Wall Art','I can hear the voice of God')]
CARD=700
def load_card(i):
    im=Image.open(f'assets/{i:03d}.jpg').convert('RGB')
    w,h=im.size
    if h>w*1.15: im=im.crop((0,0,w,int(w*1.15))); w,h=im.size
    sc=min(CARD/w,CARD/h); im2=im.resize((int(w*sc),int(h*sc)),Image.LANCZOS)
    im=Image.new('RGB',(CARD,CARD),(255,255,255)); im.paste(im2,((CARD-im2.width)//2,(CARD-im2.height)//2))
    c=Image.new('RGBA',(CARD+30,CARD+30),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,CARD+29,CARD+29),radius=40,fill=(255,255,255,255))
    m=Image.new('L',(CARD,CARD),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CARD-1,CARD-1),radius=30,fill=255)
    c.paste(im,(15,15),m); return c
cards=[load_card(i) for i,_,_ in items]
def heart(filled,size=64):
    h=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(h)
    d.ellipse((0,0,size-1,size-1),fill=(255,255,255,235))
    r=size*0.17; cx,cy=size/2,size/2+2
    pts=[(cx,cy+size*0.22)]
    for a in range(0,181,10):
        t=math.radians(a); pts.append((cx-r-r*math.cos(t),cy-size*0.06-r*math.sin(t)))
    for a in range(0,181,10):
        t=math.radians(a); pts.append((cx+r-r*math.cos(t),cy-size*0.06-r*math.sin(t)))
    d.polygon(pts,fill=(222,50,70) if filled else None,outline=(60,60,60),width=3)
    return h
H0,H1=heart(False),heart(True)
random.seed(7); stars=[(random.random()*W,random.random()*H,random.random()*2+1,random.random()) for _ in range(90)]
def bg(t):
    im=Image.new('RGB',(W,H),(8,8,14)); d=ImageDraw.Draw(im)
    pulse=math.exp(-((t-B0)%BEAT)/0.12)
    for r in range(900,0,-60):
        a=int((900-r)/900*55*(0.7+0.3*pulse)); d.ellipse((W/2-r,880-r,W/2+r,880+r),fill=(8+a,8+int(a*0.75),14))
    for x,y,s,ph in stars:
        yy=(y-t*40*s)%H; b=int(120+120*abs(math.sin(t*2+ph*6)))
        d.ellipse((x-s,yy-s,x+s,yy+s),fill=(b,int(b*0.8),int(b*0.35)))
    return im
def ease_out_back(x,s=1.7): x-=1; return 1+(s+1)*x**3+s*x**2
def text_c(d,y,txt,f,fill,stroke=0,sf=(0,0,0)):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf)
CAPS=[(11.5,13.6,'KINGDOM IMPACT SHOP'),(13.7,14.95,'WE WEAR THE WORD'),(15.0,16.15,'FAITH ON EVERY SHIRT'),(16.2,17.75,'LET YOUR VOICE BE HEARD'),
(17.8,19.6,'KINGDOM IMPACT SHOP'),(19.6,20.95,'ETSY DOT COM'),(21.0,21.75,'WEAR THE WORD'),(21.8,22.95,'MAKE THE IMPACT'),(23.0,24.1,'COME ON, COME ON')]
T_IN=4.41
END=24.17
STEP=2*BEAT
def product_frame(t):
    k=int((t-T_IN)//STEP); 
    if k<0 or k>=len(cards): return None
    lt=(t-T_IN)-k*STEP; card=cards[k]; style=k%4
    a_in=min(1,lt/0.2); a_out=max(0,(lt-(STEP-0.12))/0.12)
    if style==0: ang=(1-ease_out_back(a_in))*-200; sc=ease_out_back(a_in)
    elif style==1: ang=0; sc=1
    elif style==2: ang=0; sc=1.7-0.7*ease_out_back(a_in)
    else: ang=(1-a_in)*90; sc=ease_out_back(a_in)
    sc*= (1-a_out); ang+= a_out*120
    sc=max(sc,0.001)*(1+0.02*math.sin(lt*8))
    im=card
    if style==1:
        sx=max(0.02,abs(math.cos((1-min(1,a_in))*math.pi/2))) * (1-a_out) + (0.02 if a_out>0 else 0)
        im=card.resize((max(2,int(card.width*sx)),card.height))
    w=int(im.width*sc); h=int(im.height*sc)
    if w<4 or h<4: return None
    im=im.resize((w,h)); 
    if abs(ang)>0.5: im=im.rotate(ang,expand=True,resample=Image.BICUBIC)
    flash=max(0,1-lt/0.12) if style in (1,2) else 0
    return im,k,lt,flash
def draw_end(fr,t):
    lt=t-END; d=ImageDraw.Draw(fr)
    a=min(1,lt/0.25); s=ease_out_back(a)
    f=FB(int(96*s)) if s>0.05 else FB(5)
    text_c(d,230,'KINGDOM',f,GOLD,stroke=3); text_c(d,340,'IMPACT SHOP',FB(int(80*s)) if s>0.05 else FB(5),(255,255,255),stroke=3)
    # phone with real products scrolling
    PW,PH=560,980; px,py=(W-PW)//2,520
    sc=Image.new('RGB',(PW,PH),(255,255,255)); sd=ImageDraw.Draw(sc)
    off=int(lt*220)
    for i in range(10):
        c=cards[(i*3)%len(cards)].resize((255,255)); cx=14+(i%2)*271; cy=150+(i//2)*300-off
        sc.paste(c,(cx,cy),c)
    sd.rectangle((0,0,PW,130),fill=(255,255,255)); sd.rounded_rectangle((18,40,PW-18,104),radius=32,fill=(238,238,240))
    sd.text((50,54),'kingdomimpactshop.etsy.com',font=FM(25),fill=(25,25,25))
    m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW-1,PH-1),radius=56,fill=255)
    d.rounded_rectangle((px-14,py-14,px+PW+14,py+PH+14),radius=68,fill=(20,20,24),outline=(80,80,86),width=3)
    fr.paste(sc,(px,py),m)
    u='kingdomimpactshop.etsy.com'; f=FB(38); w=d.textlength(u,font=f); x=(W-w)/2; y=1570
    d.rounded_rectangle((x-26,y-12,x+w+26,y+58),radius=36,fill=GOLD); d.text((x,y),u,font=f,fill=(15,15,15))
    text_c(d,1665,'WEAR THE WORD. MAKE THE IMPACT.',FM(34),(235,235,235))
def frame(t):
    fr=bg(t); d=ImageDraw.Draw(fr)
    if t<T_IN:
        # logo spin-in on the build
        a=min(1,t/1.6); s=ease_out_back(a) if t>0.2 else 0
        sx=abs(math.cos((1-a)*math.pi*2))
        if s>0.05:
            tl=Image.new('RGBA',(W,500),(0,0,0,0)); td=ImageDraw.Draw(tl)
            td.text((W/2,170),'KINGDOM',font=FB(128),fill=GOLD,anchor='mm',stroke_width=4,stroke_fill=(40,25,0))
            td.text((W/2,320),'IMPACT SHOP',font=FB(94),fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
            tl=tl.resize((max(2,int(W*s*max(sx,0.03))),max(2,int(500*s))))
            fr.paste(tl,((W-tl.width)//2,880-tl.height//2),tl)
        if t>2.2: text_c(d,1180,'Faith-made goods, books & tees',FM(40),(220,220,220))
        if t>3.2: text_c(d,1250,'all in one shop',FM(40),GOLD)
        bflash=max(0,1-abs(t-1.62)/0.15)
        if bflash>0: fr=Image.blend(fr,Image.new('RGB',(W,H),(255,240,200)),0.5*bflash)
    elif t<END:
        p=product_frame(t)
        if p:
            im,k,lt,flash=p
            x=(W-im.width)//2; y=880-im.height//2
            sh=Image.new('RGBA',im.size,(0,0,0,0)); fr.paste(im,(x,y),im)
            if lt>0.25 and lt<STEP-0.12:
                hx,hy=x+im.width-110,y+40
                fr.paste(H1 if lt>0.45 else H0,(hx,hy),H1 if lt>0.45 else H0)
                _,cat,sub=items[k]
                d=ImageDraw.Draw(fr); f=FB(40); w=d.textlength(cat.upper(),font=f)
                d.rounded_rectangle(((W-w)/2-24,1290,(W+w)/2+24,1356),radius=33,fill=GOLD); d.text(((W-w)/2,1298),cat.upper(),font=f,fill=(12,12,12))
                text_c(d,1372,sub,FM(34),(230,230,230))
            if flash>0: fr=Image.blend(fr,Image.new('RGB',(W,H),(255,255,255)),0.35*flash)
        d=ImageDraw.Draw(fr)
        for a,b,txt in CAPS:
            if a<=t<b:
                pop=ease_out_back(min(1,(t-a)/0.15)); f=FB(max(10,int(78*pop)))
                w=d.textlength(txt,font=f)
                if w>680: f=FB(max(10,int(78*pop*680/w)))
                text_c(d,250,txt,f,(255,255,255),stroke=5)
        text_c(d,1760,'kingdomimpactshop.etsy.com',FM(30),(200,200,200))
    else:
        draw_end(fr,t)
    # small brand bug
    return fr
if __name__=='__main__':
    import sys
    T=float(sys.argv[1]); os.makedirs('a2f',exist_ok=True)
    n=int(T*FPS)
    for i in range(n):
        frame(i/FPS).save(f'a2f/{i:04d}.jpg',quality=92)
    print('frames',n)
