import json,base64,uuid,subprocess,urllib.request as u,concurrent.futures as cf
R=" فِلوسها، جُوّه دَبدوب بِنتَها! والدَّبدوب دَه... كان بِدايِة حِكايِة لُقاح كورونا!\n\nكاتالين كاريكو، عالِمة من المَجَر."
V=[('خَيَّطِت',1),('خَيَّطِت',2),('خَيَّطِتْ',3),('خيّطِت',1),('خيّطت',2),('خَيَّطَت',1)]
def stt(mp):
    b=uuid.uuid4().hex
    body=(f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v2\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\nar\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n').encode()+mp+f'\r\n--{b}--\r\n'.encode()
    return json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/speech-to-text',body,{'Content-Type':'multipart/form-data; boundary='+b}),timeout=200))['text']
def go(a):
    i,(x,s)=a;d=json.load(u.urlopen(u.Request('https://api.elevenlabs.io/v1/text-to-speech/wxweiHvoC2r2jFM7mS8b/with-timestamps?output_format=mp3_44100_128',json.dumps({'text':x+R,'model_id':'eleven_v4','language_code':'ar','seed':s}).encode(),{'Content-Type':'application/json'}),timeout=200))
    f=f'au/hk{i}';mp=base64.b64decode(d['audio_base64']);open(f+'.mp3','wb').write(mp);A=d['alignment'];json.dump(A,open(f+'.json','w'))
    e=A['character_end_times_seconds'][''.join(A['characters']).index('\n')-1]
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.mp3','-t',str(e+.1),f+'_c.mp3'])
    return f,x,s,round(e,2),stt(mp),'|| clip:',stt(open(f+'_c.mp3','rb').read())
print('OLD', [stt(open('a.mp3','rb').read())[:60]])
with cf.ThreadPoolExecutor(4) as p:
    for r in p.map(go,enumerate(V)):print(*r)
A=json.load(open('au/voc.json'));k=''.join(A['characters']).index('\n');print('old para0 end',A['character_end_times_seconds'][k-1],'next',A['character_start_times_seconds'][k+2])
