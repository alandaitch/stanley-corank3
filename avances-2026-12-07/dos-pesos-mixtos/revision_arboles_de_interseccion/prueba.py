"""Ensayo por máximos coordenados y caminos de pares. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb

@cache
def tri(d):
    return tuple((x,y,d-x-y) for x in range(d+1) for y in range(d-x+1))


def below(p,q):
    return p[0]<=q[0] and p[1]<=q[1] and p[2]<=q[2]


@cache
def join(p,q):
    return tuple(map(max,p,q))


@cache
def prev(p):
    return tuple(tuple(v-(j==i) for j,v in enumerate(p))
                 for i in range(3) if p[i])


def lists(L):
    yield ()
    for i,v in enumerate(L):
        for T in lists([w for w in L[i+1:] if not below(v,w)]):
            yield (v,)+T


def comps(V,E):
    # Propagación de etiquetas de componentes.
    id = {v:v for v in V}
    for i,j in E:
        a,b=id[i],id[j]
        if a!=b:
            id = {v:(a if x==b else x) for v,x in id.items()}
    return len(set(id.values()))


def minimal_graph(n,L):
    # Añadir una arista de máximo u solo si sus extremos no se conectan
    # por aristas ya seleccionadas con máximo <=u.
    pairs = sorted((sum(join(i,j)),join(i,j),i,j) for i,j in combinations(L,2))
    E=[]
    for d,u,i,j in pairs:
        if d>=n:
            break
        V = [v for v in L if below(v,u)]
        P = [(x,y) for x,y in E if below(join(x,y),u)]
        if comps(V,P+[(i,j)]) < comps(V,P):
            E.append((i,j))
    return E


def state(n,L,E):
    holes=set()
    statuses=[]
    deficit=[0]*n
    for d in range(n):
        count=0
        for u in tri(d):
            V = [v for v in L if below(v,u)]
            P = [(x,y) for x,y in E if below(join(x,y),u)]
            k = comps(V,P)
            if not V:
                holes.add(u)
            if k>=2:
                count+=1
            deficit[d]+=len(P)+1-len(V)
        statuses.append(count)
    return holes,statuses,deficit


def pure(n,H):
    maxs=H-{y for x in H for y in prev(x)}
    return bool(maxs) and all(sum(v)==n-3 for v in maxs)


def inspect(n,L):
    E = minimal_graph(n,L)
    V = Counter(n-sum(p) for p in L)
    C = Counter(n-sum(join(i,j)) for i,j in E)
    independent = Counter()
    for u in {join(i,j) for i,j in combinations(L,2)}:
        if sum(u)>=n:
            continue
        # Grafo completo de parejas con máximo estricto en el filtro.
        T = [v for v in L if below(v,u)]
        old=[(i,j) for i,j in combinations(T,2) if join(i,j)!=u]
        independent[n-sum(u)] += comps(T,old)-1
    assert independent==C
    H,status,deficit=state(n,L,E)
    assert not any(status) and min(deficit)>=0
    profile=tuple(V[m]-C[m] for m in range(1,n))
    J = n*n-sum(m*m*x for m,x in enumerate(profile,1))
    assert J==sum(deficit[-2:])
    assert (J==0)==pure(n,H)
    if J==0:
        h=sum(sum(v)==n-3 for v in H)
        assert 1-sum(profile)==h
        assert sum(m*x for m,x in enumerate(profile,1))==n
        assert len(L)<=2*h+1 and len(E)<=3*h
        assert all(sum(v in e for e in E)>=3-(sum(x>0 for x in v)==1)
                   for v in L)
        for d in range(n+1):
            coeff=sum(c*sum(sum(v)==d-j for v in H) for j,c in enumerate((1,-3,3,-1)))
            assert coeff==(1 if d==0 else -h if d==n else -profile[n-d-1])
    return profile,J==0,V


def small(n):
    L0=[v for k in range(1,n-1) for v in tri(k)]
    data=[inspect(n,L) for L in lists(L0)]
    targets={P for P,good,V in data if good}
    passed=0
    for P,good,V in data:
        for Q in targets:
            if any(Q[i-1]>V[i] for i in range(1,n)):
                continue
            # D-C = P-Q.
            if all(sum(P[i:])>=sum(Q[i:]) for i in range(n-1)):
                assert P==Q and good
                passed+=1
    assert passed==2**len(tri(n-3))-1
    print(n,"anticadenas",len(data),"perfiles puros",len(targets),"aceptadas",passed)


def all_pure(n):
    terms=tri(n-3)
    stats=Counter()
    for mask in range(1,1<<len(terms)):
        H={v for k in range(n-2) for v in tri(k)
           if any((mask>>i)&1 and below(v,t) for i,t in enumerate(terms))}
        L=tuple(v for k in range(1,n-1) for v in tri(k) if v not in H and all(q in H for q in prev(v)))
        P,good,V=inspect(n,L)
        assert good
        stats["ideales"]+=1
        stats["igualdad"]+=len(L)==2*mask.bit_count()+1
    print(n,sorted(stats.items()))


def exceptions():
    A=[(2,1,0),(3,0,0),(2,0,1)]
    for b in (0,1):
        L=A+[p for p in tri(4) if not any(below(v,p) for v in A) and (b or p!=(0,2,2))]
        E=[(A[0],A[1]),(A[1],A[2])]+([(A[0],A[2])] if b else [])
        if b:
            pairs=[(i,j) for i,j in combinations(L,2) if sum(join(i,j))==5 and join(i,j)!=(1,1,3)]
            assert len(pairs)>=15
            E.extend(pairs[:15])
        else:
            for u in tri(5):
                V = [v for v in L if below(v,u)]
                for i,j in combinations(V,2):
                    if join(i,j)!=u:continue
                    P=[(p,q) for p,q in E if below(join(p,q),u)]
                    if comps(V,P)>comps(V,P+[(i,j)]):
                        E.append((i,j))
        H,status,_=state(6,L,E)
        assert (2,0,0) in H and not pure(6,H)
        assert bool(status[4])!=bool(b) and bool(status[5])==bool(b)
        assert Counter(6-sum(join(i,j)) for i,j in E)==Counter({1:15,2:2+b})
        print("Ejemplo",1+b,"fallos en 4,5",status[-2:])


if __name__=="__main__":
    for n in range(3,6):
        small(n)
    all_pure(6)
    exceptions()
