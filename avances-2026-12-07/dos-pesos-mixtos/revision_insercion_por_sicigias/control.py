"""Enumeración por ideales iniciales y cilindros. No requiere álgebra computacional."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product


def nivel(n,c):
    if c==1:
        yield (n,)
    else:
        for x in range(n+1):
            for t in nivel(n-x,c-1):
                yield (x,)+t


def sube(x,i,f=1):
    return x[:i]+(x[i]+f,)+x[i+1:]


def elimina(x,i):
    return x[:i]+x[i+1:]


def bajos(x):
    return product(*(range(z+1) for z in x))


def finitos(c,d):
    U=[v for j in range(d+1) for v in nivel(j,c)]
    A=[set()]
    for v in U:
        P=set(bajos(v))-{v}
        A += [Y|{v} for Y in A if P<=Y]
    return A


def histograma(Y):
    return Counter(sum(v) for v in Y)


def componentes(delta):
    U={i for i,m in enumerate(delta) if m}
    G=[]
    while U:
        i=U.pop()
        A={i}
        while True:
            B={j for j in U if any(delta[k] & delta[j] for k in A)}
            if not B:
                break
            A|=B
            U-=B
        G.append(A)
    return G


def cilindros(c,d,b):
    I=range(c)
    V=list(product(range(b+1),repeat=c))
    perfiles=finitos(c-1,b)
    T=[set(bajos(v)) for v in nivel(d,c)]
    U=[set().union(*Z) for i in range(1,len(T)+1)
       for Z in combinations(T,i)]
    G=Counter()
    for indices in product(range(len(perfiles)),repeat=c):
        if list(indices)!=sorted(indices):
            continue
        # Los índices ordenados solo se usan para reducir el barrido.
        # En más de dos ejes no se pretende que las permutaciones coincidan.
        E=tuple(perfiles[k] for k in indices)
        @lru_cache(None)
        def act(x):
            return tuple(i for i in I if elimina(x,i) in E[i])
        N=[v for v in V if act(v)]
        if not N:
            continue
        H=Counter(sum(v) for P in E for v in P)
        for v in N:
            k=len(act(v))-1
            H[sum(v)]-=k
            H[sum(v)+1]+=k
        R=+H
        assert H==R
        if max(R)>d+1:
            continue
        G['cilindros']+=1
        dist={}
        bordes=set()
        for x in N:
            L=[]
            for i in I:
                y=sube(x,i)
                if not act(y):
                    L.append(set())
                else:
                    L.append({j for j in I if j!=i and act(sube(y,j))}|{i})
            # Cierre transitivo de los conjuntos de vecinos.
            comp=componentes(L)
            if len(comp)>1:
                assert sum(x)<=d
            if sum(x)<=d:
                dist[x]=comp
            for i in I:
                if not x[i] and all(not act(sube(x,j)) for j in I if j!=i):
                    bordes.add((x,i))
        for A in U:
            if not all(act(v) for v in A):
                continue
            G['casos']+=1
            acepta=all(x in A and (sum(x)==d or all(
                 any(sube(x,i) in A for i in W) for W in P))
                 for x,P in dist.items() if len(P)>1)
            acepta &=all(sum(y)>d or y in A for y,i in bordes)
            sincruces=all(x in A for x in N if len(act(x))>=2)
            G['sincruces']+=sincruces
            G['admitidos']+=acepta
            if acepta and any(y not in A for y,i in bordes):
                G['borde']+=1
            if acepta and any(len(dist[x])>1 for x in A):
                G['ramas']+=1
            for f in (1,2,d+4):
                nueva=set(A)
                for i in I:
                    for z in E[i]:
                        h=0
                        while z[:i]+(h,)+z[i:] in A:
                            h+=1
                        nueva.update(z[:i]+(h+j,)+z[i:] for j in range(f))
                maxs={v for v in nueva if all(sube(v,i) not in nueva for i in I)}
                pura=all(sum(v)==d+f for v in maxs)
                meta=Counter(sum(x)+f for x in A)
                for j in range(f):
                    meta.update({q+j:k for q,k in R.items()})
                exacta=meta==histograma(nueva)
                assert exacta==sincruces
                assert (exacta and pura)==acepta
                if sincruces:
                    origen={sube(y,i,f-1) for y,i in bordes if y not in A}
                    for x in A:
                        for P in dist[x]:
                            if any(sube(x,i) in A for i in P):
                                continue
                            ejes=set().union(*(act(sube(x,i)) for i in P))
                            assert len(ejes)==1
                            origen.add(sube(x,next(iter(ejes)),f))
                    assert origen==maxs
    print('c,d,b',c,d,b,dict(G))


if __name__=='__main__':
    for c,d,b in [(2,0,2),(2,2,4),(2,4,5),(3,0,2),(3,1,2),(3,2,3),(4,0,1)]:
        cilindros(c,d,b)
