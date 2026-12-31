import sys,json
sys.path.insert(0,'.');import cfg
s=open('../cov3/film.js',encoding='utf8').read()
a=s.index('\nconst S=[');b=s.index('\nconst ST=');lib,tail=s[:a],s[b:]
def line(a,b,e='\n'):
    global tail
    i=tail.index(a);j=tail.index(e,i);tail=tail[:i]+b+tail[j:]
line('const HOT=','const HOT='+json.dumps({k:1 for k in cfg.HOT},ensure_ascii=False)+';')
line('CUT=[','CUT='+json.dumps(cfg.CUT),';WORDS')
line('const NUM=',"const NUM={'~':''};")
for x,y in(("'الجزء الرابع'",cfg.END[0]),("'السباق'",cfg.END[1])):
    assert tail.count(x)==1,x
    tail=tail.replace(x,"'%s'"%y)
assert tail.count(',-52,64,CREAM')==1;tail=tail.replace(',-52,64,CREAM',',-84,64,CREAM')
open('film.js','w',encoding='utf8').write(lib+'\n'+open('../common.js',encoding='utf8').read()+'\n'+open('scenes.js',encoding='utf8').read()+tail)
