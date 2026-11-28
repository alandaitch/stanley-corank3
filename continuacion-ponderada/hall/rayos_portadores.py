"""Construcción con varias rectas portadoras y control independiente del numerador."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def lineas_afines(puntos):
    lineas = {}
    for i, j in combinations(range(len(puntos)), 2):
        x, y = puntos[i]
        z, w = puntos[j]
        a, b = y-w, z-x
        c = -a*x-b*y
        g = gcd(gcd(abs(a), abs(b)), abs(c))
        signo = -1 if (a,b,c) < (0,0,0) else 1
        key = tuple(signo*u//g for u in (a,b,c))
        lineas.setdefault(key, set()).update((i,j))
    return list(map(frozenset, lineas.values()))


def escalera(tamanos):
    total = sum(tamanos)
    corte = 0
    celdas = set()
    for tamano in tamanos[:-1]:
        corte += tamano
        celdas.update(product(range(total-corte), range(corte)))
    return celdas


def distancia(E, U):
    ans = {}
    for x,y in sorted(E, key=sum, reverse=True):
        if (x,y) in U:
            ans[x,y] = 0
        else:
            hijos = [s for s in ((x+1,y),(x,y+1)) if s in E]
            assert hijos
            ans[x,y] = 1 + min(ans[s] for s in hijos)
    return ans


def histograma_exterior(L, p, pesos, rest=None):
    h = Counter()
    for l in L:
        if p in l:
            continue
        soporte = l if rest is None else l & rest
        if len(soporte) < 2:
            continue
        a = [pesos[i] for i in sorted(soporte)]
        total = sum(a)
        h.update(total-2-x-y for x,y in escalera(a))
    return h


def marcas_medio(L, p, M, m_ray, pesos):
    # Los ejemplos tienen núcleo en posición general respecto de p.
    # Sus líneas exteriores pueden ser largas. Se acepta una sola mayor que dos.
    E = escalera([len(g) for g in m_ray])
    largas = [l&M for l in L if p not in l and len(l&M)>=3]
    assert len(largas) <= 1
    q = len(largas[0]) if largas else 2
    U = {v for v in E if sum(v)>=q-2}
    assert Counter(distancia(E,U).values())==histograma_exterior(L,p,pesos,M)
    return E, U


def controla(L, p, G, M, pesos, m_ray, mostrar=False):
    assert all(pesos[x]==1 for x in M)
    ext = [l for l in L if p not in l]
    port = set().union(*(set(g) for g in G))
    assert all(len(l&port)<=1 or not l&M for l in ext)
    sec = [v for g in G for v in g]
    fichas = [max((len(l&M) for l in ext if v in l), default=0) for v in sec]
    for i,v in enumerate(sec):
        gap = pesos[sec[i+1]] if i+1<len(sec) else 1
        assert fichas[i]<=gap+1
    E0, U0 = marcas_medio(L,p,M,m_ray,pesos)
    total_port = sum(pesos[x] for x in port)
    U = {(x,y+total_port) for x,y in U0}
    y0 = 0
    for i, grupo in enumerate(G):
        siguientes = [z for otro in G[i+1:][::-1] for z in otro]
        for v in grupo:
            chicos = sorted(len(l&M) for l in ext if v in l and l&M)
            assert sum(chicos)==len(M)
            # Las próximas clases de cada recta deben formar un intervalo.
            anchos=[]
            k=0
            idx=sec.index(v)
            altura_sig=pesos[sec[idx+1]] if idx+1<len(sec) else 1
            while k < len(siguientes):
                z=siguientes[k]
                linea=next(l for l in ext if v in l and z in l)
                otros=set(siguientes)&linea
                bloque=siguientes[k:k+len(otros)]
                assert set(bloque)==otros
                assert sum(pesos[u] for u in bloque[1:])<=altura_sig
                anchos.append(sum(pesos[u] for u in bloque))
                k+=len(bloque)
            x0=0
            for anchura in chicos+anchos:
                x0 += anchura
                U.add((x0-1,y0+pesos[v]-1))
            y0 += pesos[v]
    E=escalera([sum(pesos[x] for x in g) for g in G]+[len(g) for g in m_ray])
    assert U<=E
    D=distancia(E,U)
    F=histograma_exterior(L,p,pesos)
    assert Counter(D.values())==F
    W=sum(pesos)-pesos[p]
    if mostrar:
        print('pesos',pesos,'longitudes exteriores por portadora',fichas)
        print('rayos',G,'rectas con cuatro exteriores o más',[sorted(l) for l in ext if len(l&M)>=4])
    # Contar por columnas y verificar cada coeficiente con la fórmula por flats.
    n=sum(pesos)
    h=Counter()
    for (x,y),dv in D.items():
        h.update(x+y+z for z in range(n-2-x-y-dv))
    numer=Counter({0:1})
    for l in L:
        numer[n-sum(pesos[v] for v in l)]-=1
    for v,a in enumerate(pesos):
        numer[n-a]+=sum(v in l for l in L)-1
    for j in range(n-2):
        assert h[j]-3*h[j-1]+3*h[j-2]-h[j-3]==numer[j]
    return len(E),sum(h.values())


def ejemplo_real():
    # p y nueve clases ponderadas sobre los ejes y la diagonal.
    base=[(0,0),(2,0),(11,0),(37,0),(0,3),(0,13),(0,47),(5,5),(19,19),(53,53)]
    cargadores=[[1,2,3],[4,5,6],[7,8,9]]
    puntos=base+[(1489,3217),(2976,6434),(4463,9651),(5950,12868),(7437,16085),
                 (1631,4260),(3260,8520),(1138,3380),(2276,6757),(1914,4622),(3809,9225)]
    L=lineas_afines(puntos);M=set(range(len(base),len(puntos)))
    resto=[l&M for l in L if 0 in l and l&M]
    w=[17,2,11,5,7,3,19,13,23,29]+[1]*len(M)
    print('coordenadas',puntos)
    print('plano racional',controla(L,0,cargadores,M,w,resto,True))
    entero=[(5*x,5*y) for x,y in puntos]
    entero[9]=(6,6)
    L2=lineas_afines(entero)
    resto2=[l&M for l in L2 if 0 in l and l&M]
    trans=[sorted(l) for l in L2 if 0 not in l and len(l&set(range(1,10)))>=3]
    assert trans==[[1,4,9]]
    print('variante con transversal ponderada',trans,controla(L2,0,cargadores,M,w,resto2))


def aleatorios():
    rng=Random(51);tot=Counter()
    for rep in range(250):
        r=rng.randrange(2,5)
        G=[];n=1;L=[]
        for i in range(r):
            k=rng.randrange(1,4)
            G.append(list(range(n,n+k)));n+=k
            L.append(frozenset([0]+G[-1]))
        M=set(range(n,n+rng.randrange(3,9)));n+=len(M)
        unit=[{x} for x in sorted(M)]
        L.extend(frozenset({0,x}) for x in sorted(M))
        w=[rng.randint(2,11)]+[rng.randrange(2,11) for i in range(1,min(M))]+[1]*len(M)
        seq=sum(G,[])
        libres=set(combinations(sorted(M),2))
        if rep%3==0:
            q=min(len(M),rng.randint(3,5));b=set(rng.sample(sorted(M),q))
            L.append(frozenset(b));libres-=set(combinations(sorted(b),2))
        for v in seq:
            pares=list(sorted(libres));rng.shuffle(pares);usados=set()
            for x,y in pares:
                if x not in usados and y not in usados and rng.random()<.4:
                    L.append(frozenset({v,x,y}));usados.update((x,y));libres.remove((x,y))
        faltan=set(combinations(range(n),2))
        for l in L:
            pares=set(combinations(sorted(l),2));assert pares<=faltan
            faltan-=pares
        L.extend(frozenset(k) for k in faltan)
        vol,mons=controla(L,0,G,M,w,unit)
        tot.update(dict(casos=1,celdas=vol,monomios=mons))
    print('espacios abstractos',dict(tot))


if __name__=='__main__':
    ejemplo_real()
    aleatorios()
