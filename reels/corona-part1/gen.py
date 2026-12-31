import json,base64,urllib.request,urllib.error,concurrent.futures as cf,uuid
T="""الرسالة دي حَذَّرِت من كورونا... قبل ما العالم يسمع عنها!

واللي بعتها؟ البوليس استدعاه!

تلاتين ديسمبر، ألفين وتسعتاشر. مدينة ووهان، في الصين.

دكتور عيون، اسمه لي وينليانج، وصله تقرير مريض... وفيه كلمة واحدة مرعبة: سارس!

كتب لزمايله على طول: سبع حالات، في المستشفى عندنا. خلّوا بالكم، وحذّروا أهاليكم!

الرسالة اتسرّبت. وبعد أربع أيام، كان قاعد في القسم، بيمضي على ورقة بتقول: كلامك مش صحيح!

وهو فعلًا كان غلطان... في حاجة واحدة بس. ده ماكانش سارس. ده كان فيروس جديد، محدش يعرفه!

رجع شغله. وبعد كام يوم، كشف على مريضة عينيها بتوجعها. ماكانش باين عليها أي حاجة تخوّف.

بعدها بيومين... كَحّ أول كَحّة.

طب لو اللي قدامك شكله سليم... تعرف منين إنه بيعدي؟

الإجابة كانت على سفينة، عليها تلات آلاف وسبعمية واحد... والفيروس راكب معاهم!"""
open('script.txt','w').write(T)
V={'haytham':'IES4nrmZdUBHByLBde0P','drama':'wxweiHvoC2r2jFM7mS8b'}
def post(u,d):
    return urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/'+u,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=280).read()
def vo(n,seed):
    d=json.loads(post(f'text-to-speech/{V[n]}/with-timestamps?output_format=mp3_44100_128',{'text':T,'model_id':'eleven_v4','language_code':'ar','seed':seed}))
    f=f'au/{n}{seed}';mp=base64.b64decode(d['audio_base64']);open(f+'.mp3','wb').write(mp);json.dump(d['alignment'],open(f+'.json','w'))
    b=uuid.uuid4().hex
    body=(f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v2\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\nar\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n').encode()+mp+f'\r\n--{b}--\r\n'.encode()
    r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))
    return f,d['alignment']['character_end_times_seconds'][-1],r['text']
def mus():
    open('au/music.mp3','wb').write(post('music',{'prompt':'Dark cinematic mystery thriller underscore, instrumental, 90 bpm. Opens immediately with a tense low pulse and ticking clock, sparse oud plucks and low strings, slowly building dread, a big drop into sub bass around 24 seconds, then quiet and eerie, then rising tension to an unresolved cliffhanger ending. No vocals. Leaves room for narration.','music_length_ms':58000}));return 'music'
S={'cough':('A man coughs twice, dry cough, close microphone, in a quiet empty hospital corridor',2.5),'ship':('Deep distant cruise ship horn at night over calm sea, ominous',5),'stamp':('Heavy rubber stamp slammed on a paper on a wooden desk, single hit',1),'notif':('Phone vibrates on a wooden table then a single soft message notification',1.5),'pen':('Fountain pen signing a signature on paper, close up',1.8),'braam':('Deep cinematic trailer impact with dark sub bass tail, single hit',3.5),'marker':('Marker pen quickly drawing a circle on paper, close up',1),'room':('Quiet tense interrogation room, buzzing fluorescent lamp swinging, low hum',5),'riser':('Dark tension riser building up and stopping abruptly',2.5),'swarm':('Many phone message notifications overlapping and multiplying quickly',2.5)}
def sfx(k):
    open(f'au/{k}.mp3','wb').write(post('sound-generation',{'text':S[k][0],'duration_seconds':S[k][1],'prompt_influence':.5}));return k
with cf.ThreadPoolExecutor(4) as p:
    fs=[p.submit(vo,n,s) for n in V for s in(1,2)]+[p.submit(mus)]+[p.submit(sfx,k) for k in S]
    for f in cf.as_completed(fs):
        try:print(f.result())
        except urllib.error.HTTPError as e:print('ERR',e.url,e.code,e.read()[:300])
        except Exception as e:print('ERR',repr(e))
