import json,os
exec(open('/home/claude/mwv/tools/daily-verse/batch.py').read().split('MORNING = [')[0])
exec(open('week_dec21.py').read())
S={'m-2026-12-21':["prayer for the week ahead","prayer for hard times"],'m-2026-12-22':["prayer for christmas stress","christmas prayer for peace","unto us a child is born"],'m-2026-12-23':["christmas prayer for family","prayer for joy","good tidings of great joy"],'m-2026-12-24':["christmas eve prayer","christmas eve morning prayer"],'m-2026-12-25':["christmas morning prayer","christmas day prayer"],'m-2026-12-26':["day after christmas prayer","prayer for peace"],'m-2026-12-27':["prayer for fear and anxiety","prayer for courage"],'m-2026-12-28':["prayer for financial help","prayer for provision"],'m-2026-12-29':["prayer for strength","prayer when you want to give up"],'m-2026-12-30':["prayer for mercy and forgiveness","end of year prayer"],'m-2026-12-31':["new years eve prayer","end of year prayer of thanksgiving"],'m-2027-01-01':["new year morning prayer","new year prayer 2027"],'m-2027-01-02':["prayer for wisdom","new year prayer"],'m-2027-01-03':["sunday morning prayer","prayer before church"],
'n-2026-12-21':["night prayer for family protection","prayer for my family"],'n-2026-12-22':["prayer to calm the mind","prayer for overthinking at night"],'n-2026-12-23':["prayer for joy","christmas night prayer"],'n-2026-12-24':["christmas eve night prayer","christmas eve prayer"],'n-2026-12-25':["christmas night prayer","christmas prayer"],'n-2026-12-26':["prayer for a broken heart","prayer for healing"],'n-2026-12-27':["prayer for peaceful sleep","prayer when you can't sleep"],'n-2026-12-28':["prayer for rest","prayer when you are tired"],'n-2026-12-29':["night prayer for anxiety","prayer for worry"],'n-2026-12-30':["prayer for forgiveness","create in me a clean heart"],'n-2026-12-31':["new years eve prayer","prayer for the new year"],'n-2027-01-01':["new year night prayer","prayer for protection at night"],'n-2027-01-02':["prayer against bad dreams","prayer for protection at night"],'n-2027-01-03':["sunday night prayer","prayer for peace of mind"]}
Z='​'; Q='/home/claude/mwv/queue/ready/'; AI="Narration: AI-generated voice. The Word is real."
for k,L in (('m',M),('n',N)):
    for d,ref,hook,line,prayer,title in L:
        e=json.load(open(f'/home/claude/mwv/tools/daily-verse/eps/{k}-{d}.json')); r=ref.replace('Psalms ','Psalm '); v=verse(ref).replace('’',"'")
        e['title']=title; json.dump(e,open(f'/home/claude/mwv/tools/daily-verse/eps/{k}-{d}.json','w'),indent=1,ensure_ascii=False)
        assert len(title)<=100
        yr='2026-12-24' <= d <= '2026-12-25'; q=f'"{v}" {r} (KJV)'; xt='#ChristmasPrayer ' if '2026-12-22'<=d<='2026-12-25' else '#NewYearPrayer ' if '2026-12-31'<=d<='2027-01-02' else ''
        if k=='m':
            f=f'Blessed-Morning-{d}'; at='05:00:00'; cta='Have a blessed day. Type amen, and send this to somebody starting their day.'
            yt=f"{hook}\n\n{q}\n\n{line}\n\nPray this with me: {prayer}\n\n{cta}\n\n{AI}\n\n#MorningPrayer #BibleVerse #KJV #BlessedPrayers {xt}#shorts"
            head=f"Morning prayer for today | {r} KJV\n\n{hook}\n\n{q}\n\n{line}\n\nPray this with me: {prayer}\n\n{cta}\n\n"; tg='#morningprayer #bibleverse #christian%s #prayer #kjv'
        else:
            f=f'Rest-In-The-Word-{d}'; at='19:30:00'; cta="Type amen, and send this to someone who can't sleep."
            yt=f"{hook}\n\n{q}\n\nPray this with me: {prayer}\n\nFall asleep to the Word: Psalms {e['audio_range']}, KJV, read slowly: {e['audio_bible']}\n\n{cta}\n\n{AI}\n\n#NightPrayer #BibleVersesForSleep #KJV #BlessedPrayers {xt}#shorts"
            head=f"Night prayer before sleep | {r} KJV\n\n{hook}\n\n{q}\n\nPray this with me: {prayer}\n\nFull sleep readings: Blessed Prayers on YouTube.\n\n{cta}\n\n"; tg='#nightprayer #bibleversesforsleep #christian%s #prayer #kjv'
        c={'kind':'short','due':f'{d}T{at}-05:00','video':f'https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./main/shorts/daily-verse/{f}.mp4?v=4','src':'tools/daily-verse/build2.py (winning styles, Dec 16 2026)',
         'channels':{'youtube':{'title':title,'text':yt,'tags':[],'seeds':S[f'{k}-{d}']},'tiktok':{'text':head+f"Follow for a verse and a prayer every morning and every night.\n\n{AI}\n\n{tg%'tiktok'}{Z}"},
         'instagram':{'text':head+f"Save this for later, and follow for a prayer every morning and night.\n\n{AI}\n\n{tg%'reels'}{Z}"}},'posted':{}}
        assert len(c['channels']['tiktok']['text'])<2200 and len(c['channels']['instagram']['text'])<2200
        json.dump(c,open(Q+f+'.json','w'),indent=1,ensure_ascii=False)
