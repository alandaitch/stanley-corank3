"""Verifica las paredes con coordenadas, usando espacios lineales explícitos."""
from collections import Counter
from itertools import accumulate,combinations,permutations
from math import gcd, comb
from random import Random

def rectas(m,candidatas):
    pares=set(combinations(range(m),2));L=[]
    for f in candidatas:
        u=tuple(sorted(f));h=set(combinations(u,2))
        if h<=pares:pares-=h;L.append(u)
    return L+list(pares)

def prueba(w,L,orden,rng,completo=False):
    filas=[];fijas=None;bordes=[]
    for i,x in enumerate(orden):
        vivos=set(orden[i:])
        if any(vivos.issubset(f) for f in L):break
        vivos.remove(x)
        grupos=[set(l)&vivos for l in L if x in l and set(l)&vivos]
        sal=next(g for g in grupos if orden[i+1] in g)
        ent=set() if fijas is None else fijas&vivos
        # Cada orientación elegida se deduce colocando primero la restricción entrante.
        libre=grupos.copy();rng.shuffle(libre)
        if sal in libre:libre.remove(sal)
        if ent in libre:libre.remove(ent)
        if fijas is None or not ent:
            izquierda=bool(rng.randrange(2))
        elif ent==sal:
            izquierda=bordes[-1]
        else:
            izquierda=not bordes[-1]
        gs=[sal,*libre]+([ent] if ent and ent!=sal else [])
        if not izquierda:gs.reverse()
        filas.append((x,list(accumulate(sum(w[k] for k in g) for g in gs))))
        assert set.union(*gs)==vivos and sum(map(len,gs))==len(vivos)
        if not any(vivos.issubset(f) for f in L):
            d=gcd(*(w[j] for j in vivos))
            assert all(sum(w[j] for j in g)<=w[orden[i+1]]+d for g in grupos if g!=sal)
        fijas=sal;bordes.append(izquierda)
    assert filas
    cubiertas=0
    for (x,cuts),(y,nextcuts) in zip(filas,filas[1:]):
        for b in nextcuts[:-1]:
            # Dominación directa con las anchuras de los dos rectángulos.
            assert any(c>=b and cuts[-1]-c>=nextcuts[-1]-b for c in cuts[:-1])
            cubiertas+=1
    if not completo:return len(filas),cubiertas,0
    num=Counter({0:1});total=sum(w)
    for l in L:num[total-sum(w[k] for k in l)]-=1
    for k,v in enumerate(w):num[total-v]+=sum(k in l for l in L)-1
    hist=Counter();base=0
    for x,cs in filas:
        start=0
        for c in cs[:-1]:
            for i in range(start,c):
                for j in range(cs[-1]-c):
                    hist[base+i+j]+=1;hist[base+w[x]+i+j]-=1
            start=c
        base+=w[x]
    real=list(accumulate(hist[i] for i in range(total-2)))
    assert all(h==sum(v*comb(d-k+2,2) for k,v in num.items() if k<=d)
               for d,h in enumerate(real))
    return len(filas),cubiertas,sum(real)

rng=Random(573911);s=Counter()
for rep in range(140):
    m=rng.randrange(6,16);h=rng.randrange(1,m-2);b=rng.randrange(1,7)
    H=[b+rng.randrange(1,5)]
    for j in range(1,h):
        H.append(max(H[-1]+max(1,b-1),2*b-1)+rng.randrange(3))
    w=H+[b]*(m-h);candidatas=[]
    for a in combinations(range(m),3):
        if a[-1]>=h:candidatas.append(a)
    rng.shuffle(candidatas)
    L=rectas(m,candidatas)
    orden=[0,*range(h-1,0,-1),*range(h,m)]
    v=prueba(w,L,orden,rng,rep%5==0)
    s.update(dict(zip(('pisos','esquinas','monomios'),v)));s['corolario']+=1
# Geometrías con rectas más largas, puntos estrictamente supercrecientes en el orden.
for rep in range(90):
    m=rng.randint(7,15);orden=list(range(m));rng.shuffle(orden)
    cands=[rng.sample(range(m),rng.randint(3,6)) for i in range(4*m)]
    L=rectas(m,cands);w=[0]*m
    for j,x in enumerate(orden):w[x]=3*2**(m-j)
    v=prueba(w,L,orden,rng)
    s.update(dict(zip(('pisos','esquinas','monomios'),v)));s['general']+=1
print(dict(s))
