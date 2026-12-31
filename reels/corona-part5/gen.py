import sys,json,concurrent.futures as cf,urllib.error
T="""التحليل بيدوّر على تلات علامات... وفجأة، علامة منهم اختفت!

نوفمبر، ألفين واحد وعشرين. معمل في جنوب أفريقيا، شاف نتايج غريبة... وقرر يفك شفرة الفيروس!

اللي لقوه كان مرعب: أكتر من تلاتين تغيير... في الشوكة اللي بيدخل بيها جسمنا!

يعني المناعة اللي حافظة شكله... ممكن ماتعرفوش!

عملوا الصح، وبلّغوا العالم فورًا. والعالم رد إزاي؟ قفل في وشهم المطارات!

قالوا: العلم الممتاز يستاهل تصقيف... مش عقاب!

فاكر الدكتور لي؟ حذّر... فالبوليس استدعاه. نفس الغلطة، بعد سنتين!

وفي أقل من شهرين، أوميكرون وصل أكتر من مية وتلاتين دولة!

بس المرة دي... كان عندنا سلاح. اللقاح قلّل الحالات الشديدة والوفاة.

خمسة مايو، ألفين تلاتة وعشرين. حالة الطوارئ انتهت... بس الفيروس لسه عايش بيننا.

دكتور حذّر. عالِمة ماسابتش فكرتها. ومعمل قال الحقيقة. والتحذير الجاي... هنسمعه؟"""
S="""التَّحليل بيدَوَّر على تَلات عَلامات... وفَجأة، عَلامة مِنهُم اختَفِت!

نوفَمبِر، أَلفين واحد وعِشرين. مَعمَل في جَنوب أَفريقيا، شاف نَتايِج غَريبة... وقَرَّر يِفُكّ شَفرِة الفَيْروس!

اللي لَقوه كان مُرعِب: أَكتَر من تَلاتين تَغيير... في الشُّوكة اللي بيُدخُل بيها جِسمِنا!

يَعني المَناعة اللي حافظة شَكلُه... مُمكِن ماتِعرَفوش!

عَمَلوا الصَّحّ، وبَلَّغوا العالَم فَورًا. والعالَم رَدّ إزّاي؟ قَفَل في وِشُّهُم المَطارات!

قالوا: العِلم المُمتاز يِستاهِل تَصقيف... مِش عِقاب!

فاكِر الدُّكتور لي؟ حَذَّر... فالبوليس استَدعاه. نَفس الغَلطة، بَعد سَنَتين!

وفي أَقَلّ من شَهرين، أوميكرون وِصِل أَكتَر من مِيّة وتَلاتين دَولة!

بَسّ المَرَّة دي... كان عَندِنا سِلاح. اللُّقاح قَلِّل الحالات الشَّديدة والوَفاة.

خَمسة مايو، أَلفين تَلاتة وعِشرين. حالِة الطَّوارِئ انتَهِت... بَسّ الفَيْروس لِسّه عايِش بينّا.

دُكتور حَذَّر. عالِمة ماسابِتش فِكرِتها. ومَعمَل قال الحَقيقة. والتَّحذير الجاي... هَنِسمَعُه؟"""
X={'beep':('Laboratory machine three soft beeps, the third one fails with a low error tone',2),'lab':('Quiet laboratory ambience, machine hum and pipette clicks',4),'morph':('Organic creature morphing and sprouting spikes, wet stretchy horror texture',2.5),'gates':('Heavy metal airport gates slamming shut one after another',2.5),'board':('Airport departure split-flap board flipping quickly',2.5),'spread':('Fast swarm spreading whoosh, rising tension',3),'shield':('Bright energy shield activating, protective hum',2),'calm':('Soft wind at dawn with a few distant birds, relief',4)}
if __name__=='__main__':
    sys.path.insert(0,'../cov4');import importlib.util as iu;sp=iu.spec_from_file_location('g4','../cov4/gen.py');g=iu.module_from_spec(sp);sp.loader.exec_module(g)
    a=[len(p.split()) for p in T.split('\n\n')];b=[len(p.split()) for p in S.split('\n\n')];assert a==b,(a,b);print(a,sum(a))
    def mus():open('au/music.mp3','wb').write(g.post('music',{'prompt':'Cinematic mystery thriller underscore, instrumental, 92 bpm, same family as a dark medical detective story with sparse oud plucks and low strings. Starts immediately with an eerie pulse and glitchy lab tension, around 14 seconds a creeping horror build, around 24 seconds an angry dramatic hit, around 36 seconds fast spreading urgency, around 43 seconds strong hopeful strings, then a calm emotional resolution with solo oud ending on one open unresolved note. No vocals. Leaves room for narration.','music_length_ms':68000}));return 'music'
    def sfx(k):open(f'au/{k}.mp3','wb').write(g.post('sound-generation',{'text':X[k][0],'duration_seconds':X[k][1],'prompt_influence':.5}));return k
    with cf.ThreadPoolExecutor(4) as p:
        for f in cf.as_completed([p.submit(g.vo,s,S) for s in(1,2)]+[p.submit(mus)]+[p.submit(sfx,k) for k in X]):
            try:print(f.result())
            except urllib.error.HTTPError as e:print('ERR',e.code,e.read()[:300])
            except Exception as e:print('ERR',repr(e))
