import random
from nucleo import *
rng=random.Random(3); st={}
for q in (3,5,7):
    P=pg_points(q)
    for _ in range(25):
        m=rng.randint(6,len(P)); S=rng.sample(P,m); L=lines_of(S,q)
        if any(len(l)==m for l in L): continue
        p=rng.randrange(m); rays,ext=pointed(m,L,p)
        for a in (1,2,3,7,20):
            w=[1]*m; w[p]=a; h=hvector_dual(m,L,w)
            try:
                I,info=tablero_ideal([len(x) for x in rays],[len(x) for x in ext],a)
                ok,why=verify_ideal(I,h); key='ok' if ok else 'VERIF '+why
            except Falla as ex: key='falla '+str(ex)[:20]
            st[key]=st.get(key,0)+1
print(st)
