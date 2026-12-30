"""Control independiente. Tres cajas necesarias. Otra instancia de Codex."""
from collections import Counter,defaultdict
from itertools import permutations,combinations,combinations_with_replacement,product
from math import prod

data=(
 ((0,0,0),(11,7,8)),((11,0,0),(14,3,9)),((11,3,0),(13,7,6)),
 ((0,7,0),(12,11,3)),((0,7,3),(8,10,8)),((0,0,8),(5,9,12)),((5,0,8),(11,5,10)))
sitios={p for b,p in data}
n=26

def act():
    A=[i for i,v in enumerate((9,5,4,3,3,2)) for j in range(v)]
    long={(1,3,5),(0,3,4),(2,4,5)}
    def base(ids):
        T=tuple(sorted(A[i] for i in ids))
        return len(set(T))==3 and T not in long
    f=[0]*(n-2)
    for B in combinations(range(n),3):
        if base(B):
            d=sum(any(i<x and base((set(B)-{i})|{x}) for i in B)
                  for x in range(n) if x not in B)
            f[d]+=1
    return f

def delta(A,B):
    return tuple(x-y for x,y in zip(A,B))

def shape(C):
    b,p=C
    return tuple(sorted(delta(p,b)))

def rho(s):
    a=[0]*(n+1); a[0]=1
    for j in s:
        for i in range(n,j-1,-1):
            a[i]-=a[i-j]
    return tuple(a)

def plus(P,Q):
    return tuple(x+y for x,y in zip(P,Q))

def ideal(cajas):
    # Inclusión y exclusión de cajas enteras desde el origen.
    Q=[p for b,p in cajas]
    area=sum((-1)**(k+1)*prod(map(min,zip(*T))) for k in range(1,len(Q)+1)
        for T in combinations(Q,k))
    return area==sum(prod(shape(B)) for B in cajas)

def shell(cajas):
    # Dependencias por contactos con las caras inferiores.
    dependencies=[]
    for b,p in cajas:
        pred=set()
        for j,(d,u) in enumerate(cajas):
            for i in range(3):
                if u[i]==b[i] and all(r==i or (b[r]<u[r] and d[r]<p[r]) for r in range(3)):
                    pred.add(j)
        dependencies.append(pred)
    free=set()
    while True:
        x={i for i,y in enumerate(dependencies) if y<=free}
        if x==free:
            return len(x)==len(cajas)
        free=x

def disjoint(b,p,U):
    for c,r in U:
        if all(i<j and x<y for i,j,x,y in zip(c,p,b,r)):
            return False
    return True

def origins(U,key=(-1,())):
    # Por el coeficiente nulo en todo origen ocupado distinto de cero.
    z={(0,0,0)}
    for b,p in U:
        for i in range(3):
            z.add(b[:i]+p[i:i+1]+b[i+1:])
    for x in sorted(z):
        if (sum(x),x)>key and not any(all(a<a1 for a,a1 in zip(x,p)) and
                all(a>=b1 for a,b1 in zip(x,b)) for b,p in U):
            yield x

def unique(U,Q,key):
    if not Q:
        if ideal(U):
            yield tuple(sorted(U))
        return
    for b in origins(U,key):
        for p in Q:
            if all(i<j for i,j in zip(b,p)) and disjoint(b,p,U):
                yield from unique(U+[(b,p)],Q-{p},(sum(b),b))

f=act()
assert f==[1,3,6,10,15,21,28,36,45,55,66,77,87,95,101,104,103,99,91,78,60,40,21,7]
print('Actividad externa',*f)
assert ideal(data) and not shell(data) and all(sum(p)==n and disjoint(b,p,data[:k]) for k,(b,p) in enumerate(data))
assert sum(map(lambda C:prod(shape(C)),data))==sum(f)
assert tuple(sum(rho(shape(C))[i] for C in data) for i in range(27))==tuple(
   sum((1,-3,3,-1)[j]*f[23-i+j] for j in range(4) if 0<=i-j<24) for i in range(27))
part=list(unique([],sitios,(-1,())))
assert part==[tuple(sorted(data))]
print('Particiones de la unión inicial',len(part))

shapes={s:rho(s)for s in combinations_with_replacement(range(1,25),3)if sum(s)<=26}
pair=defaultdict(list)
for s,t in combinations_with_replacement(shapes,2):
    pair[plus(shapes[s],shapes[t])].append((s,t))
print('Formas',len(shapes),'sumas de dos formas',len(pair))

def match(rem):
    goal=tuple(map(sum,zip(*(shapes[shape(B)]for B in rem))))
    if len(rem)==1:
        return {(s,)for s,y in shapes.items() if y==goal}
    if len(rem)==2:
        return set(pair.get(goal,[]))
    return {(s,t,u) for s,f in shapes.items() for t,u in pair.get(delta(goal,f),[]) if s<=t}

def place(U,Z,key):
    if not Z:
        if ideal(U):
            yield tuple(sorted(U))
        return
    S={26-sum(s) for s in Z}
    for b in origins(U,key):
        if sum(b) not in S:
            continue
        for j,s in enumerate(Z):
            if (j and s==Z[j-1]) or sum(b)+sum(s)!=26:
                continue
            for q in set(permutations(s)):
                p=plus(b,q)
                if (b,p) not in data and disjoint(b,p,U):
                    yield from place(U+[(b,p)],Z[:j]+Z[j+1:],(sum(b),b))

for k in range(1,4):
    neighbors=[]
    totals=0
    for rem in combinations(data,k):
        for Z in match(rem):
            totals+=1
            U=[a for a in data if a not in rem]
            neighbors.extend(place(U,Z,(-1,())))
    assert len(neighbors)==len(set(neighbors))==(6 if k==3 else 0)
    print('Distancia',k,'repartos de formas',totals,'vecinos',len(neighbors))
for nbr in sorted(neighbors):
    assert set(data)-set(nbr)==set(data[4:]) and shell(nbr)
    print('Nuevas',sorted(set(nbr)-set(data)))
A=((0,0,8),(6,7,13))
B=((6,0,8),(11,3,12))
C=((0,7,3),(5,9,12))
seq=[data[0],A,B,*data[1:4],C]
assert tuple(sorted(seq)) in neighbors and all(ideal(seq[:i]) for i in range(1,8))
