import json,re,sys,os
exec(open('/home/claude/mwv/tools/daily-verse/batch.py').read().split('MORNING = [')[0])
exec('PSALM_PART' + open('/home/claude/mwv/tools/daily-verse/batch.py').read().split('PSALM_PART', 1)[1].split('def split_verse')[0])
exec(open('week_dec21.py').read())
E='/home/claude/mwv/tools/daily-verse/eps/'
say=lambda t:t.replace('LORD','Lord').replace('JESUS','Jesus').replace('’',"'")
for k,L in (('m',M),('n',N)):
    for d,ref,hook,line,prayer,title in L:
        t=verse(ref)
        l=[{'k':'hook','say':hook,'big':hook},{'k':'verse','say':say(t),'big':t},{'k':'ref','say':spoken(ref)+'.','big':shown(ref).replace(' (KJV)','')}]
        e={'style':'winners','ref':ref,'kjv':t,'title':title,'date':d}
        if k=='m':
            e['brand']='BLESSED MORNING'; l.append({'k':'line','say':line,'big':line}); l.append({'k':'prayer','say':prayer,'big':prayer})
            l.append({'k':'cta','say':'Have a blessed day. Type amen, and send this to somebody starting their day.','big':'Have a blessed day.','small':'Type amen, and send this to somebody starting their day'})
        else:
            m=re.match(r'Psalms (\d+)',ref); ps=int(m.group(1)) if m else 1
            vid,rng=next((v,r) for top,v,r in PSALM_PART if ps<=top)
            e.update(brand='REST IN THE WORD',label=line,speed=0.9,audio_bible='https://www.youtube.com/watch?v='+vid,audio_range=rng)
            l.append({'k':'prayer','say':prayer,'big':prayer})
            l.append({'k':'cta','say':'Rest well tonight. Type amen, and send this to someone who can\'t sleep.','big':'Rest well tonight.','small':"Type amen, and send this to someone who can't sleep"})
        e['lines']=l; json.dump(e,open(f'{E}{k}-{d}.json','w'),indent=1,ensure_ascii=False)
