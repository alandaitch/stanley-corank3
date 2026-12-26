"""Revisión de redondeo por intervalos. Python 3.10 o posterior."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import accumulate, combinations_with_replacement, product
from random import Random


def dominated(x,y):
    return (len(x)==len(y) and sum(x)==sum(y) and
            all(a<=b for a,b in zip(accumulate(sorted(x,reverse=True)),
                                    accumulate(sorted(y,reverse=True)))))


def bound(l,r,alpha):
    c=max(l,min(r,alpha))
    return l-c,r-c


def run(x,y,alpha,hard=True,stats=None):
    """Límite estricto superior para hard=True, inferior si es False."""
    assert dominated(x,y) and min(y)<=alpha<=max(y)
    y=tuple(sorted(y))
    # Fichas (valor virtual, índice izquierdo, derecho, índice real pendiente).
    active=[(v,i,i,i) for i,v in enumerate(y)]
    used=set()
    emitted=[]
    low,high=bound(y[0],y[-1],alpha)
    for k,t in enumerate(x):
        values=[p[0] for p in active]
        assert sorted(values)==values and dominated(x[k:],values)
        j=bisect_left(values,t)
        if values[j]==t:
            _,l,r,chosen=active.pop(j)
            if stats is not None:
                stats["igualdad"]+=1
                stats["igualdad tras fusión"]+=l<r
        else:
            assert 0<j<len(active)
            u,l,b,p=active[j-1]
            v,c,r,q=active[j]
            w=u+v-t
            assert u<t<v and u<w<v and b<c
            bottom,top=bound(y[l],y[r],alpha)
            permitted=[s for s in (p,q) if
                       (bottom<=w-y[s]<top if hard else bottom<w-y[s]<=top)]
            assert permitted
            live=permitted[0] if hard else permitted[-1]
            chosen=q if live==p else p
            active[j-1:j+1]=[(w,l,r,live)]
            if stats is not None:
                stats["fusión"]+=1
                stats["fusión con salto"]+=c>b+1
                stats["dos opciones"]+=len(permitted)==2
                stats["residuo en límite"]+=w-y[live] in (bottom,top)
        assert chosen not in used
        used.add(chosen)
        emitted.append(y[chosen])
        left=-1
        lo=hi=credit=0
        for value,l,r,p in active:
            assert left<l<=p<=r
            assert y[l]<=value<=y[r]
            assert all(j in used for j in range(l,r+1) if j!=p) and p not in used
            left=r
            a,b=bound(y[l],y[r],alpha)
            assert a<=value-y[p]<=b
            if l<r:
                assert y[l]<value<y[r]
                assert value-y[p]<b if hard else value-y[p]>a
            lo+=a
            hi+=b
            credit+=value-y[p]
        assert lo>=low and hi<=high
        assert credit==sum(emitted)-sum(x[:k+1])
        assert low<=credit<=high
        if hard and high>0:assert credit<high
        if not hard and low<0:assert credit>low
    assert sorted(emitted)==list(y)
    return tuple(emitted)


def exhaustive(n,b):
    Y=defaultdict(list)
    for y in combinations_with_replacement(range(b+1),n):
        Y[sum(y)].append(y)
    stat=Counter()
    for x in product(range(b+1),repeat=n):
        for y in Y[sum(x)]:
            if not dominated(x,y):continue
            stat["pares"]+=1
            for a in range(2*min(y),2*max(y)+1):
                for hard in (True,False):
                    run(tuple(2*v for v in x),tuple(2*v for v in y),a,hard,stat)
                    stat["ejecuciones"]+=1
    print("longitud",n,"máximo",b,sorted(stat.items()),flush=True)


def rational():
    R=Random(91913)
    stat=Counter()
    for _ in range(512):
        n=R.randint(2,18)
        t=R.randint(2,9)
        y=[R.randint(-1000,1000) for _ in range(n)]
        x=[0]*n
        for _ in range(t):
            R.shuffle(y)
            x=[v+w for v,w in zip(x,y)]
        y=[v*t for v in y]
        alpha=R.randint(min(y),max(y))
        for hard in (True,False):
            run(x,y,alpha,hard,stat)
    print("Promedios de permutaciones",512,sorted(stat.items()),flush=True)


if __name__=="__main__":
    for n,b in ((1,3),(2,6),(3,5),(4,4),(5,3),(6,2),(7,2)):
        exhaustive(n,b)
    rational()
