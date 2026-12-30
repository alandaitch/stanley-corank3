"""Control independiente. Dos ideales de grado catorce. Otra instancia de Codex."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

def base(C):
    return len(set(C)) == 3 and max(C) >= 4

def h_act(m):
    labels = [j for j,n in enumerate((4,2,2,1,5,3)) for _ in range(n*m)]
    n = len(labels)
    ret = [0]*(n-2)
    for B in combinations(range(n), 3):
        if not base([labels[i] for i in B]):
            continue
        noact = 0
        for x,j in enumerate(labels):
            if x in B:
                continue
            noact += any(i < x and base([j] + [labels[b] for b in B if b!=i]) for i in B)
        ret[noact] += 1
    return tuple(ret)

def h_sub():
    n=17
    coeff=Counter()
    for S in range(1<<n):
        L = [0]*4+[1]*2+[2]*2+[3]+[4]*5+[5]*3
        C = {j for i,j in enumerate(L) if not(S>>i&1)}
        if len(C)>=3 and max(C)>=4:
            d=S.bit_count()
            for i in range(n-3-d+1):
                coeff[d+i] += (-1)**i*comb(n-3-d,i)
    return tuple(coeff[j] for j in range(n-2))

def comprueba(v,h,m):
    def pts(ini,fin):
        return set(product(*(range(lo*m,hi*m) for lo,hi in zip(ini,fin))))
    union = set()
    prefixes = []
    hull = set()
    for b,p in v:
        assert sum(p)==17
        piece = pts(b,p)
        assert piece and piece.isdisjoint(union)
        union |= piece
        hull |= pts((0,0,0),p)
        prefixes.append(hull==union)
    f=Counter(sum(x) for x in union)
    assert union==hull and tuple(f[i] for i in range(max(f)+1))==h
    return prefixes

def ordenes(v):
    P = [p for b,p in v]
    # Intersección con las tres aristas que terminan en el nuevo maximal.
    def admite(k,prev):
        p=P[k]
        low=[max([0]+[P[j][e] for j in prev
             if all(i==e or P[j][i]>=p[i] for i in range(3))]) for e in range(3)]
        return all(any(P[j][i]<=low[i] for i in range(3)) for j in prev)
    count=Counter()
    for seq in permutations(range(7)):
        k=next((i for i in range(7) if not admite(seq[i], seq[:i])),7)
        count[k]+=1
    return tuple(count[i] for i in range(1,8))

I = [((0,0,0),(7,5,5)),((7,0,0),(10,1,6)),((7,1,0),(9,5,3)),
     ((0,5,0),(8,8,1)),((0,5,1),(5,7,5)),((0,0,5),(2,6,9)),((2,0,5),(7,3,7))]
I2 = [((a,b,0),(z,y,17-z-y)) for a,z in ((0,5),(5,8))
      for b,y in zip((0,4,6,8),(4,6,8,9)) if z+y<17]
base_h = h_sub()
assert base_h==(1,3,6,10,15,21,28,36,43,48,48,42,32,19,7)
print('Subconjuntos',base_h)
for m in range(1,4):
    h=h_act(m)
    if m==1:
        assert h==base_h
    a=comprueba(I,h,m)
    b=comprueba(I2,h,m)
    assert not all(a) and all(b)
    print('Escala',m,'grado',len(h)-1,'volumen',sum(h),'prefijos',sum(a),sum(b))
for idx,v in enumerate((I,I2)):
    C=ordenes(v)
    assert sum(C)==5040 and (C[-1]>0)==bool(idx)
    print('Ideal',idx+1,'órdenes por número de pasos válidos',C)
