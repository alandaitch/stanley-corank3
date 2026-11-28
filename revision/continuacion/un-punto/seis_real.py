"""SEIS_EXTERIORES en geometrías reales: subconjuntos de PG(2,5) (toda recta tiene <=6 puntos)
y de PG(2,7) con p elegido para que las exteriores tengan <=6 puntos.
Construye palabra (programación dinámica propia), marcas por sombras y el ideal pegado;
verifica con a en {1,8,40}. Uso: python3 seis_real.py SEMILLA CANTIDAD"""
import sys, random
from collections import Counter
from nucleo import *
from barrido import profile
seed,cnt=int(sys.argv[1]),int(sys.argv[2]); rng=random.Random(seed); st=Counter(); bad=[]
for it in range(cnt):
    q=rng.choice([5,5,7]); P=pg_points(q); Lall=lines_of(P,q)
    if q==5:
        S=set(range(len(P)))-set(rng.sample(range(len(P)),rng.randint(0,20)))
    else:
        S=set(range(len(P)))
        for L in rng.sample(Lall,rng.randint(2,4)): S-=set(L)
        S-=set(rng.sample(sorted(S),rng.randint(0,10)))
    pts=[P[i] for i in sorted(S)]
    if len(pts)<5: continue
    L=lines_of(pts,q)
    if any(len(l)==len(pts) for l in L): continue
    seen=set()
    for p in range(len(pts)):
        rays,ext=pointed(len(pts),L,p)
        es=[len(l) for l in ext]
        if not es or max(es)>6: continue
        pr=profile(len(pts),L,p)
        if pr in seen: continue
        seen.add(pr)
        g=sorted((len(r) for r in rays),reverse=True)
        F={}
        for l in es:
            for j in range(1,l-1): F[j]=F.get(j,0)+(l-1-j)
        w=find_word(g,F)
        if w is None:
            st['sin palabra (DP truncada)']+=1; bad.append((q,len(pts),g,sorted(es))); continue
        for a in (1,8,40):
            wt=[1]*len(pts); wt[p]=a
            h=hvector_dual(len(pts),L,wt)
            try:
                I=shadow_ideal(g,es,w,a); ok,why=verify_ideal(I,h)
            except Falla as ex: ok,why=False,str(ex)
            st['ok' if ok else 'FALLA '+why]+=1
            if not ok: bad.append((q,len(pts),p,a,why))
        st['max W']=max(st['max W'],len(pts)-1); st['con séxtuple']+= (max(es)==6)
print(dict(st)); print(bad[:10])
