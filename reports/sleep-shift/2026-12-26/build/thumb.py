from PIL import Image,ImageDraw,ImageFont,ImageEnhance
F='/home/claude/morning-word-videos./tools/long-broll/fonts/';O='/home/claude/morning-word-videos./reports/sleep-shift/2026-12-26/'
mf=lambda s:ImageFont.truetype(F+'Montserrat-ExtraBold.ttf',s);C=ImageFont.truetype(F+'CormorantGaramond-SemiBoldItalic.ttf',54)
def go(src,out,shift,lines,verse,br=1.1):
    im=Image.open('/home/claude/ref9/'+src).convert('RGB').resize((1280+abs(shift),int(720*(1280+abs(shift))/1280)))
    im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(1.2);c=Image.new('RGB',(1280,720));c.paste(im,(min(0,shift),0))
    g=Image.new('L',(1280,1));[g.putpixel((x,0),int(255*max(0,min(1,(780-x)/440))*.9)) for x in range(1280)]
    c.paste(Image.new('RGB',(1280,720)),(0,0),g.resize((1280,720)));d=ImageDraw.Draw(c)
    for t,s,y,col in lines:d.text((58,y),t,font=mf(s),fill=col,stroke_width=5,stroke_fill='black')
    d.text((64,620),verse,font=C,fill=(255,235,200),stroke_width=3,stroke_fill='black');c.save(out,quality=92)
Y=(255,190,50);W=(255,255,255)
go('m_anxious_4.png',O+'peace-thumbnail.jpg',-60,[("MIND",150,110,W),("ALREADY",104,270,W),("RACING?",128,385,Y)],'Isaiah 26:3',1.25)
go('s_rough_sea_clouds_10.png',O+'storm-thumbnail.jpg',0,[("STORM",160,120,W),("TONIGHT?",122,300,Y),("Peace, be still.",48,460,W)],'Psalm 107:29',1.05)
a=Image.new('RGB',(1280,360));a.paste(Image.open(O+'peace-thumbnail.jpg').resize((640,360)),(0,0));a.paste(Image.open(O+'storm-thumbnail.jpg').resize((640,360)),(640,0));a.save('th.png')
