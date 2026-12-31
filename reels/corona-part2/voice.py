import json,base64,urllib.request as u,urllib.error,concurrent.futures as cf,uuid
# written the way Cairo speech sounds: hamza for qaf, tashkeel where the vowel is ambiguous
T="""مَحَدِّش يِنزِل! تَلَات تَلَاف وسُبعُمِيت واحد، مَحبوسين في سِفينة... والفَيْروس مَحبوس مَعاهُم!

السِّفينة طِلعِت من اليابان، يوم عِشرين يَنايِر، أَلفين وعِشرين. رِحلة سِياحِيّة، عادِيّة جِدًّا.

بَعد خَمَس تِيّام، راكِب نِزِل في هونج كونج. كان تَعبان.

حَلِّل... وطِلِع عَنده كورونا! بَسّ السِّفينة كانِت كَمِّلِت رِحلِتها.

تَلاتة فِبرايِر، السِّفينة رِجعِت اليابان. ولَأِت أَرار مِستَنّيها: حَجر صِحّي!

الرُّكّاب اتأَفَل عَليهُم في أُوَضهُم. بَسّ الطّاأِم؟ كان لازِم يِكَمِّل شُغل!

والعَدّاد بيِجري: مِيّة أَربَعة وسَبعين مُصاب... وبَعدَها، سُبعُمِيّة واتناشَر!

بَسّ الصَّدمة ماكانِتش في العَدَد. نُصُّهُم تَأريبًا، وَأت التَّحليل... ماكانش عَندُهُم أَيّ أَعراض!

يَعني الفَيْروس كان ماشي وِسط النّاس... ومَحَدِّش حاسِس.

وفي نَفس الأَيّام دي، الدُّكتور لي، اللي حَذَّر من الأَوِّل... مات بالفَيْروس.

العالَم كُلُّه بَأى مِحتاج حَلّ. ومُفتاح الحَلّ كان عَند عالِمة... جامعِتها نَزِّلِت دَرَجِتها، بِسَبَب نَفس الفِكرة!"""
V={'drama':'wxweiHvoC2r2jFM7mS8b','haytham':'IES4nrmZdUBHByLBde0P','adam':'OFHP1Qg30FPoNfkUFFlA'}
def stt(mp):
    b=uuid.uuid4().hex
    body=b''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k,v in(('model_id','scribe_v2'),('language_code','ar')))+f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()+mp+f'\r\n--{b}--\r\n'.encode()
    return json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))['text']
def go(a):
    n,m,sd=a
    try:d=json.load(u.urlopen(u.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[n]}/with-timestamps?output_format=mp3_44100_128',json.dumps({'text':T,'model_id':m,'seed':sd,**({'language_code':'ar'})}).encode(),{'Content-Type':'application/json'}),timeout=280))
    except urllib.error.HTTPError as e:return a,e.code,e.read()[:200]
    f=f'au/eg_{n}_{m[-2:]}_{sd}';mp=base64.b64decode(d['audio_base64']);open(f+'.mp3','wb').write(mp);json.dump(d['alignment'],open(f+'.json','w'));return f,d['alignment']['character_end_times_seconds'][-1],stt(mp)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as p:
        for r in p.map(go,[('drama','eleven_v4',1),('drama','eleven_v3',1),('haytham','eleven_v4',1),('adam','eleven_v4',1)]):print(*r,'\n')
