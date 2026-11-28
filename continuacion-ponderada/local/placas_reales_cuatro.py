"""Tableros auténticos, reconstrucción de dos cilindros y pared reutilizable transpuesta."""
from collections import Counter
from itertools import accumulate,combinations,product
from functools import lru_cache
from random import Random
from placas_cuatro_universales import plate
from rev_pegado_masa_cinco import lines_on,seed
from recta_y_centro import check_h

@lru_cache(None)
def small(v):
    tot=sum((i+1)*j for i,j in enumerate(v))
    if not tot:return ()
    for a in product(*(range(h+1) for h in v)):
        if sum((i+1)*j for i,j in enumerate(a))!=12:continue
        t=small(tuple(j-x for j,x in zip(v,a)))
        if t is not None:return (tuple(i+1 for i,j in enumerate(a) for _ in range(j)),)+t
    return None

def redistribute(cols,r):
    hist=Counter(v for col in cols for v in col);pieces=[];res=[]
    for t in range(1,5):
        q,rem=divmod(hist[t],12//t);res.append(rem);pieces+=[(t,)*(12//t)]*q
    bins=pieces+list(small(tuple(res)))
    return [sum(bins[j:j+r//12],()) for j in range(0,len(bins),r//12)]

def trial(i,rng):
    k=rng.choice((8,9,12,18,24,39));r=(12 if i%3==0 else rng.randint(3,14))
    keep=rng.randrange(4);base=list(range(k+keep));ids=list(range(k+keep,k+keep+r));p=ids[-1]+1
    G=[];n=0
    while n<k:
        s=min(k-n,rng.randint(1,3));G.append(list(range(n,n+s)));n+=s
    extra=list(range(k,k+keep));L=[[*g,p] for g in G if len(g)>1]+[[p,*extra,*ids]]
    used={e for g in L for e in combinations(sorted(g),2)}
    def put(g):
        pairs=set(combinations(sorted(g),2))
        if pairs&used:return False
        used.update(pairs);L.append(g);return True
    for u in ids:
        for _ in range(70):put([u]+rng.sample(range(k),rng.randrange(2,5)))
    for _ in range(20):put(rng.sample(range(k),rng.randrange(3,6)))
    full=lines_on(range(p+1),L)
    cols=[[sum(x<k for x in g) for g in full if u in g and p not in g] for u in ids]
    if extra:G.append(extra)
    try:gen,_=seed(base,base+[p],p,[1]*p+[2],L,rng,G,max_length=5)
    except TypeError:return Counter(semilla_pendiente=1)
    oldmarks={(y-1,x-1) for x,y,z in gen}
    direct=plate(cols);M={(x,t-1) for x,c in enumerate(direct) for t in c};vol=0
    for a in (3,11):
        n=p+a;boxes=[(n-y-z-2,y+1,z+1) for y,z in oldmarks]+[(x+1,n-x-z-2,z+1) for x,z in M]
        vol+=check_h(boxes,p+1,L,[1]*p+[a])
    rep=int(r%12==0)
    if rep:
        M={(c-1,z) for z,t in enumerate(plate(redistribute(cols,r))) for c in t}
        assert all((r-1,z) in M for z in range(k))
        combined=M|{(x+r,z) for x,z in oldmarks}
        for a in (1,7):
            n=p+a;vol+=check_h([(n-x-z-2,x+1,z+1) for x,z in combined],p+1,L,[1]*p+[a])
    return Counter(geometrias=1,monomios=vol,planas=rep,secantes_cuatro=int(any(4 in c for c in cols)))
if __name__=='__main__':
    residuos=0
    for v in product(range(12),range(6),range(4),range(3)):
        if not sum(i*j for i,j in enumerate(v,1))%12:
            assert small(v) is not None;residuos+=1
    rng=Random(661937);st=Counter()
    for i in range(85):st+=trial(i,rng)
    print('Residuos de área múltiplo de doce',residuos,dict(st))
