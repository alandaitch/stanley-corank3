"""Control de dos caras en diez puntos. Ningún humano revisó este texto."""
import signal
from collections import Counter
from itertools import combinations,product
from math import comb
signal.alarm(15)
if not __debug__:raise SystemExit('Activar comprobaciones')

def check_geometry(V,L):
    assert all(len(r)>=2 and r<V for r in L)
    for x,y in combinations(V,2):
        assert sum(x in r and y in r for r in L)==1

P=set(range(13))
A=[{i,(i+1)%13,(i+3)%13,(i+9)%13} for i in P]
check_geometry(P,A)
assert all(not {0,1,2}.issubset(r) for r in A)
V=P-{0,1,2}
Q=[r&V for r in A]
check_geometry(V,Q)
assert Counter(map(len,Q))=={2:3,3:6,4:4}
T={13,14}
big=[]
for r in Q:
    if r=={3,5,11}:big.append(r|{13})
    elif r=={4,10}:big.append(r|T)
    else:big.append(r)
big.extend([{x,y} for x,y in combinations(V|T,2) if not any(x in r and y in r for r in big)])
check_geometry(V|T,big)
assert Counter((len(r&V),len(r&T)) for r in big if r&T and r&V)=={(1,1):13,(3,1):1,(2,2):1}

# Directamente por la definición del dual, sobre todos los subconjuntos.
H=[0]*8
for r in range(8):
    for I in combinations(V,r):
        if any(V-set(I)<=line for line in Q):continue
        for i in range(r,8):H[i]+=(-1)**(i-r)*comb(7-r,i-r)
print('Serie del dual',H)
res=[H[i]-(2*i+1)+(i==7) for i in range(8)]
assert res==[0,0,1,3,6,10,11,4]
print('Residuo tras una omisión',res[2:])

def layer(d):
    return [(x,y,d-x-y) for x in range(d+1) for y in range(d-x+1)]
def divides(x,y):
    return all(a<=b for a,b in zip(x,y))

# Columnas de la matriz de divisibilidad entre grados 4 y 5.
cols=[sum((1<<j) for j,x in enumerate(layer(4)) if divides(x,y)) for y in layer(5)]
hist=Counter(bin(a|b|c|d).count('1') for a,b,c,d in combinations(cols,4))
assert sum(hist.values())==5985 and max(hist)==10
print('Cuartetos por cantidad de divisores',sorted(hist.items()))

# Unidades en las dos caras y reglas locales.
faces=[[(j,7-j,0) for j in range(8)],[(j,0,7-j) for j in range(8)]]
allunits=set(faces[0]+faces[1])
rows=[[2]+[1]*8+[0],[1]*9+[0]]
missing=set()
wanted=set()
for units,row in zip(faces,rows):
    h=[9-j-m for j,m in enumerate(row)]
    assert h==sorted(h,reverse=True) and min(h)==0 and row[-1]==0
    for j,m in enumerate(row):
        if m==2:missing.add(units[j])
        if h[j] and m and h[j+1]<h[j]:
            assert m==1
            wanted.add(units[j])
assert missing=={(0,7,0)} and wanted==allunits-missing
assert sum(r.count(1) for r in rows)==17
print('Presencias distintas del contraejemplo',len(wanted))

# Unir cajas de todos los maximales y comparar con H, incluido cada patrón de borde.
g=[(0,0,5),(0,2,3),(1,1,3),(1,3,1),(3,1,1),(0,1,4),(0,3,2),(1,0,4),(1,2,2)]
boxes={x:set(product(*(range(a+1) for a in x))) for x in layer(7)}
def verify(removed):
    u=len(removed)
    top=(allunits-removed)|{(x,y+1,z+1) for x,y,z in g[:3+u]}
    I=set().union(*(boxes[x] for x in top))
    assert I&allunits==allunits-removed and Counter(map(sum,I))==dict(enumerate(H))
    for x,y,z in I:
        assert x==0 or (x-1,y,z) in I
        assert y==0 or (x,y-1,z) in I
        assert z==0 or (x,y,z-1) in I
        if (x+1,y,z) not in I and (x,y+1,z) not in I and (x,y,z+1) not in I:
            assert (x,y,z) in top
    return len(I)

def options(units):
    for mask in range(256):
        if mask&(mask<<1):continue
        yield frozenset(x for j,x in enumerate(units) if mask&(1<<j))

patterns={x|y for x,y in product(*(options(f) for f in faces)) if 1<=len(x)+len(y)<=6}
count=Counter(map(len,patterns))
assert count[1]==15
print('Patrones distintos por cantidad de omisiones',sorted(count.items()))
mass=0
for M in patterns:
    if len(M)>=2:mass+=verify(M)
print('Ideales completos',len(patterns)-count[1], 'monomios',mass)
# Si solo hay una omisión, nueve presencias no pueden impedir todas las ampliaciones.
choices=[]
for p in allunits:
    extra={x for x in allunits if x!=(7,0,0) and x!=p and frozenset([x,p]) in patterns}
    if p==(7,0,0):extra-={(6,1,0),(6,0,1)}
    assert len(extra)>9
    choices.append(len(extra))
print('Segundas omisiones posibles fuera de la esquina',sorted(Counter(choices).items()))
