"""Revisión independiente de RRLX. Ejecutar sin -O."""
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, combinations_with_replacement, product, combinations
from random import Random

tests = Counter()


def pref(x):
    return list(accumulate(x, initial=0))


def top(x):
    return pref(sorted(x, reverse=True))


def maj(x, y):
    return len(x) == len(y) and sum(x) == sum(y) and all(
        a <= b for a, b in zip(top(x), top(y)))


def recortar(a, y):
    """Nivelar desde abajo o desde arriba por todas las cardinalidades."""
    if sum(a) > sum(y):
        tests['recorte_abajo'] += 1
        a = [-v for v in a]
        y = [-v for v in y]
        s = -1
    else:
        s = 1
        tests['recorte_arriba'] += 1
    n = len(a)
    h = min(Q(sum(y) - u, n-i) for i,u in enumerate(top(a)[:-1]))
    v = [max(h, e) for e in a]
    assert maj(v, y)
    assert all(u>=w for u,w in zip(v,a))
    return [s*u for u in v]


def casos_uno():
    for n in range(1, 6):
        lists = list(combinations_with_replacement(range(3), n))
        for b, x in product(lists, repeat=2):
            if not maj(b, x):
                continue
            for k in range(1, n+1):
                for a in set(combinations(b,k)):
                    for p in range(k+1):
                        s = k-p
                        y = x[:s] + x[n-p:]
                        z = recortar(a, y)
                        assert maj(z,y)
                        assert all((u-v)*(sum(y)-sum(a))>=0 for u,v in zip(z,a))
                        tests['uno'] += 1


def redondeo(z,y):
    """Valores activos ordenados con rangos originales y retenidos."""
    f = [(u,u,u,u) for u in sorted(y)]
    t = Q(max(y)+min(y), 2)
    out=[]
    for a in z:
        i=next(i for i,p in enumerate(f) if p[0]>=a)
        v, l, r, w=f.pop(i)
        if a==v:
            out.append(w)
            continue
        assert i
        u, l, _, m=f.pop(i-1)
        val=v+u-a
        alpha=max(l,min(t,r))
        for keep,emit in ((w,m),(m,w)):
            if l-alpha<=val-keep<=r-alpha:
                out.append(emit)
                f.insert(i-1,(val,l,r,keep))
                break
        else:
            raise AssertionError
    assert sorted(out)==sorted(y)
    assert all(2*abs(a-v)<=max(y)-min(y) for a,v in zip(pref(z),pref(out)))
    return out


def central(lists, b):
    assert all(maj(b,x) for x in lists)
    n=len(b)
    q=n//2
    d=max(max(x)-min(x) for x in lists)
    x,f,h=sorted(lists,key=lambda x: top(x)[q])
    u=top(f)
    v=pref(sorted(h))
    B=pref(b)
    W=[a-c for a,c in zip(u,v)]
    data=sorted(x,reverse=True)
    rot=data[q:]+data[:q]
    R=pref(rot)
    assert all(a>=t>=c and a>=w>=c for a,t,w,c in zip(u,R,B,v))
    if d==0 or W[q]<d:
        tests['angosta']+=1
        assert all(abs(a-w)<=W[q] for a,w in zip(R,B))
        return
    a=next(i for i in range(q+1) if W[i]>=d)-1
    c=max(i for i in range(q,n+1) if W[i]>=d)+1
    assert min(W[a+1:c])>=d
    assert max(W[:a+1]+W[c:])<d
    tests['ancha']+=1
    if a>0 or c<n:
        tests['fijados']+=1
    y=rot[a:c]
    assert sorted(y,reverse=True)==data[:c-q]+data[q+a:]
    z=recortar(b[a:c],y)
    e=[l-r for l,r in zip(pref(rot[:a]+z+rot[c:]),B)]
    assert max(map(abs,e))<d
    assert all((t-s)*(e[c]-e[a])>=0 for s,t in zip(e[a:c],e[a+1:c+1]))
    if abs(e[c]-e[a])>d:
        tests['salto_mayor']+=1
    out=rot[:a]+redondeo(z,y)+rot[c:]
    old=None
    while True:
        g=pref(out)
        assert all(2*abs(l-w)<=3*d for l,w in zip(g,B))
        deficit=sum(max(l-r,t-l,0) for l,r,t in zip(g,u,v))
        assert old is None or old>deficit
        if deficit==0:
            break
        old=deficit
        # Elegir el último intercambio reductor en el tramo intermedio.
        j=max(j for j in range(a+1,c)
              if g[j]>u[j] and out[j-1]>out[j] or g[j]<v[j] and out[j-1]<out[j])
        out[j-1],out[j]=out[j],out[j-1]
        tests['cambios']+=1
    assert sorted(out)==sorted(x)
    # APLEX2 impone estos extremos; verificar las comparaciones
    # necesarias y las cotas extremas del regreso de TELX.
    C=Q(3*d,2)
    low=[min(r,w+C) for r,w in zip(u,B)]
    high=[max(t,w-C) for t,w in zip(v,B)]
    assert all(lo>=t>=hi for lo,t,hi in zip(low,g,high))
    assert low[1]==max(f) and high[-2]==sum(h)-max(h)
    if max(f)>=max(h):
        assert all(l-r>=max(h) for l,r in zip(low[1:],high))
        tests['regresos']+=1


def casos_dos():
    rng=Random(1256)
    for n in (2,4,6,8,10,16,32,64):
        for _ in range(120):
            b=[rng.randrange(-15,16) for _ in range(n//2)]
            b=b+b[::-1]
            if rng.randrange(2): rng.shuffle(b)
            data=[]
            for _ in range(3):
                x=b[:]
                for _ in range(rng.randrange(1,n+1)):
                    i,j=rng.sample(range(n),2)
                    if x[i]<x[j]: i,j=j,i
                    delta=rng.randrange(30)
                    x[i]+=delta
                    x[j]-=delta
                data.append(x)
            central(data,b)
            tests['dos']+=1


def frontera():
    for delta in range(30):
        m=18*delta or 1
        d=2*delta
        for b in range(2*m,2*m+d+1):
            for u,v in product((-4*d,4*d),repeat=2):
                assert abs(u-v)<=m
                assert m+delta<=b+u-v<=3*m
                tests['tres']+=1


if __name__=='__main__':
    casos_uno()
    casos_dos()
    frontera()
    for k,v in sorted(tests.items()): print(k, v)
