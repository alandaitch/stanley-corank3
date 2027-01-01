"""Comprobación independiente de DPUEX1. Correr con aserciones."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations, accumulate
from random import Random

rng=Random(67231)
counts=Counter()


def equilibrio(v, peso, minimo, maximo):
    # Ordenar desde los extremos con desvíos multiplicados por 2N.
    n=len(v)
    v=sorted(v,key=peso)
    total=sum(map(peso,v))
    salida=[]
    error=0
    while v:
        i=-1 if rng.randrange(2) else 0
        if not minimo*n<=error+2*(n*peso(v[i])-total)<=maximo*n:
            i=-1-i
        z=v.pop(i)
        error+=2*(n*peso(z)-total)
        assert minimo*n<=error<=maximo*n
        salida.append(z)
    assert error==0
    return salida


def ensayar(n,L,delta,a,m,F,modo):
    # T={-1,...,-n}, Q={0,...,L-1}. El extremo libre pesa F.
    T=set(range(-n,0))
    w={t:a for t in T}
    w.update(enumerate(sorted(rng.choices(range(m,m+delta+1),k=L-1))+[F]))
    tabla=[{} for _ in range(L)]
    # Factorizaciones parciales por color suma modular.
    perm=rng.sample(range(L),L)
    colores=rng.sample(range(max(n,L)),n)
    for t,color in zip(sorted(T),colores):
        for j in range(L):
            i=(color-j)%max(n,L)
            if i>=j or modo==0 or modo==1 and rng.randrange(2):
                continue
            h,k=sorted((perm[i],perm[j]))
            assert h not in tabla[k] and t not in tabla[k].values()
            tabla[k][h]=t

    def fila(k):
        alta=(k-n)%2==1
        temp=tabla[k]
        libres=rng.sample(sorted(T-set(temp.values())),n-len(temp))
        sueltas=sorted(set(range(k))-set(temp))
        rng.shuffle(sueltas)
        P=list(temp.items())+list(zip(sueltas,libres))
        U=[(q,None) for q in sueltas[len(libres):]]
        assert len(P)==n and len(U)==k-n
        rng.shuffle(P)
        rng.shuffle(U)
        def masa(e):
            return w[e[0]]+(a if e[1] else 0)
        if k<=n+2:
            lo,hi=-delta,delta
        elif alta:
            lo,hi=-a+3*delta,a+5*delta
        else:
            lo,hi=-a-5*delta,a-3*delta
        R=equilibrio(P[2:]+U[2:],masa,lo,hi)
        bloques=P[:2]+R+U[:2] if alta else U[:2]+R+P[:2]
        real=[]
        for q,t in bloques:
            if q in temp:
                real.append((q,t))
            elif t is None:
                real.append((q,))
            else:
                counts['ficticias']+=1
                real.extend([(t,),(q,)] if alta else [(q,),(t,)])
        return [q for q,t in bloques],real,list(accumulate(map(masa,bloques),initial=0))

    if L>n+1:
        slots,especial,conjunto=fila(n+1)
    else:
        slots=rng.sample(range(n+1),n+1)
    def corta(k):
        temp=tabla[k]
        ausente=rng.choice(sorted(set(slots)-set(temp)))
        libres=sorted(T-set(temp.values()))
        rng.shuffle(libres)
        real=[]
        for q in slots:
            if q in temp:
                real.append((q,temp[q]))
                continue
            h=[]
            if q<k:
                h.append((q,))
            if q!=ausente:
                h.append((libres.pop(),))
            rng.shuffle(h)
            real.extend(h)
        assert not libres
        return real

    colineal=rng.randrange(2)
    if colineal:
        lineas=[tuple(T)]
    else:
        lineas=list(combinations(T,2))
    faltan=set(combinations(sorted(w),2))
    faltan={p for p in faltan if p[1]>=0}
    for k,tep in enumerate(tabla):
        for j,t in tep.items():
            lineas.append((t,j,k))
            for p in combinations((t,j,k),2):
                faltan.remove(p)
    lineas.extend(faltan)
    N=sum(w.values())
    geom=Counter({0:1})
    incidencias=Counter()
    for l in lineas:
        geom[N-sum(w[j] for j in l)]-=1
        incidencias.update(l)
    for i,f in incidencias.items():
        geom[N-w[i]]+=f-1
    geom[N]-=sum(geom.values())
    if colineal or n==2:
        poli=Counter()
    else:
        e=N-n*a
        poli=Counter({e:1,e+(n-2)*a:-n*(n-1)//2,e+(n-1)*a:n*(n-2),
                      N:-(n-1)*(n-2)//2})
    ant=None
    for k in range(L):
        if k<=n:
            word=corta(k)
        elif k==n+1:
            word,previo=especial,conjunto
        else:
            _,word,actual=fila(k)
            if k==n+2:
                for j in range(2,n+1):
                    assert abs(previo[j]-actual[j]-2*a)<=3*delta
            else:
                for j in range(2,k-2):
                    if (k-n)%2==1:
                        assert 0<=actual[j]-previo[j]<=m-a
                    else:
                        assert a<=previo[j]-actual[j]<=m
                    counts['comparaciones']+=1
            previo=actual
        assert sorted(v for b in word for v in b)==list(range(-n,k))
        assert {b[0]:b[1] for b in word if len(b)==2}==tabla[k]
        masses=[sum(w[v] for v in b) for b in word]
        cut=list(accumulate(masses,initial=0))
        if ant:
            for x in ant:
                assert cut[bisect_left(cut,x)]<=x+w[k-1]
                counts['ventanas']+=1
            for i,b in enumerate(word):
                if len(b)==2:
                    s=cut[i]
                    r=bisect_left(ant,s+1)
                    # La lectura desde la derecha se permite en los primeros
                    # sitios y en una pareja situada en un extremo de la fila.
                    if r<len(ant) and ant[r]<s+a:
                        assert k<=n+1 or i in (0,len(word)-1)
                        t=cut[-1]-cut[i+1]
                        assert not any(t<ant[-1]-u<t+a for u in ant)
                        counts['desde_la_derecha']+=1
                    counts['zonas']+=1
        ant=cut
        counts['filas']+=1
        ext=N-cut[-1]-w[k]
        for d,sign in ((ext,1),(ext+w[k],-1)):
            poli[d]+=sign
            for v in masses:
                poli[d+cut[-1]-v]-=sign
            poli[d+cut[-1]]+=sign*(len(word)-1)
    assert poli==geom
    counts['numeradores']+=1


for n in range(2,8):
    for L in (1,n,n+1,n+2,n+3,3*n+10):
        for modo in range(3):
            for delta in (0,1,2,5):
                a=max(1,4*delta)
                ensayar(n,L,delta,a,4*a+8*delta,1,modo)
for n in (10,17,31,64):
    for modo in range(3):
        for t in range(4):
            d=1+rng.randrange(9)
            a=d*4+t
            ensayar(n,n*3+7,d,a,4*a+8*d+(t%2),10000 if t%2 else 1,modo)
for k,v in sorted(counts.items()):
    print(k,v)
