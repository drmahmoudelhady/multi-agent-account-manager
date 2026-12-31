import json,base64,uuid,urllib.request as u,concurrent.futures as cf
S="""الرِّسالة دي حَذَّرِت من كورونا... أَبْل ما العالَم يِسمَع عَنها!

واللي بَعَتها؟ البوليس استَدعاه!

تَلاتين ديسَمبِر، أَلفين وتِسَعتاشَر. مَدينِة ووهان، في الصّين.

دُكتور عِيون، اسمُه لي وينليانج، وِصِلُه تَأرير مَريض... وفيه كِلمة واحدة مُرعِبة: سارس!

كَتَب لزَمايلُه على طول: سَبَع حالات، في المُستَشفى عَندِنا. خَلّوا بالكُم، وحَذَّروا أَهاليكُم!

الرِّسالة اتسَرَّبِت. وبَعد أَربَع تِيّام، كان آعِد في الأِسم، بيِمضي على وَرَأة بِتأول: كَلامَك مِش صَحيح!

وهُوَّ فِعلًا كان غَلطان... في حاجة واحدة بَسّ. دَه ماكانش سارس. دَه كان فَيْروس جِديد، مَحَدِّش يِعرَفُه!

رِجِع شُغلُه. وبَعد كام يوم، كَشَف على مَريضة عِنيها بتِوجَعها. ماكانش بايِن عَليها أَيّ حاجة تخَوِّف.

بَعدَها بيومين... كَحّ أَوِّل كَحّة.

طَب لَو اللي أُدّامَك شَكلُه سَليم... تِعرَف مِنين إِنُّه بيِعدي؟

الإِجابة كانِت على سَفينة، عَليها تَلات تَلاف وسُبعُمِيت واحد... والفَيْروس راكِب مَعاهُم!"""
W=[len(p) for p in json.load(open('words.json'))];assert W==[len(p.split()) for p in S.split('\n\n')],(W,[len(p.split()) for p in S.split('\n\n')])
def stt(mp):
    b=uuid.uuid4().hex
    body=(f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v2\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\nar\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n').encode()+mp+f'\r\n--{b}--\r\n'.encode()
    return json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))['text']
def go(a):
    n,t,s=a;d=json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/text-to-speech/wxweiHvoC2r2jFM7mS8b/with-timestamps?output_format=mp3_44100_128',json.dumps({'text':t,'model_id':'eleven_v4','language_code':'ar','seed':s}).encode(),{'Content-Type':'application/json'}),timeout=280))
    mp=base64.b64decode(d['audio_base64']);open(f'au/{n}.mp3','wb').write(mp);json.dump(d['alignment'],open(f'au/{n}.json','w'));return n,d['alignment']['character_end_times_seconds'][-1],stt(mp)
B=S.replace('أَبْل ما','قَبْل ما').replace('آعِد في الأِسم','قاعِد في القِسم').replace('وَرَأة بِتأول','وَرَقة بِتقول').replace('تَأرير','تَقرير')
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as p:
        for r in p.map(go,[('eg1',S,1),('eg2',S,2),('eq1',B,1),('eq2',B,2)]):print(*r,'\n')
