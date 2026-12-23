import sys
from PIL import Image,ImageDraw,ImageFont
def make(frame,out,lines,verse,yellow_idx,shift=0.15):
    W,H=1280,720
    im=Image.open(frame).convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x0=min(max(0,(im.width-W)//2),im.width-W);im=im.crop((x0,(im.height-H)//2,x0+W,(im.height-H)//2+H))
    # shift picture right so the subject sits right of the panel
    sh=int(W*shift);base=Image.new('RGB',(W,H));base.paste(im.crop((0,0,W-sh,H)),(sh,0));im=base
    g=Image.new('L',(W,1))
    for x in range(W): g.putpixel((x,0),255 if x<380 else max(0,int(255*(1-(x-380)/260))))
    g=g.resize((W,H));im=Image.composite(Image.new('RGB',(W,H)),im,g)
    d=ImageDraw.Draw(im);F='/tmp/d/fonts/'
    y=130
    for i,t in enumerate(lines):
        size=112 if len(t)<=10 else (96 if len(t)<=12 else 84)
        f=ImageFont.truetype(F+'Poppins-ExtraBold.ttf',size)
        d.text((50,y),t,font=f,fill=(255,193,40) if i==yellow_idx else (255,255,255),stroke_width=6,stroke_fill=(10,10,10));y+=int(size*1.05)
    d.text((58,618),verse,font=ImageFont.truetype(F+'CormorantGaramond-SemiBoldItalic.ttf',46),fill=(240,225,190))
    im.save(out,quality=92)
if __name__=='__main__': make(sys.argv[1],sys.argv[2],sys.argv[3].split('/'),sys.argv[4],int(sys.argv[5]),float(sys.argv[6]) if len(sys.argv)>6 else 0.15)
