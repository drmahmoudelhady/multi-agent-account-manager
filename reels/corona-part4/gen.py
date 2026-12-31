import json,base64,urllib.request as u,urllib.error,concurrent.futures as cf,uuid
T="""واحد وعشرين ألف واحد، اتحقنوا ميّه وملح... وهمّا مستنيين لقاح كورونا!

ليه؟ عشان التصميم كان جاهز في يومين. بس محدش كان يعرف... هو آمن؟ وبيشتغل؟

فبدأ السباق! في العادة، كل مرحلة تستنى اللي قبلها. المرة دي... المراحل دخلت في بعض، والمصانع اشتغلت قبل النتيجة!

تلاتة وأربعين ألف متطوّع. نُصّهم خد اللقاح، ونُصّهم خد ميّه وملح. ومحدش عارف مين خد إيه... ولا حتى الدكاترة!

وبعدين... فتحوا الظرف! اللي خدوا الميّه؟ مية اتنين وستين إصابة. واللي خدوا اللقاح؟ تمانية بس!

تمانية ديسمبر، ألفين وعشرين. ست عندها تسعين سنة، مدّت دراعها... وخدت أول جرعة بعد التجارب!

وفي سنة واحدة، اللقاحات أنقذت حوالي أربعتاشر مليون إنسان!

والعالِمة اللي جامعتها نزّلت درجتها؟ تليفونها رن قبل الفجر... افتكرته مقلب!

كانت جايزة نوبل!

بس وسط السباق ده كله... الفيروس كان بيعمل حاجة مرعبة: بيغيّر شكله!"""
S="""واحد وعِشرين أَلف واحد، اتحَقَنوا مَيَّه ومَلح... وهُمّا مِستَنيّين لُقاح كورونا!

ليه؟ عَشان التَّصميم كان جاهِز في يومين. بَسّ مَحَدِّش كان يِعرَف... هُوَّ آمِن؟ وبيِشتَغَل؟

فبَدَأ السِّباق! في العادة، كُلّ مَرحَلة تِستَنّى اللي قَبلَها. المَرَّة دي... المَراحِل دَخَلِت في بَعض، والمَصانِع اشتَغَلِت قَبل النَّتيجة!

تَلاتة وأَربِعين أَلف مُتَطَوِّع. نُصُّهُم خَد اللُّقاح، ونُصُّهُم خَد مَيَّه ومَلح. ومَحَدِّش عارِف مين خَد إيه... ولا حَتّى الدَّكاترة!

وبَعدين... فَتَحوا الظَّرف! اللي خَدوا المَيَّه؟ مِيّة اتنين وسِتّين إِصابة. واللي خَدوا اللُّقاح؟ تَمانية بَسّ!

تَمانية ديسَمبِر، أَلفين وعِشرين. سِتّ عَندَها تِسعين سَنَة، مَدِّت دِراعها... وخَدِت أَوِّل جُرعة بَعد التَّجارِب!

وفي سَنَة واحدة، اللُّقاحات أَنقَذِت حَوالي أَربَعتاشَر مِليون إِنسان!

والعالِمة اللي جامعِتها نَزِّلِت دَرَجِتها؟ تِليفونها رَنّ قَبل الفَجر... افتَكَرِتُه مَقلَب!

كانِت جايزِة نوبِل!

بَسّ وِسط السِّباق دَه كُلُّه... الفَيْروس كان بيِعمِل حاجة مُرعِبة: بيغَيَّر شَكلُه!"""
def post(p,d):return u.urlopen(u.Request('https://api.elevenlabs.io/v1/'+p,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=280).read()
def vo(seed,s=S):
    d=json.loads(post('text-to-speech/wxweiHvoC2r2jFM7mS8b/with-timestamps?output_format=mp3_44100_128',{'text':s,'model_id':'eleven_v4','language_code':'ar','seed':seed}))
    f=f'au/vo{seed}';mp=base64.b64decode(d['audio_base64']);open(f+'.mp3','wb').write(mp);json.dump(d['alignment'],open(f+'.json','w'))
    b=uuid.uuid4().hex
    body=(f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v2\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\nar\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n').encode()+mp+f'\r\n--{b}--\r\n'.encode()
    return f,d['alignment']['character_end_times_seconds'][-1],json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))['text']
def mus():open('au/music.mp3','wb').write(post('music',{'prompt':'Cinematic racing underscore, instrumental, 100 bpm, same family as a medical detective story with plucked oud and low strings. Starts immediately tense with ticking clock and pulse, from 12 seconds driving race percussion, around 28 seconds suspense almost silent then a big hopeful release at 32 seconds, warm triumphant strings around 42 seconds, a glorious swell at 54 seconds, then falls to a quiet thoughtful question with a lone oud. No vocals. Leaves room for narration.','music_length_ms':72000}));return 'music'
X={'syringe':('Medical glass syringe tapped twice with fingernail and a small squirt',1.8),'race':('Starting pistol shot then running footsteps on track',2.5),'factory':('Factory conveyor belt with glass vials clinking quickly',3),'crowd':('Large indoor crowd murmuring quietly, waiting',4),'envelope':('Paper envelope ripped open slowly, close up, tense',1.8),'pile':('Many small wooden beads pouring into a glass jar',2),'cheer':('Small hospital staff applause and warm cheering',3.5),'lights':('Many light switches turning on one after another with warm electric hum',3),'ring':('Old telephone ringing at night in a quiet bedroom, two rings',3),'glory':('Triumphant orchestral sparkle hit with bright bells, award moment',3)}
def sfx(k):open(f'au/{k}.mp3','wb').write(post('sound-generation',{'text':X[k][0],'duration_seconds':X[k][1],'prompt_influence':.5}));return k
if __name__=='__main__':
    a=[len(p.split()) for p in T.split('\n\n')];b=[len(p.split()) for p in S.split('\n\n')];assert a==b,(a,b);print(a,sum(a))
    with cf.ThreadPoolExecutor(4) as p:
        for f in cf.as_completed([p.submit(vo,s) for s in(1,2,3)]+[p.submit(mus)]+[p.submit(sfx,k) for k in X]):
            try:print(f.result())
            except urllib.error.HTTPError as e:print('ERR',e.url,e.code,e.read()[:300])
            except Exception as e:print('ERR',repr(e))
