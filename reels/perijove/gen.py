import json,urllib.error,concurrent.futures as cf,importlib.util as iu
T="""متحوّر كورونا جديد... نط من سبعة وعشرين، لستة وأربعين في المية من عيّنات العالم! في أربع أسابيع بس! والفيديوهات المرعبة مخبّية عنك نص الحكاية...

اسمه PJ اتنين واحد، والناس بتسمّيه بيريجوف. اتلقط أول مرة في كندا، في مايو ألفين ستة وعشرين.

إزاي عملها في أربع أسابيع؟

الفيروس بيدخل الخلية من مستقبِل اسمه إيس تو. والمتحوّر ده بيلزق فيه أقوى من المتحوّرات اللي كانت منتشرة قبله... يعني بيلاقي باب أسهل!

فبيوصل لناس أكتر. وفي دول في أوروبا وأمريكا، حالات المستشفيات زادت في نفس الوقت.

ونص الحكاية اللي محدش بيقولهولك؟

منظمة الصحة العالمية قيّمت الخطر الإضافي بإنه منخفض. ولحد دلوقتي، مفيش دليل إنه بيعمل مرض أشد.

والتطعيمات لسه بتحمي من المرض الشديد. ده كلام المنظمة، يوم تلاتة وعشرين ديسمبر.

يعني إيه بالنسبالك؟ بينتشر أسرع، بس مفيش دليل إنه أخطر.

اللي محتاج ياخد باله أكتر: كبار السن، وأصحاب الأمراض المزمنة، والمناعة الضعيفة. ولو إنت منهم، الجرعة الجديدة لسه بتفرق!

حكاوي الطب."""
S="""مُتَحَوِّر كورونا جِديد... نَطّ من سَبعة وعِشرين، لِسِتّة وأَربِعين في المِيّة من عَيِّنات العالَم! في أَربَع أَسابيع بَسّ! والفيديوهات المُرعِبة مِخَبِّية عَنَّك نُصّ الحِكاية...

اسمُه PJ اتنين واحد، والنّاس بِتسَمّيه Perijove. اتلَقَط أَوِّل مَرَّة في كَنَدا، في مايو أَلفين سِتّة وعِشرين.

إزّاي عَمَلها في أَربَع أَسابيع؟

الفَيْروس بيُدخُل الخَليّة من مُستَقبِل اسمُه إيس تو. والمُتَحَوِّر دَه بيِلزَأ فيه أَقوى من المُتَحَوِّرات اللي كانِت مُنتَشِرة قَبلُه... يَعني بيلاقي باب أَسهَل!

فبيِوصَل لِناس أَكتَر. وفي دِوَل في أوروبا وأَمريكا، حالات المُستَشفَيات زادِت في نَفس الوَقت.

ونُصّ الحِكاية اللي مَحَدِّش بيقولهولَك؟

مُنَظَّمِة الصِّحّة العالَميّة قَيِّمِت الخَطَر الإضافي بإنُّه مُنخَفِض. ولِحَدّ دِلوَقتي، مَفيش دَليل إنُّه بيِعمِل مَرَض أَشَدّ.

والتَّطعيمات لِسّه بتِحمي من المَرَض الشَّديد. دَه كَلام المُنَظَّمة، يوم تَلاتة وعِشرين ديسَمبِر.

يَعني إيه بالنِّسبالَك؟ بيِنتِشِر أَسرَع، بَسّ مَفيش دَليل إنُّه أَخطَر.

اللي مِحتاج ياخُد بالُه أَكتَر: كُبار السِّنّ، وأَصحاب الأَمراض المُزمِنة، والمَناعة الضَّعيفة. ولَو إنتَ مِنهُم، الجُرعة الجِديدة لِسّه بتِفرِق!

حَكاوي الطِّبّ."""
X={'tick':('Soft clean digital counter ticking up quickly then a gentle confirm tone',2),'latch':('Magnetic lock snapping shut, clean satisfying click',1),'door':('Heavy door unlocking and opening with a warm airy whoosh',2),'meter':('Analog gauge needle sweeping down and settling softly',1.8)}
if __name__=='__main__':
    sp=iu.spec_from_file_location('g4','../cov4/gen.py');g=iu.module_from_spec(sp);sp.loader.exec_module(g)
    a=[len(p.split()) for p in T.split('\n\n')];b=[len(p.split()) for p in S.split('\n\n')];assert a==b,(a,b);print(a,sum(a))
    def mus():open('au/music.mp3','wb').write(g.post('music',{'prompt':'Calm confident explainer underscore, instrumental, 88 bpm, soft oud plucks, warm pads, light pulse. Starts immediately with a curious pulse, subtle tension until 27 seconds, a short pause around 33 seconds, then reassuring warm major harmony with gentle strings, resolves at 66 seconds. No vocals. Leaves room for narration.','music_length_ms':74000}));return 'music'
    def sfx(k):open(f'au/{k}.mp3','wb').write(g.post('sound-generation',{'text':X[k][0],'duration_seconds':X[k][1],'prompt_influence':.5}));return k
    with cf.ThreadPoolExecutor(4) as p:
        for f in cf.as_completed([p.submit(g.vo,s,S) for s in(1,2,3)]):
            try:print(f.result())
            except urllib.error.HTTPError as e:print('ERR',e.code,e.read()[:300])
            except Exception as e:print('ERR',repr(e))
