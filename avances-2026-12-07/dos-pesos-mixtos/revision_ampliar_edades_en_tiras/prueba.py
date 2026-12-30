# Control independiente de AETE1 y AETE2, Python 3.10 sin dependencias
from itertools import combinations as combos, combinations_with_replacement,product
from fractions import Fraction
from math import gcd
from collections import defaultdict,Counter
from pathlib import Path
familias=defaultdict(list)
area=numero=0
for ln in Path('piezas_ampliar_edades_en_tiras.txt').read_text().splitlines():
    z=ln.split()
    c,g,t,v=map(int,z[:4])
    W=g+t
    assert (c,g,t) not in [(6,8,8),(7,9,9)] if not v else ((c,g,t) in [(6,8,8),(7,9,9)] and v==t)
    H=len(z)-4
    assert H and H%c==0
    m=set()
    for y,a in enumerate(z[4:]):
        mask=int(a,16)
        assert 0<=mask<1<<W
        m.update((x,y) for x in range(1,W+1) if mask>>(x-1)&1)
    assert min(x for x,y in m)>=c and min(y for x,y in m)>=c-1
    m.update((x,H+c-1) for x in (g,W))
    if v:m.update((W+v,y) for y in range(c-1,H+c,c))
    def distancia(x,y):return min(i+j-x-y for i,j in m if i>=x and j>=y)
    assert [distancia(x,0) for x in range(1,W+1)]==[c-1+j for p in (g,t) for j in reversed(range(p))]
    q=[0]*(c+t-1)
    for x in range(1,W+1):
        for y in range(H):q[distancia(x,y)]+=1
    for p in (g,t):
        for i,j in product(range(p),range(c)):q[i+j]-=H//c
    assert sum(q)==0 and q[:c]==[q[0]*(i+1) for i in range(c)]
    familias[c,g,t].append(q[:1]+q[c:-1])
    area+=W*H
    numero+=1
assert set(familias)=={(c,g,t) for c,b in [(5,9),(6,10),(7,9),(8,9)] for g,t in combinations_with_replacement(range(c+1,b+1),2)}
assert numero==210 and area==223922
print(len(familias),'familias,',numero,'piezas,',area,'celdas')

def det(M):
    m=[list(map(Fraction,r)) for r in M]
    z=Fraction(1)
    for j in range(len(M)):
        p=next((i for i in range(j,len(M)) if m[i][j]),None)
        if p is None:return 0
        if j!=p:
            m[j],m[p]=m[p],m[j]
            z=-z
        z*=m[j][j]
        for k in range(j+1,len(M)):
            r=m[k][j]/m[j][j]
            m[k]=[a-r*b for a,b in zip(m[k],m[j])]
    assert z.denominator==1
    return z.numerator

for (c,g,t),r in sorted(familias.items()):
    d=len(r[0])
    indice=gcd(*(det(M) for M in combos(r,d)))
    assert indice>0 and d==t-1
    # Dependencias positivas por cofactores de subconjuntos
    rec=set()
    for size in range(d+1,1,-1):
        for idx in combos(range(len(r)),size):
            if rec.issuperset(idx):continue
            for cols in combos(range(d),size-1):
                coeffs=[(-1)**i*det([[r[p][j] for j in cols] for p in idx if p!=k]) for i,k in enumerate(idx)]
                if not all(z*coeffs[0]>0 for z in coeffs):continue
                if all(sum(z*r[p][j] for z,p in zip(coeffs,idx))==0 for j in range(d)):
                    rec.update(idx)
                    break
    assert len(rec)==len(r), (t,g,rec)
    print('Familia',c,g,t,'dimensión',d,'cambios con relación positiva',len(rec))


# Región alta, con marca ficticia tan próxima como permiten los rellenos.
altas=0
for c in range(2,19):
    for s in range(2*c+1,5*c+1):
        H=s+2
        m={(c,c+1),(2*c,c),(2*c,H),(2*c-1,H+c),(2*c,H+c)}
        q=Counter(distancia(x,y) for x in range(1,2*c+1) for y in range(1,H+1)
                  if x>=c or y<=c+1)
        ref=Counter(i+j for i in range(c+1) for j in range(H-c))
        ref[s+1]-=1
        assert max(q)==s and all(q[j]==ref[j] for j in range(2*c,s+2))
        altas+=1
print('Regiones altas',altas)

def ajuste(c,p,delta,eps):
    H=2*c-p+delta
    global m
    m={(c,c-1),(c+p,H-1),(c+p,-1)}
    m|={(2*c+p,y) for y in (-c-1,eps,c,2*c,3*c)}
    return Counter(distancia(x,y) for x in range(1,2*c+p+1) for y in range(-c, H))
pares=0
for c in range(2,19):
    for p in range(1,c):
        total=Counter()
        for delta in (1,0):
            a=ajuste(c,p,delta,-1);a.subtract(ajuste(c,p,delta,0))
            if delta:total.update(a)
            else:total.subtract(a)
        assert total==Counter({2*c-1:1,2*c-p-1:-1})
        pares+=1
print('Transferencias',pares)
