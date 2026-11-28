"""Numeradores enteros por barrido de cajas. No requiere bibliotecas externas."""
from collections import Counter
from itertools import product,combinations
from random import Random


def limpio(c):
    return {v:w for v,w in c.items() if w}


def numerador(cajas):
    orden=sorted(cajas,key=lambda t:t[2],reverse=True)
    res=Counter()
    for j,c in enumerate(orden):
        hi=c[2];lo=orden[j+1][2] if j+1<len(orden) else 0
        if hi==lo:continue
        horiz=sorted(orden[:j+1],key=lambda t:t[0],reverse=True)
        altura=0
        for i,(xl,yt,_) in enumerate(horiz):
            xr=horiz[i+1][0] if i+1<len(horiz) else 0
            altura=max(altura,yt)
            for z,sgz in ((hi,-1),(lo,1)):
                for x,sgx in ((xl,-1),(xr,1)):
                    for y,sgy in ((altura,-1),(0,1)):
                        res[x+y+z]+=sgz*sgx*sgy
    return limpio(res)


def directo(cajas):
    I=set().union(*(set(product(*(range(v) for v in c))) for c in cajas))
    f=Counter(sum(u) for u in I);res=Counter()
    for dg,m in f.items():
        for i,b in enumerate((1,-3,3,-1)):res[dg+i]+=m*b
    return limpio(res)


def matroidal(pesos,rectas):
    n=sum(pesos);r=Counter({0:1});t=1-len(rectas)
    for L in rectas:r[n-sum(pesos[p] for p in L)]-=1
    for p,a in enumerate(pesos):
        incid=sum(p in L for L in rectas)-1
        r[n-a]+=incid;t+=incid
    r[n]-=t
    return limpio(r),t


def buscar(d,t,numer):
    pts=[(x+1,y+1,d-x-y+1) for x in range(d+1) for y in range(d-x+1)]
    for can in combinations(pts,t):
        if numerador(can)==numer:return can
    return None


if __name__=='__main__':
    rng=Random(10532);stats=Counter()
    for rep in range(300):
        d=rng.randrange(1,22)
        top=[(x+1,y+1,d-x-y+1) for x in range(d+1) for y in range(d-x+1)]
        cajas=rng.sample(top,rng.randint(1,min(20,len(top))))
        assert numerador(cajas)==directo(cajas)
        stats['barridos_cotejados']+=1
    rectas=[(0,1,2),(0,3),(1,3),(2,3)]
    for aa in product(range(1,4),repeat=4):
        X=sum(aa[:3]);z=aa[3]
        # Suma directa: rango dos sobre 0,1,2 y cuarta clase de rango uno.
        cajas=[(X-aa[0],aa[0],z),(aa[2],X-aa[2],z)]
        h,t=matroidal(aa,rectas)
        assert t==len(cajas) and h==numerador(cajas)==directo(cajas)
        stats['vectores_reales']+=1
        if max(aa)<=2:
            assert buscar(sum(aa)-3,t,h)
            stats['busquedas_exhaustivas_positivas']+=1
    print(dict(sorted(stats.items())))
