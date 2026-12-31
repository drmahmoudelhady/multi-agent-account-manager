s=open('film.js',encoding='utf8').read()
for a,b,n in(("const GOLD='#F4B24A'","const GOLD='#EEC33E'",1),("z*=1+.13*Math.pow","z*=1+.24*Math.pow",1),("z*=1+.07*a","z*=1+.1*a",1),("const sp=20;","const sp=30;",1),("[m.hit,m.hit2]","[m.hit,m.hit2,m.hit3]",2),("g.length==1?1.5:1)","g.length==1?1.5:1.16)",1)):
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
open('film.js','w',encoding='utf8').write(s)
