"""Control de ANFITRIONES_EN_DOS_EXTREMOS. Solo biblioteca estándar."""
from collections import Counter
from itertools import combinations, accumulate
from random import Random

rng=Random(29076)
stats=Counter()

def make_words(D,H,L,d,w,v,c,drop,loose):
    r=len(w)
    assert H<=L<D and min(w[:-1])>=max(2*H+L-1,2*H+2*L-2-d)
    assert all(d<=ci<=H for ci in c)
    lists=[[],[]]
    words=[]
    removed=set()
    for m in range(r):
        low=(m+1)%2
        high=1-low
        if m:
            for side in (low,high):
                if drop:
                    while lists[side] and w[lists[side][-1]]+H<=w[m-1]+1:
                        removed.add(lists[side].pop())
            lists[low].insert(0,m-1)
        key=v[m,m+1] if m+1<r else 0
        groups=loose[m][:]
        assert sum(groups)+key+sum(v[i,m] for i in range(m))==D
        assert all(0<z<=L for z in groups)
        rng.shuffle(groups)
        sides=[[],[]]
        if key:
            sides[high].append(key)
        if m:
            assert D>=H+L-1+sum(v[i,m] if i in removed else c[i] for i in range(m))
        for side in (low,high):
            part=sides[side]
            mass=sum(part)
            E=0
            for j,i in enumerate(lists[side]):
                E+=c[i]
                h=v[i,m]
                assert h<=c[i]
                lower,upper=(E+H,E+H+L-1) if side==high else (E-L+1,E)
                if not j and side==low:
                    lower=0
                while mass+h<lower:
                    u=groups.pop()
                    mass+=u
                    part.append(u)
                part.append(w[i]+h)
                mass+=h
                assert lower<=mass<=upper
        rest=groups+[w[i]+v[i,m] for i in removed]
        rng.shuffle(rest)
        word=sides[0]+rest+sides[1][::-1]
        assert len(word)>=2 and sum(word)==D+sum(w[:m])
        cuts=list(accumulate(word))[:-1]
        words.append(cuts)
        if m:
            for x in words[-2]:
                assert any(x<=x2<=x+w[m-1] for x2 in cuts)
                stats['ventanas']+=1
        if m==2 and not drop:
            # Toda la frontera maximal permitida por (5), sin montar la torre.
            a,b=w[:2]
            for x in range(a+D-v[1,2]):
                z=min(D-1,a+D-2-x)
                assert any(x<u<a+b+D-z for u in cuts)
                stats['seccion']+=1
        stats['retirados']+=len(removed)
        stats['filas']+=1
    return words

def verify_series(base,w,pairs,words):
    # En cada fila contar por columnas de exponente X en las cajas.
    r=len(w)
    weights=w+base
    n=sum(weights)
    got=Counter()
    for m,cuts in enumerate(words):
        z=sum(w[m+1:])
        M=n-z-w[m]
        prev=0
        for x in cuts:
            # Nueva franja de X de prev a x-1, altura M-x y espesor w[m].
            for i in range(prev,x):
                for u,sign in ((0,1),(w[m],-1)):
                    a=i+u+z
                    got[a]+=sign
                    got[a+1]-=sign
                    got[a+M-x]-=sign
                    got[a+M-x+1]+=sign
            prev=x
    # Numerador previsto, contando rectas reales.
    long=[tuple(range(r,len(weights)))]+[(i,j,r+p) for (i,j),p in pairs.items()]
    assigned=set()
    for line in long:
        for pair in combinations(line,2):
            assert pair not in assigned
            assigned.add(pair)
    lines=long+[pair for pair in combinations(range(len(weights)),2) if pair not in assigned]
    expect=Counter({0:1})
    for line in lines:
        expect[n-sum(weights[i] for i in line)]-=1
        for i in line:
            expect[n-weights[i]]+=1
        expect[n]-=len(line)-1
    for b in weights:
        expect[n-b]-=1
    expect[n]+=len(weights)-1
    assert all(got[k]==expect[k] for k in set(got)|set(expect))
    stats['series']+=1

def rectangle():
    # Colores de pares sin repeticiones en cada vértice.
    r=rng.randint(3,15)
    H=rng.randint(1,6)
    base=[]
    while sum(base)<(r+1)*H-1:
        base.append(rng.randint(1,H))
    base[-1]-=sum(base)-((r+1)*H-1)
    w=[rng.randint(3*H-1,7*H) for _ in range(r-1)]+[rng.randint(1,3)]
    taken=[set() for i in range(r)]
    pairs={}
    v={}
    for i,j in combinations(range(r),2):
        candidates=[p for p in range(len(base)) if p not in taken[i]|taken[j]]
        v[i,j]=0
        if candidates and rng.randrange(5):
            p=rng.choice(candidates)
            pairs[i,j]=p
            v[i,j]=base[p]
            taken[i].add(p)
            taken[j].add(p)
    loose=[]
    for m in range(r):
        blocked={p for (i,j),p in pairs.items() if j==m or (i,j)==(m,m+1)}
        loose.append([a for p,a in enumerate(base) if p not in blocked])
    words=make_words(sum(base),H,H,H,w,v,[H]*r,False,loose)
    verify_series(base,w,pairs,words)

def abstract():
    r=rng.randint(3,23)
    H=rng.randint(1,12)
    L=H+rng.randint(0,7)
    d=rng.randint(0,H)
    c=[rng.randint(d,H) for i in range(r)]
    v={(i,j):rng.randint(0,c[i]) for i,j in combinations(range(r),2)}
    B=max(2*H+L-1,2*H+2*L-d-2)
    w=[B+rng.randint(0,3*B) for _ in range(r-1)]
    drop=bool(rng.randrange(2))
    if drop:
        w.sort()
    w.append(1)
    D=max(L+1,H+L-1+sum(c[:-1]))
    loose=[]
    for m in range(r):
        rem=D-sum(v[i,m] for i in range(m))-v.get((m,m+1),0)
        assert rem>=0
        groups=[]
        while rem:
            p=min(rem,L if rng.randrange(3)==0 else rng.randint(1,L))
            groups.append(p)
            rem-=p
        loose.append(groups)
    make_words(D,H,L,d,w,v,c,drop,loose)
    stats['abstractos']+=1

for _ in range(250):
    rectangle()
for _ in range(2500):
    abstract()
for k,v in sorted(stats.items()):
    print(k,v)
