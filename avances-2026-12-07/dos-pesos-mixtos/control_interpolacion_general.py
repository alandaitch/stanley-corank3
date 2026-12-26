"""Comprobación independiente del criterio por enumeración de estados."""
from itertools import product
from collections import Counter


def estados(n):
    v=[(0,)]
    for i in range(n-1):
        v=[a+(a[-1]+d,) for a in v for d in (0,1)]
    return v


def conteo(d,m,h):
    menores=Counter(x for x in d if 0<x<m*h)
    W=sum(sorted(menores.values(),reverse=True)[:m+h-2])
    return W


def histograma(d,h):
    return tuple(d.count(k) for k in range(h+1))


def candidatos(d,m,h):
    W=conteo(d,m,h)
    def paso(k,disponibles,masa,c):
        if disponibles<0 or masa<k*disponibles or masa>h*disponibles:
            return
        if k==h:
            yield c+(disponibles,)
            return
        for b in range(W if k else 0,disponibles+1):
            yield from paso(k+1,disponibles-b,masa-k*b,c+(b,))
    yield from paso(0,m*len(d),sum(d),())


def factible(d,m,c):
    h=len(c)-1
    return max(d)<=m*h and all(
        sum(c[j]*(j-k) for j in range(k+1,h+1))>=sum(max(0,x-k*m) for x in d)
        for k in range(1,h))


def revisar(n,h,width):
    E=estados(n)
    pasos={}
    for A in E:
        vecinos=[]
        for B in E:
            d=tuple(y-x for x,y in zip(A,B))
            if min(d)>=0 and max(d)<=h:
                vecinos.append((B,histograma(d,h)))
        pasos[A]=vecinos
    contador=Counter()
    for A in E:
        todas={A:{(0,)*(h+1)}}
        for m in range(1,width+1):
            prox={}
            for B,hists in todas.items():
                for C,c in pasos[B]:
                    salida=prox.setdefault(C,set())
                    for u in hists:
                        salida.add(tuple(i+j for i,j in zip(c,u)))
            todas=prox
            for B in E:
                d=tuple(y-x for x,y in zip(A,B))
                if min(d)<0:continue
                reales=todas.get(B,set())
                for c in reales:
                    assert factible(d,m,c)
                contador['tablas']+=len(reales)
                for c in candidatos(d,m,h):
                    ok=factible(d,m,c)
                    assert ok==(c in reales)
                    contador['viables' if ok else 'rechazados']+=1
                    if h>=2 and ok and min(c[1:h])<sum(0<x<m*h for x in d):
                        contador['cota fina']+=1
    return contador


if __name__=='__main__':
    assert __debug__
    total=Counter()
    for h in range(1,7):
        c=Counter()
        for n in range(1,8):
            c.update(revisar(n,h,4))
        print('altura',h,dict(c),flush=True)
        total.update(c)
    print('total',dict(total))


def escalera(m,h):
    # Estado inicial nulo y final con todos los saltos.
    d=list(range(1+m*h))
    pasos=[[] for _ in d]
    for v in product(range(h+1),repeat=m):
        pasos[sum(v)].append(v)
    vistos={(0,)*m:{(m,)+(0,)*h}}
    for capa in pasos[1:]:
        nuevos={}
        for v in capa:
            c=histograma(v,h)
            hist=nuevos.setdefault(v,set())
            for extra in product((0,1),repeat=m-1):
                sub=(0,)+extra+(1,)
                previo=tuple(x+sub[i]-sub[i+1] for i,x in enumerate(v))
                for anterior in vistos.get(previo,()):
                    hist.add(tuple(x+y for x,y in zip(c,anterior)))
        vistos=nuevos
    alcanzados=vistos[(h,)*m]
    total=0
    for c in candidatos(d,m,h):
        apto=factible(d,m,c)
        assert apto==(c in alcanzados)
        total+=int(apto)
    print('escalera',m,h,'realizados',len(alcanzados),'por criterio',total)


if __name__=='__main__':
    for h in (4,5):
        escalera(3,h)
