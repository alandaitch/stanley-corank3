"""Control independiente del criterio de márgenes."""
from itertools import accumulate, combinations_with_replacement, product
from collections import defaultdict,Counter


def cimas(x):
    return tuple(accumulate(sorted(x,reverse=True),initial=0))


def cortes(x,y,K):
    n=len(x)
    m=cimas(y)
    interval=set(range(K+1))
    for q in product((0,1),repeat=n):
        d=sum(a*b for a,b in zip(q,x))-m[sum(q)]
        r=sum(i>j for i,j in zip(q,q[1:]))
        t=sum(i<j for i,j in zip(q,q[1:]))
        interval={l for l in interval if d<=l*r+(K-l)*t}
    return interval


def optimo(x,y,K):
    # Maximizar por cantidad de elementos de cada selección y sus extremos.
    base={(0,0,0):0,(1,1,1):x[0]}
    for a in x[1:]:
        estados=defaultdict(list)
        for (b,e,s),p in base.items():
            estados[b,0,s].append(p)
            estados[b,1,s+1].append(p+a-(1-e)*K)
        base={k:max(V) for k,V in estados.items()}
    m=cimas(y)
    if any(v>m[s] for (b,e,s),v in base.items() if b==e):return set()
    L=max([0]+[v-m[s] for (b,e,s),v in base.items() if b>e])
    R=min([K]+[m[s]-v for (b,e,s),v in base.items() if b<e])
    return set(range(L,R+1))


def prueba(n):
    hist=Counter()
    clases=defaultdict(list)
    for z in product(range(4),repeat=n):
        clases[sum(z)].append((cimas(z),tuple(accumulate(z))))
    for y in combinations_with_replacement(range(4),n):
        M=cimas(y)
        Z=[p for m,p in clases[sum(y)] if all(a<=b for a,b in zip(m,M))]
        for x in product(range(4),repeat=n):
            if sum(x)!=sum(y):continue
            E=set()
            for p in Z:
                dif=[0]+[a-b for a,b in zip(p,accumulate(x))]
                E.add((-min(dif),max(dif)))
            for K in range(4):
                fact={l for l in range(K+1) if any(a<=l and b<=K-l for a,b in E)}
                assert cortes(x,y,K)==fact==optimo(x,y,K)
                hist[bool(fact)]+=1
    print('Longitud',n,'imposibles',hist[False],'posibles',hist[True])


if __name__=='__main__':
    assert __debug__
    for n in range(1,6):prueba(n)
