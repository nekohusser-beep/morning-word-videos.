import os,asyncio
from PIL import Image
from playwright.sync_api import sync_playwright
OUT='/home/claude/morning-word-videos./reports/sleep-shift/2026-12-15/pins'; os.makedirs(OUT,exist_ok=True)
im=Image.open('/home/claude/morning-word-videos./tools/ki-promo/products/4590830521.jpg').convert('RGB')
im.crop((88,309,738,1190)).save('./cover.png')        # author name left out (Dec 4 rule)
G='#E2B457'; C='#F6EBD3'; K='#12100E'
CSS='''@font-face{font-family:CG;src:url(fonts/CormorantGaramond-var.ttf);font-weight:300 700}
@font-face{font-family:CG;font-style:italic;src:url(fonts/CormorantGaramond-Italic-var.ttf);font-weight:300 700}
@font-face{font-family:AN;src:url(fonts/ArchivoNarrow-var.ttf);font-weight:400 700}
*{margin:0;box-sizing:border-box}body{width:1000px;height:1500px;position:relative;overflow:hidden;font-family:CG}
svg.a{position:absolute;inset:0;width:1000px;height:1500px}
*{font-variant-numeric:lining-nums}.top{position:absolute;left:70px;right:70px;top:72px}h1{font-weight:700;letter-spacing:-.012em;line-height:.96;text-wrap:balance}
p{margin-top:24px;font-weight:600;line-height:1.16;text-wrap:pretty}
.f{position:absolute;left:70px;right:70px;bottom:62px;font:600 27px/1.35 AN}
.cov{position:absolute;right:70px;bottom:62px;width:212px;box-shadow:0 16px 40px #0009}
.t{font:700 32px/1.25 AN;display:block}'''
def page(bg,fg,art,h,hs,htop,p,ptop,ps,foot,cover=False,pw=860,ac=G,dy=None):
    c='<img class="cov" src="cover.png">' if cover else ''
    return f'''<meta charset=utf8><style>{CSS}body{{background:{bg};color:{fg}}}i.g{{color:{ac}}}</style><svg class=a viewBox="0 0 1000 1500">{art if dy is None else f'<g transform="{dy}">{art}</g>'}</svg>
<div class=top><h1 style="font-size:{min(hs,118)}px">{h}</h1><p style="font-size:{ps}px;max-width:{pw}px;{'position:absolute;top:'+str(ptop-72)+'px;margin:0' if ptop>1000 else ''}">{p}</p></div><div class=f style="right:{330 if cover else 70}px">{foot}</div>{c}'''
DF='<span class=t>The Debt You’re Still Collecting</span>Christian book for grown children. PDF, instant download.<br>Kingdom Impact Shop on Etsy'
def glow(x,y,r,o=.55,c='#D99A3C'): return f'<defs><radialGradient id=g><stop offset=0 stop-color="{c}" stop-opacity="{o}"/><stop offset=1 stop-color="{c}" stop-opacity=0 /></radialGradient></defs><circle cx={x} cy={y} r={r} fill="url(#g)"/>'
def pot(x,y,w,h,c): return f'<rect x={x} y={y} width={w} height={h} rx=16 fill="{c}"/><rect x={x-34} y={y+20} width={w+68} height=18 rx=9 fill="{c}"/><rect x={x-8} y={y-10} width={w+16} height=16 rx=8 fill="#EFD9A8"/>'
def chair(x,y,s,c): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><rect x=0 y=0 width=14 height=330 /><rect x=136 y=0 width=14 height=330 /><rect x=0 y=10 width=150 height=20 /><rect x=0 y=56 width=150 height=14 /><rect x=0 y=98 width=150 height=14 /><rect x=-8 y=180 width=166 height=22 /></g>'
P={}
# 1 Christmas table
P['D1-christmas-table']=page('#1A1210',C,glow(500,900,560)+''.join(chair(x,730,1,'#5B3B24') for x in (95,425))+chair(745,730,1,G)+'<rect x=40 y=960 width=920 height=26 fill="#8A5A33"/><rect x=110 y=986 width=22 height=190 fill="#6B4527"/><rect x=868 y=986 width=22 height=190 fill="#6B4527"/><g fill="#F6EBD3"><ellipse cx=170 cy=955 rx=62 ry=10 /><ellipse cx=500 cy=955 rx=62 ry=10 /><ellipse cx=820 cy=955 rx=62 ry=10 /></g><rect x=325 y=890 width=14 height=66 fill="#F6EBD3"/><path d="M332 858q16 20 0 34q-16-14 0-34" fill="#FFCF6B"/><rect x=655 y=890 width=14 height=66 fill="#F6EBD3"/><path d="M662 858q16 20 0 34q-16-14 0-34" fill="#FFCF6B"/>',
 'They’ll be at the table this <i class=g>Christmas.</i>',124,84,'You said “I forgive you” years ago. So why does your chest get tight when the car pulls in?',478,50,DF,True,dy='translate(40 30) scale(.92)')
# 2 the bill
P['D2-name-in-your-head']=page('#E9DDC4','#1C1713','<g transform="rotate(-4 500 830)"><path d="M250 560H750V1120l-42-26-42 26-42-26-42 26-42-26-42 26-42-26-42 26-42-26-42 26-42-26-38 26Z" fill="#FFFDF6" filter="drop-shadow(0 14px 22px #0004)"/><g font-family="AN" fill="#1C1713"><text x=300 y=640 font-size=44 font-weight=700>STILL OWED</text><g font-size=34><text x=300 y=730>One apology</text><text x=300 y=790>One childhood</text><text x=300 y=850>One “I was wrong”</text></g><path d="M300 890H700" stroke="#1C1713" stroke-width=3 /><text x=300 y=950 font-size=36 font-weight=700>Years waiting: too many</text></g></g><g transform="rotate(-14 640 1030)"><rect x=440 y=985 width=350 height=86 fill="none" stroke="#A3231B" stroke-width=7 rx=8 /><text x=615 y=1046 text-anchor=middle font-family=AN font-weight=700 font-size=48 fill="#A3231B">CAN’T COLLECT</text></g>',
 'There’s a name in your head right now. Maybe two.',112,80,'The debt is real. The waiting is costing you.',440,48,DF,True)
# 3 bar stool
P['D3-bait-at-the-bar']=page('#0F0D0C',C,'<defs><linearGradient id=l x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#E9B04D" stop-opacity=.62 /><stop offset=1 stop-color="#E9B04D" stop-opacity=.04 /></linearGradient></defs><path d="M470 560H530L800 1200H200Z" fill="url(#l)"/><ellipse cx=500 cy=1200 rx=300 ry=34 fill="#E9B04D" opacity=.2 /><rect x=440 y=530 width=120 height=34 rx=17 fill="#8C5A20"/><g fill="#C98A3A"><rect x=405 y=860 width=190 height=34 rx=17 /><path d="M430 894h20L412 1200h-22ZM550 894h20L610 1200h-22Z"/><rect x=412 y=1060 width=176 height=14 /></g><g><rect x=640 y=1120 width=52 height=80 rx=6 fill="#B8322A"/><rect x=662 y=1076 width=7 height=50 fill="#F6EBD3"/></g>',
 'Marcus was six the first time he was <i class=g>the bait.</i>',118,80,'“This is my boy.” The weekends were a costume.',440,46,DF,True,dy='translate(0 60) scale(.92)')
# 4 bleachers
b=''
for r in range(6):
    y=700+r*88; b+=f'<rect x={60+r*0} y={y} width=880 height=20 fill="#6C8B86"/><rect x=60 y={y+20} width=880 height=10 fill="#35504C"/>'
b+='<g fill="#35504C">'+''.join(f'<rect x={x} y=700 width=12 height=520 />' for x in (60,350,640,928))+'</g>'
P['D4-empty-bleachers']=page('#122724','#F3F0E2',glow(300,1010,230,.7,'#F2C568')+b+'<g fill="#F2C568"><circle cx=300 cy=905 r=34 /><path d="M252 1052q0-104 48-104t48 104Z"/><path d="M262 895q38-46 78 0l26 8-104-2Z" fill="#E9A93A"/></g>',
 'He searched the bleachers every inning.',124,80,'“When my father and my mother forsake me, then the LORD will take me up.”<br>Psalm 27:10',384,46,DF,True,ac='#F2C568',dy='translate(50 130) scale(.9 .85)')
# 5 pots
P['D5-report-card-and-pots']=page('#7A2E1D','#FBEBD0','<g transform="rotate(-7 270 900)"><rect x=110 y=680 width=320 height=420 fill="#FFFBEF"/><g font-family=AN fill="#3A1710"><text x=146 y=750 font-size=38 font-weight=700>Report card</text><g font-size=34><text x=146 y=830>Math</text><text x=146 y=890>Reading</text><text x=146 y=950>Science</text><text x=146 y=1010>History</text></g><g font-size=40 font-weight=700 fill="#A3231B"><text x=350 y=832>A</text><text x=350 y=892>A</text><text x=350 y=952>A</text><text x=350 y=1012>A</text></g></g></g>'+pot(560,960,300,200,'#2B1511')+pot(590,800,240,150,'#3D2019')+pot(620,680,180,110,'#2B1511'),
 'The report card hadn’t done it. The pots had.',120,80,'“That’s good... now go wash those dishes.” If love had to be earned in your house, you are not imagining it.',440,44,DF,True,dy='translate(20 100) scale(.9 .88)')
# 6 door chain
P['D6-forgiving-is-not-access']=page('#14110F',C,'<defs><linearGradient id=d x1=0 x2=1><stop offset=0 stop-color="#FFE3A0"/><stop offset=1 stop-color="#D98F2B"/></linearGradient></defs><rect x=300 y=560 width=420 height=660 fill="#2A211A"/><rect x=330 y=590 width=360 height=630 fill="url(#d)"/><path d="M408 590H690V1220H408Z" fill="#4A3526"/><path d="M440 640h218v230H440zM440 920h218v250H440z" fill="none" stroke="#33241A" stroke-width=8 /><circle cx=440 cy=896 r=15 fill="#E2B457"/><g fill="none" stroke="#E9D9B0" stroke-width=9><ellipse cx=352 cy=786 rx=21 ry=12 /><ellipse cx=384 cy=794 rx=21 ry=12 /><ellipse cx=416 cy=794 rx=21 ry=12 /><ellipse cx=448 cy=786 rx=21 ry=12 /></g><rect x=300 y=764 width=34 height=44 fill="#E9D9B0"/><rect x=466 y=764 width=34 height=44 fill="#E9D9B0"/><path d="M330 1220H408L300 1300H120Z" fill="#FFCF6B" opacity=.22 />',
 'Forgiving them is not giving them <i class=g>access.</i>',126,80,'You can release the debt and still guard the door.',450,48,DF,True,pw=820,dy='translate(-60 110) scale(.92)')
# 7 scale
P['D7-ten-thousand-talents']=page('#26304A','#F4ECD8','<g fill="#E2B457">'+''.join(f'<ellipse cx=290 cy={1200-i*17} rx=170 ry=24 fill="{"#E2B457" if i%2 else "#B98628"}"/>' for i in range(36))+'</g><g>'+''.join(f'<ellipse cx=570 cy={1200-i*12} rx=52 ry=10 fill="{"#D9D5CC" if i%2 else "#9C988E"}"/>' for i in range(2))+'</g><g font-family=AN font-size=34 font-weight=600 fill="#F4ECD8"><text x=500 y=640>Ten thousand talents,</text><text x=500 y=682>forgiven</text><text x=500 y=1080>A hundred pence,</text><text x=500 y=1122>still owed to him</text></g>',
 'Forgiven all of it. Then he grabbed a man by the throat.',108,80,'“Pay me that thou owest.” Matthew 18:28',446,46,DF,True)
KF=lambda t,s:f'<span class=t>{t}</span>{s}<br>Kingdom Impact Shop on Ko-fi'
# K1 seven days
seven=''.join(f'<g transform="translate({90+i*118} {760-abs(3-i)*0})"><rect width=104 height=360 fill="#FFFDF4"/><text x=52 y=74 text-anchor=middle font-family=CG font-weight=700 font-size=64 fill="#1F4B3F">{i+1}</text><g stroke="#BFC9BC" stroke-width=3>'+''.join(f'<path d="M16 {130+k*36}H88"/>' for k in range(6))+'</g></g>' for i in range(7))
P['K1-free-seven-days']=page('#1F4B3F','#F7F1DE',seven,'Seven mornings with God. <i class=g>Free.</i>',132,84,'A King James verse, a short prompt, and room to write. Print it tonight, start tomorrow.',410,50,KF('Free 7-Day Prayer Sampler','Printable PDF. Our holiday gift to you.'),ac='#F0C96A')
# K2 not shipped
P['K2-this-one-isnt-shipped']=page('#A62B22','#FFF4E0','<g transform="rotate(3 500 900)"><rect x=230 y=560 width=540 height=420 fill="#FFFDF4"/><text x=500 y=650 text-anchor=middle font-family=CG font-weight=700 font-size=66 fill="#7A1D16">Morning Word</text><text x=500 y=706 text-anchor=middle font-family=CG font-style=italic font-weight=600 font-size=40 fill="#7A1D16">31 days with God</text><g stroke="#D8C9AE" stroke-width=3><path d="M300 764H700M300 806H700"/></g><path d="M150 830H850V1230H150Z" fill="#F0DDB8"/><path d="M150 830L500 1070 850 830" fill="none" stroke="#C9AC78" stroke-width=5 /><path d="M150 1230L420 1015M850 1230L580 1015" stroke="#C9AC78" stroke-width=5 /><circle cx=500 cy=1070 r=44 fill="#A62B22"/><path d="M500 1044v52M482 1062h36" stroke="#F0DDB8" stroke-width=9 /></g>',
 'Too late to ship it? This one isn’t shipped.',124,80,'Print it, slip it in a card, and put it under the tree.',390,48,KF('Morning Word, 31-day devotional','Instant PDF download. Print at home.'),dy='translate(40 110) scale(.92)')
# K3 few minutes
P['K3-a-few-honest-minutes']=page('#F3D9A4','#33220F','<circle cx=500 cy=1010 r=330 fill="#F0A93C"/><rect x=0 y=1010 width=1000 height=490 fill="#F3D9A4"/><path d="M60 1010H940" stroke="#33220F" stroke-width=10 /><g fill="#FFFBF0"><path d="M380 800H600V940q0 66-66 66H446q-66 0-66-66Z"/><path d="M600 836h30q44 0 44 44t-44 44h-30" fill="none" stroke="#FFFBF0" stroke-width=22 /></g><g fill="none" stroke="#FFFBF0" stroke-width=10 stroke-linecap=round><path d="M440 760q-22-34 0-66t0-64M500 760q-22-34 0-66t0-64M560 760q-22-34 0-66t0-64"/></g>',
 'You don’t need an hour. You need a few honest minutes.',112,80,'“They are new every morning: great is thy faithfulness.”<br>Lamentations 3:23',1090,48,KF('Morning Word, 31-day devotional','Verse, reflection, prayer, room to write back. PDF.'))
# K4 first month
cal=''.join(f'<g transform="translate({104+(i%6)*134} {640+(i//6)*112})"><rect width=118 height=96 fill="{"#E2B457" if i==0 else "#22345E"}"/><text x=59 y=64 text-anchor=middle font-family=CG font-weight=700 font-size=52 fill="{"#14213D" if i==0 else "#DCE3F2"}">{i+1}</text></g>' for i in range(30))
P['K4-give-god-the-first-month']=page('#14213D','#F3EEDD',cal,'Before the gym plan, give God the first month.',122,80,'Thirty days of prayer, one page at a time.',474,48,KF('A 30-Day Prayer Journal','Undated printable PDF. The free 3-Day Starter comes with it.'))
# K5 new believer
P['K5-gift-for-a-new-believer']=page('#D8E3DC','#17332B','<path d="M0 1260Q250 1180 420 1010T560 720Q600 620 540 560" fill="none" stroke="#FFFDF4" stroke-width=120 stroke-linecap=round /><path d="M0 1260Q250 1180 420 1010T560 720Q600 620 540 560" fill="none" stroke="#17332B" stroke-width=4 stroke-dasharray="18 22"/>'+''.join(f'<g><circle cx={x} cy={y} r=36 fill="#17332B"/><text x={x} y={y+14} text-anchor=middle font-family=CG font-weight=700 font-size=44 fill="#F0C96A">{n}</text></g>' for n,(x,y) in enumerate([(70,1236),(210,1180),(330,1096),(430,996),(500,890),(548,780),(574,670)],1)),
 'They just gave their life to Jesus. Now what?',120,80,'Start them with seven days: one verse, one prompt, one page to write to Him.',386,46,KF('Free 7-Day Prayer Sampler','Printable PDF with King James verses'),ac='#1F6B55',dy='translate(0 110) scale(1 .92)')
# K6 shut the door
P['K6-shut-the-door']=page('#2B1D2E','#F4E8DA','<path d="M180 1260H820L1000 1400H0Z" fill="#E9B04D" opacity=.16 /><rect x=320 y=600 width=360 height=660 fill="#4A3350"/><rect x=350 y=630 width=300 height=618 fill="#6A4A70"/><path d="M385 670h230v220H385zM385 940h230v260H385z" fill="none" stroke="#4A3350" stroke-width=8 /><circle cx=620 cy=914 r=14 fill="#E9B04D"/><rect x=350 y=1248 width=300 height=12 fill="#FFD98A"/>',
 'Shut the door. Put the phone face down.',128,80,'“when thou hast shut thy door, pray to thy Father which is in secret.”<br>Matthew 6:6',366,46,KF('Morning Word, 31-day devotional','A verse, a prayer, and a page to answer on. PDF.'),dy='translate(60 120) scale(.88)')
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1500})
    for n,h in P.items():
        open('./pin.html','w').write(h); pg.goto('file://./pin.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(120)
        pg.screenshot(path=f'{OUT}/{n}.jpg',type='jpeg',quality=93)
ims=[Image.open(f'{OUT}/{n}.jpg').resize((400,600)) for n in P]
s=Image.new('RGB',(5*410,3*610),'#888')
for i,x in enumerate(ims): s.paste(x,((i%5)*410,(i//5)*610))
s.save('./sheet.jpg')
