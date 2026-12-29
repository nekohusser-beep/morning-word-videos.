from PIL import Image,ImageDraw,ImageFont,ImageEnhance
F='/home/claude/morning-word-videos./tools/long-broll/fonts/'
mf=lambda s:ImageFont.truetype(F+'Montserrat-ExtraBold.ttf',s); cf=lambda s:ImageFont.truetype(F+'CormorantGaramond-SemiBoldItalic.ttf',s)
def go(src,out,lines,verse,side='left',br=1.1,shift=0):
    im=Image.open('frames/'+src).convert('RGB').resize((1280,720),Image.LANCZOS)
    im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(1.2)
    if shift: c=Image.new('RGB',(1280,720)); c.paste(im,(shift,0)); im=c
    g=Image.new('L',(1280,1))
    for x in range(1280):
        xx=x if side=='left' else 1279-x
        g.putpixel((x,0),int(255*max(0,min(1,(760-xx)/420))*.9))
    im.paste(Image.new('RGB',(1280,720)),(0,0),g.resize((1280,720)));d=ImageDraw.Draw(im)
    for t,s,y,col in lines:
        f=mf(s);w=d.textlength(t,font=f);x=58 if side=='left' else 1280-58-w
        d.text((x,y),t,font=f,fill=col,stroke_width=5,stroke_fill='black')
    f=cf(56);w=d.textlength(verse,font=f);x=64 if side=='left' else 1280-64-w
    d.text((x,612),verse,font=f,fill=(255,235,200),stroke_width=3,stroke_fill='black');im.save(out,quality=92)
Y=(255,190,50);W=(255,255,255);O='/home/claude/morning-word-videos./reports/sleep-shift/2026-12-22/'
go('pot1_22.jpg',O+'not-done-with-you-thumbnail.jpg',[("GOD IS",96,120,W),("NOT DONE",132,225,Y),("WITH YOU",104,370,W)],'Philippians 1:6',side='left',shift=180)
go('bedm4_22.jpg',O+'afraid-tonight-thumbnail.jpg',[("AFRAID",150,150,W),("TONIGHT?",132,315,Y)],'Psalm 4:8',side='right',br=1.05,shift=-170)
a=Image.new('RGB',(1280,360));a.paste(Image.open(O+'not-done-with-you-thumbnail.jpg').resize((640,360)),(0,0));a.paste(Image.open(O+'afraid-tonight-thumbnail.jpg').resize((640,360)),(640,0));a.save('/tmp/claude-0/th.png')
