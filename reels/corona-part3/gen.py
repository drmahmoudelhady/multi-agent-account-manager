import json,base64,urllib.request as u,urllib.error,concurrent.futures as cf,uuid
T="""خيّطت فلوسها، جوّه دبدوب بنتها! والدبدوب ده... كان بداية حكاية لقاح كورونا!

كاتالين كاريكو، عالِمة من المجر. سنة خمسة وتمانين، سابت بلدها، ومعاها تسعمية جنيه إسترليني... متخيّطين جوّه الدبدوب.

في أمريكا، كان عندها فكرة مجنونة: نبعت للجسم رسالة... والجسم يصنع علاجه بنفسه!

بس كانت فيه مشكلة. كل ما الرسالة تدخل... المناعة تهاجمها!

طلبت تمويل؟ اترفض. تاني؟ اترفض! وسنة خمسة وتسعين، الجامعة نزّلت درجتها. بس هي... ماسابتش الفكرة!

وفي يوم، قدّام مكنة تصوير ورق، قابلت دكتور اسمه وايزمان. اتكلموا... وقرروا يشتغلوا سوا.

ولقوا السر! حرف واحد في الرسالة، هو اللي بيصحّي المناعة. غيّروه... والمناعة سكتت!

ده كان سنة ألفين وخمسة. قبل كورونا، بخمستاشر سنة!

ولما الفيروس ظهر، شفرته اتنشرت. وبعدها بيومين بس... تصميم اللقاح كان جاهز!

يومين! طب ليه العالم استنى حوالي سنة... والناس بتموت؟"""
S="""خَيَّطِت فِلوسها، جُوّه دَبدوب بِنتَها! والدَّبدوب دَه... كان بِدايِة حِكايِة لُقاح كورونا!

كاتالين كاريكو، عالِمة من المَجَر. سَنَة خَمسة وتَمانين، سابِت بَلَدها، ومَعاها تُسعُمِيت جِنيه إستِرليني... مِتخَيَّطين جُوّه الدَّبدوب.

في أَمريكا، كان عَندَها فِكرة مَجنونة: نِبعَت للجِسم رِسالة... والجِسم يِصنَع عِلاجُه بنَفسُه!

بَسّ كانِت فيه مُشكِلة. كُلّ ما الرِّسالة تُدخُل... المَناعة تِهاجِمها!

طَلَبِت تَمويل؟ اترَفَض. تاني؟ اترَفَض! وسَنَة خَمسة وتِسعين، الجامعة نَزِّلِت دَرَجِتها. بَسّ هِيَّ... ماسابِتش الفِكرة!

وفي يوم، أُدّام مَكَنِة تَصوير وَرَأ، آبلِت دُكتور اسمُه وايزمان. اتكَلِّموا... وأَرَّروا يِشتَغَلوا سَوا.

ولَأوا السِّرّ! حَرف واحد في الرِّسالة، هُوَّ اللي بيصَحّي المَناعة. غَيَّروه... والمَناعة سِكتِت!

دَه كان سَنَة أَلفين وخَمسة. أَبل كورونا، بخَمَستاشَر سَنَة!

ولَمّا الفَيْروس ظَهَر، شَفرِتُه اتنَشَرِت. وبَعدَها بيومين بَسّ... تَصميم اللُّقاح كان جاهِز!

يومين! طَب ليه العالَم استَنّى حَوالي سَنَة... والنّاس بِتموت؟"""
if __name__=='__main__':
    a=[len(p.split()) for p in T.split('\n\n')];assert a==[len(p.split()) for p in S.split('\n\n')],a;print(a,sum(a))
    def post(p,d):return u.urlopen(u.Request('https://api.elevenlabs.io/v1/'+p,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=280).read()
    def vo(seed):
        d=json.loads(post('text-to-speech/wxweiHvoC2r2jFM7mS8b/with-timestamps?output_format=mp3_44100_128',{'text':S,'model_id':'eleven_v4','language_code':'ar','seed':seed}))
        f=f'au/vo{seed}';mp=base64.b64decode(d['audio_base64']);open(f+'.mp3','wb').write(mp);json.dump(d['alignment'],open(f+'.json','w'))
        b=uuid.uuid4().hex
        body=(f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v2\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\nar\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n').encode()+mp+f'\r\n--{b}--\r\n'.encode()
        return f,d['alignment']['character_end_times_seconds'][-1],json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))['text']
    def mus():
        open('au/music.mp3','wb').write(post('music',{'prompt':'Cinematic emotional underscore, instrumental, 90 bpm, same family as a dark medical detective story. Starts immediately with a tense intimate pulse, plucked oud and low strings with a delicate music box motif, lonely and determined; around 20 seconds heavier and colder with low drums; around 30 seconds a hopeful build begins; around 38 seconds a bright wondrous strings swell of discovery; then from 47 seconds urgent ticking clock and racing low strings, ending on unresolved tension. No vocals. Leaves room for narration.','music_length_ms':66000}));return 'music'
    X={'sew':('Needle and thread pulling through thick fabric, close up sewing, zip of thread',2),'plane':('Vintage airplane passing overhead, distant',3.5),'zap':('Electric zap and sizzling attack, small creature swarm',1.8),'stamp':('Heavy rubber stamp slammed on paper on wooden desk, twice, one second apart',2),'copier':('Old 1990s photocopier machine scanning light pass and paper feeding out',4),'snap':('Small puzzle piece clicks into place with bright magical chime',1.5),'calm':('Alarm siren winding down and powering off into calm silence',2),'type':('Fast computer data typing and digital printout stream',3),'clock':('Large clock ticking fast, tense, close',4),'pages':('Calendar pages flipping very fast',2.2)}
    def sfx(k):open(f'au/{k}.mp3','wb').write(post('sound-generation',{'text':X[k][0],'duration_seconds':X[k][1],'prompt_influence':.5}));return k
    with cf.ThreadPoolExecutor(4) as p:
        for f in cf.as_completed([p.submit(vo,s) for s in(1,2,3)]+[p.submit(mus)]+[p.submit(sfx,k) for k in X]):
            try:print(f.result())
            except urllib.error.HTTPError as e:print('ERR',e.url,e.code,e.read()[:300])
            except Exception as e:print('ERR',repr(e))
