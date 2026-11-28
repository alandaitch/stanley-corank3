"""Contrasta la vida, el presupuesto y las ramas asintóticas en espacios de incidencias."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from math import comb, isqrt
from random import Random


def comprobar(a, W, rayos, exteriores, st):
    # Las rectas omitidas son pares ordinarios. Verificamos unicidad de incidencias grandes.
    puntos = set(range(W))
    vistos = set()
    for linea in rayos:
        assert len(linea) >= 2 and vistos.isdisjoint(linea)
        vistos.update(linea)
    assert puntos >= vistos
    grupos = list(map(len, rayos)) + [1] * (W - len(vistos))
    for i, linea in enumerate(exteriores):
        assert puntos >= linea and len(linea) >= 3
        assert all(len(linea & otra) <= 1 for otra in rayos)
        assert all(len(linea & otra) <= 1 for otra in exteriores[:i])
    h = Counter(map(len, exteriores))
    h[2] += comb(W, 2) - sum(comb(v, 2) for v in grupos) - sum(comb(v, 2) for v in map(len, exteriores))
    assert h[2] >= 0
    if not h[2]:
        del h[2]
    e = h.total()
    if e < W+2:
        st['por_grados'] += 1
        return
    hg = Counter(grupos)
    m = h + Counter({a+v: f for v, f in hg.items()})
    K = max(m)
    m[K] -= 1
    m += Counter()
    J = max(m)-2
    k = W+a-K
    G = max(grupos)
    H = max(h)
    assert e >= k+J+4-a
    if J >= a-1:
        assert e >= (J+2-a)**2
    st['grandes'] += W >= 256*a*a
    st['W_máximo'] = max(W, st['W_máximo'])
    if k < 11*a:
        if W < 256*a*a:
            return
        if K == H:
            st['exterior_dominante'] += 1
            rec = sorted(h.elements(), reverse=True)[:2]
            j = max(0, rec[1]-2)
            assert j <= W-K-1 and K >= W-K+2*j
        else:
            st['rayo_dominante'] += 1
            S = sorted(grupos, reverse=True)[1]-1
            assert 2*G >= (H-1)*(2*S+H)
        return
    if J >= k:
        B = sorted(grupos, reverse=True)[1]
        u = k-B
        assert B >= 10*a and 0 <= u <= a-2 and H <= u+2
        margen = e+sum(comb(v, 2) for v in grupos)-comb(G, 2)-k*(B-1)
        barrera = k//2+comb(u, 2)+u
        assert margen >= barrera and G-B+1 >= 1
        st['dos_rayos'] += 1
        return
    D = [0]+[sum(n*max(0,L-i-1) for L,n in m.items())-(len(grupos)-1)*max(a-i-1,0)
             for i in range(1,J+1)]
    assert all(x>=y for x,y in zip(D[1:],D[2:]))
    q1 = sum(v>=k for v in D[1:])
    st['vida_larga'] += 1
    st['J_largo'] += J>=10*a
    for i in range(2, min(a,J+1)):
        z = sum(n for L,n in h.items() if L>=i+1)
        S = sum(n*max(0,L-i-1) for L,n in h.items())
        assert D[i]==k+S and D[i-1]-D[i]==z
        if z:
            assert q1<=z+a-2
            limite=(k+comb(z,2)-i*z if K==a+G else K+k-a-1-i*z+comb(z-1,2))
            assert S<=limite
        st['excesos_antiguos'] += S>z+(i+1)*comb(z,2)
    # Poda y ofertas. Contamos toda submáxima previa para cada posición por separado.
    f = list(range(1,k))+[k]*K
    vivo = D[1:]
    gastadas = [0]*(J+1)
    T = 0
    while vivo:
        while vivo and not vivo[-1]:
            vivo.pop()
        if not vivo:
            break
        s = len(vivo)
        assert len(f)>s
        if vivo != D[1:]:
            for i in range(2,s+1):
                assert vivo[i-2]>vivo[i-1] and gastadas[i]<D[i-1]-D[i]
        top=min(k,f[-1-s]+s)
        ofertas=[min(k,f[-1-s]+s-i) for i in range(1,s+1)]
        q=next((i for i in range(s) if ofertas[i]>vivo[i]),s)
        T+=bool(q and top>ofertas[0])
        if q:
            del f[-1-q:]
        for i in range(q,s):
            for _ in range(1+(i==0)):
                lugar=bisect_left(f,vivo[i])
                assert lugar<len(f)
                f.pop(lugar)
        for i in range(1,q+1):
            gastadas[i]+=(ofertas[i-1]<k)
        vivo=[x-y for x,y in zip(vivo[:q],ofertas)]
    delta=sum(n for L,n in h.items() if L>=3)
    assert 2*T<=k and 3*T<=k+1+isqrt(delta)
    if W>=256*a*a:
        assert e>=T+comb(J,2)
    st['rondas_contadas']+=T


def main():
    st=Counter()
    rng=Random(20261128)
    for a in (4,5,7,10):
        for grande in (False,True):
            W=(256*a*a if grande else 45*a)+rng.randrange(8)
            for z in (1,3,5,8):
                H=(11*a if z<3 else min(5*a,W//(z+2)))
                lines=[set(range(i*H,(i+1)*H)) for i in range(z)]
                rays=[{i*H+j for i in range(z)} for j in range(min(4,H))] if z>=2 else []
                nxt=z*H
                for rayprincipal in (False,True):
                    r=rays.copy()
                    if rayprincipal:
                        r.append(set(range(nxt,nxt+H)))
                    comprobar(a,W,r,lines,st)
        # Un rayo / una exterior dominantes, más una pareja de rayos muy grandes.
        W=256*a*a
        comprobar(a,W,[set(range(W-7))],[{0,W-1,W-2}],st)
        comprobar(a,W,[{0,W-1,W-2}],[set(range(W-6)),{0,W-3,W-4}],st)
        g=W//2-1
        comprobar(a,W,[set(range(g)),set(range(g,2*g))],[{0,g,W-1}],st)
    for p in (7,11,13):
        pts=[(x,y) for x in range(p) for y in range(p) if x or y]
        filas=[{i for i,(x,y) in enumerate(pts) if y==(m*x+t)%p}
               for m in range(p) for t in range(p)]
        filas += [{i for i,(x,y) in enumerate(pts) if x==t} for t in range(p)]
        gs=[f for f in filas if len(f)==p-1]
        ls=[f for f in filas if len(f)==p]
        for a in (4,5,7):
            comprobar(a,len(pts),gs,ls,st)
            comprobar(a,len(pts),gs,ls[1:],st)
    print(dict(st))


if __name__=='__main__':
    main()
