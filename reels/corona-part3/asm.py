s=open('../cov/film.js',encoding='utf8').read().split('\n')
f=lambda p:next(i for i,l in enumerate(s) if l.startswith(p))
lib=s[:f('const S=[')];sea2=s[f('const sea2')];tail='\n'.join(s[f('const D='):])
lib='\n'.join(lib)
for x,y in(("-190 170 -196 480H90C96 300","-190 170 -196 1000H90C96 300"),("-222 220 -224 420H224C222 220","-222 220 -224 760H224C222 220"),("c.strokeStyle='#0c0e1c';c.lineWidth=9;c.stroke(P('M-62","if(!o.nos){c.strokeStyle='#0c0e1c';c.lineWidth=9;c.stroke(P('M-62"),("c.arc(82,146,15,0,7);c.fill()}","c.arc(82,146,15,0,7);c.fill()}}")):
    assert lib.count(x)==1,x
    lib=lib.replace(x,y)
def r(a,b,n=1):
    global tail
    assert tail.count(a)==n,(tail.count(a),a);tail=tail.replace(a,b)
r('const D=53.9;','')
i=tail.index('const HOT=');j=tail.index('\n',i)
tail=tail[:i]+"const HOT={'كورونا!':1,'الفيروس':1,'تهاجمها!':1,'اترفض.':1,'اترفض!':1,'مشكلة.':1,'بتموت؟':1,'نزّلت':1};"+tail[j:]
i=tail.index('CUT=[');j=tail.index(';WORDS',i)
tail=tail[:i]+"CUT=[[2,3,3,4],[2,3,3,2,4,3],[2,4,3,4],[4,4,2],[2,1,1,1,3,3,4],[2,4,4,1,3],[2,4,4,1,2],[5,4],[3,2,3,4],[1,2,4,2]]"+tail[j:]
i=tail.index('const NUM=');j=tail.index('\n',i)
tail=tail[:i]+"const NUM={'خمسة':'','وتمانين،':'1985','تسعمية':'900','وتسعين،':'1995','ألفين':'2005','وخمسة.':'','بخمستاشر':'بـ15'};"+tail[j:]
r('52.42','LE',2);r(".replace('حَذَّرِت','حذّرت')","");r("CAP[0]=[...CAP[0]];","")
r("'الجزء التاني'","'الجزء الرابع'");r("'السفينة'","'السباق'")
open('film.js','w',encoding='utf8').write(lib+'\n'+sea2+'\n'+open('scenes.js',encoding='utf8').read()+tail)
