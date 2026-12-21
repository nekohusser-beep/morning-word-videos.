from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import glob
S='/tmp/claude-0/-home-claude-morning-word-videos-/dfd7a7ca-e7b6-5fb9-8c9c-a3f1e2304a7d/scratchpad/'
F=glob.glob(S+'old/tools/long-broll/fonts/*');M=[f for f in F if 'Montserrat' in f];C=[f for f in F if 'Cormorant' in f][0]
def mf(s):
    f=ImageFont.truetype(sorted(M,key=lambda x:'ExtraBold' not in x)[0],s)
    try: f.set_variation_by_axes([800])
    except Exception: pass
    return f
def go(src,out,h,x0,y0,lines,verse,br=1.2):
    im=Image.open(S+'frames/'+src).convert('RGB');im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(1.25);c=Image.new('RGB',(1280,720));c.paste(im,(x0,y0))
    g=Image.new('L',(1280,1));[g.putpixel((x,0),int(255*max(0,min(1,(760-x)/420))*.93)) for x in range(1280)]
    c.paste(Image.new('RGB',(1280,720)),(0,0),g.resize((1280,720)));d=ImageDraw.Draw(c)
    for t,s,y,col in lines:d.text((58,y),t,font=mf(s),fill=col,stroke_width=5,stroke_fill='black')
    d.text((64,620),verse,font=ImageFont.truetype(C,54),fill=(255,235,200),stroke_width=3,stroke_fill='black');c.save(out,quality=92)
Y=(255,190,50);W=(255,255,255);O=S+'old/reports/sleep-shift/2026-12-21/'
go('mirror_look_1.jpg',O+'feel-unloved-thumbnail.jpg',1150,-190,-190,[("DOES ANYBODY",68,120,W),("LOVE",190,205,W),("ME?",190,395,Y)],'Romans 8:38-39')
go('nx_phonebed2_9.jpg',O+'too-tired-to-pray-thumbnail.jpg',900,250,-10,[("TOO TIRED",112,190,W),("TO PRAY?",124,330,Y)],'Romans 8:26',1.55)
a=Image.new('RGB',(1280,360));a.paste(Image.open(O+'feel-unloved-thumbnail.jpg').resize((640,360)),(0,0));a.paste(Image.open(O+'too-tired-to-pray-thumbnail.jpg').resize((640,360)),(640,0));a.save(S+'th.png')
