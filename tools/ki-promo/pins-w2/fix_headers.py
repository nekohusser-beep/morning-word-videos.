import sys
from PIL import Image, ImageDraw, ImageFont
PF='/home/claude/fonts/PlayfairDisplay%5Bwght%5D.ttf'
CG='/home/claude/fonts/CormorantGaramond-Italic%5Bwght%5D.ttf'
JOBS={
 'W2-01':(['Start again.','It is only seven days.'],'A free 7-day prayer sampler'),
 'W2-03':(['You only need','seven pages to begin.'],'A free week of guided prayer'),
 'W2-04':(['A morning verse','without a long plan.'],'31 short daily devotionals'),
 'W2-05':(['Giving and debt','on the same pages.'],'A biblical budget planner'),
 'W2-07':(['A gentle rhythm,','not a scoreboard.'],'Monthly spiritual disciplines tracker'),
 'W2-08':(['You approve','every post.'],'AI Marketing Team Playbook'),
 'W2-09':(['Playbook plus','five add-ons.'],'The desk set, including the pre-publish checklist'),
 'W2-13':(['A quiet time','you can finish.'],'Short morning devotional'),
 'W2-14':(['Free printable','pages.'],'A 7-day Christian prayer sampler'),
}
def font(p,size,w):
    f=ImageFont.truetype(p,size)
    try: f.set_variation_by_axes([w])
    except Exception as e: print('var',e)
    return f
for pid,(lines,sub) in JOBS.items():
    im=Image.open(f'{pid}.jpg').convert('RGB')
    band=im.crop((80,372,920,420))
    for y in range(118,372,48):
        im.paste(band,(80,y))
    d=ImageDraw.Draw(im)
    size=80
    hf=font(PF,size,600)
    while max(d.textlength(l,font=hf) for l in lines)>800:
        size-=2; hf=font(PF,size,600)
    top=130
    for i,l in enumerate(lines):
        d.text((500,top+i*int(size*1.1)),l,font=hf,fill=(243,236,222),anchor='mt')
    asc,desc=hf.getmetrics()
    last_bottom=top+(len(lines)-1)*int(size*1.1)+asc+desc
    sf=font(CG,30,500)
    d.text((500,last_bottom+10),sub,font=sf,fill=(176,164,134),anchor='mt')
    print(pid,size,last_bottom+10+40)
    im.save(f'{pid}.jpg',quality=92)
