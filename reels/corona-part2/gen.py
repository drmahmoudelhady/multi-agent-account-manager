import json,base64,urllib.request,urllib.error,concurrent.futures as cf,uuid
T="""ماحدّش ينزل! تلات آلاف وسبعمية واحد، محبوسين في سفينة... والفيروس محبوس معاهم!

السفينة طلعت من اليابان، يوم عشرين يناير، ألفين وعشرين. رحلة سياحية، عادية جدًا.

بعد خمس أيام، راكب نزل في هونج كونج. كان تعبان.

حلّل... وطلع عنده كورونا! بس السفينة كانت كمّلت رحلتها.

تلاتة فبراير، السفينة رجعت اليابان. ولقت قرار مستنّيها: حجر صحي!

الركاب اتقفل عليهم في أوضهم. بس الطاقم؟ كان لازم يكمّل شغل!

والعدّاد بيجري: مية أربعة وسبعين مصاب... وبعدها، سبعمية واتناشر!

بس الصدمة ماكانتش في العدد. نُصّهم تقريبًا، وقت التحليل... ماكانش عندهم أي أعراض!

يعني الفيروس كان ماشي وسط الناس... ومحدش حاسس.

وفي نفس الأيام دي، الدكتور لي، اللي حذّر من الأول... مات بالفيروس.

العالم كله بقى محتاج حل. ومفتاح الحل كان عند عالِمة... جامعتها نزّلت درجتها، بسبب نفس الفكرة!"""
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
    open('au/music.mp3','wb').write(post('music',{'prompt':'Dark cinematic mystery thriller underscore, instrumental, 90 bpm, same family as a tense medical detective story. Starts immediately with an urgent low pulse and ticking clock, ominous low brass swells like a ship at sea, sparse oud plucks and low strings, building dread and accelerating ticking around 28 seconds, then around 42 seconds everything falls away to a single sad solo cello, then a glimmer of hope with rising unresolved tension at the end. No vocals. Leaves room for narration.','music_length_ms':64000}));return 'music'
S={'door':('Heavy metal ship door slams shut and locks, big reverberation',2),'doors':('Several cabin doors slamming shut one after another down a long corridor',2.5),'party':('Cheerful cruise ship party crowd, distant laughter and clinking glasses, sea breeze',4),'counter':('Fast mechanical counter ticking up rapidly and stopping with a clunk',2.5),'scan':('Medical scanner sweep, soft electronic hum rising',2),'tape':('Loud warning alarm buzzer, one short blast, harbor',1.2),'candle':('Soft blow, candle flame extinguished, then deep silence',1.5),'city':('Busy city street crossing, footsteps and crowd murmur',4),'shimmer':('Warm magical shimmer, gentle glowing discovery',3),'drop':('Low heavy falling whoosh ending in a dull thud',1.5)}
def sfx(k):
    open(f'au/{k}.mp3','wb').write(post('sound-generation',{'text':S[k][0],'duration_seconds':S[k][1],'prompt_influence':.5}));return k
with cf.ThreadPoolExecutor(4) as p:
    fs=[p.submit(vo,n,s) for n in ('drama',) for s in(1,2,3)]+[p.submit(mus)]+[p.submit(sfx,k) for k in S]
    for f in cf.as_completed(fs):
        try:print(f.result())
        except urllib.error.HTTPError as e:print('ERR',e.url,e.code,e.read()[:300])
        except Exception as e:print('ERR',repr(e))
