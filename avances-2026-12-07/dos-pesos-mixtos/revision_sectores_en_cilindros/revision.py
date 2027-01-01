"""Comprobaciones de SCINX1–2. Python 3.10 con aserciones."""
from collections import Counter, defaultdict
from itertools import product

C = Counter()
axis = range(3)
core = tuple(product(range(2),repeat=3))


def sub(v,i,k):
    return v[:i]+(k,)+v[i+1:]


def ideales(d):
    V = tuple(product(range(2),repeat=d))
    for u in product(range(2),repeat=len(V)):
        F = {v for v,b in zip(V,u) if b}
        if all(sub(v,i,0) in F for v in F for i in range(d)):
            yield F


def cono(v,i,w):
    return all(a<=b if i==j else a>=b for j,(a,b) in enumerate(zip(v,w)))


def pertenece(U,v,i):
    return v[:i]+v[i+1:] in U[i]


def generador(U):
    # Fuera del cubo de coordenadas 0,1 hay un único color posible en C.
    opciones = {v:tuple(i for i in axis if pertenece(U,v,i)) for v in core}
    V = {v:I for v,I in opciones.items() if I}
    inclusiones = {(v,i):[w for w in V if cono(v,i,w)] for v in V for i in V[v]}
    mapas = []
    for s in product(*V.values()):
        col = dict(zip(V,s))
        if all(col[w]==i for v,i in col.items() for w in inclusiones[v,i]):
            mapas.append(col)
    assert mapas
    C['particiones'] += len(mapas)
    for z in axis:
        x,y = [i for i in axis if i!=z]
        ext = sorted(v for v in V if z not in V[v])
        firmas = defaultdict(list)
        for f in mapas:
            firmas[tuple(f[v] for v in ext)].append(f)
        canon = []
        for v in ext:
            a,b = (sum(pertenece(U,sub(v,z,j),i) for j in range(2)) for i in (x,y))
            canon.append(x if a>b else y)
        assert tuple(canon) in firmas
        for sigma,L in firmas.items():
            zonas = {w:i for v,i in zip(ext,sigma) for w in inclusiones[v,i]}
            g = {v:zonas.get(v,z) for v in V}
            assert g in L
            assert all(g[v]==z for f in L for v in V if f[v]==z)
            C['máximos con exterior fijado'] += 1
    return set(V),{v for v in V if len(V[v])>=2},mapas


def hilbert(E):
    return Counter(map(sum,E))


def maximales(E):
    return {v for v in E if all(sub(v,i,v[i]+1) not in E for i in axis)}


def aplicar(U,GD):
    V,X,L = generador(U)
    rayos = [(v,i) for v in core for i in axis if v[i]==0 and pertenece(U,v,i)]
    # (1-t)H_C mediante núcleo y colas disjuntas.
    H = hilbert(V)
    H.subtract(sum(v)+1 for v in V)
    H.update(sum(v)+2 for v,i in rayos)
    R = V|{sub(v,i,2) for v,i in rayos}
    cola = {sub(v,i,k):i for v,i in rayos for k in range(2,6)}
    iniciales = []
    for G in GD:
        if not X<=G<=V:
            continue
        alturas = [(v,i,sum(sub(v,i,k) in G for k in (0,1))) for v,i in rayos]
        chain = [{sub(v,i,k) for v,i,h in alturas for k in range(h+j)} for j in range(4)]
        assert chain[0]==G
        M = [maximales(Y) for Y in chain]
        d = max(map(sum,G),default=-1)
        puro = bool(G) and max((k for k in H if H[k]),default=-1)==d+1
        puro &= all({sum(v) for v in B}=={d+j} for j,B in enumerate(M))
        iniciales.append((chain,M,puro))
    C['ideales iniciales'] += len(iniciales)
    for s in L:
        col = s|cola
        tr = {v:sub(v,i,v[i]+1) for v,i in col.items()}
        assert len(set(tr.values()))==len(tr)
        A = R-set(tr.values())
        assert hilbert(A)==H
        for chain,M,puro in iniciales:
            for j in range(3):
                T = {tr[v] for v in chain[j]}
                assert not A&T and A|T==chain[j+1]
                C['descomposiciones'] += 1
                if not puro:
                    continue
                P = {tr[v] for v in M[j]}
                assert P<=M[j+1]
                assert all(col[v]==col[tr[v]] for v in M[j])
                B = M[j+1]-P
                assert B<=A and (not j or not B)
                for v in M[j]:
                    i = col[v]
                    assert all(col[w]==i for w in M[j] if cono(v,i,w))
                    assert all(not cono(tr[v],i,w) for w in B)
                C['pasos puros'] += 1


def ejemplo():
    U = ({(0,0),(1,0)},{(0,0),(0,1)},{(0,0),(1,0)})
    G = {v for v in core if sum(v)<=1}
    V = {v for v in core if sum(pertenece(U,v,i) for i in axis)>=2}
    assert G==V
    w = (1,1,1)
    for i in axis:
        assert any(cono(w,i,v) and not pertenece(U,v,i)
                   and any(pertenece(U,v,k) for k in axis) for v in core)
    for f in range(1,11):
        T = G.copy()
        for i in axis:
            for v in core:
                if v[i] or not pertenece(U,v,i):
                    continue
                h = sum(sub(v,i,k) in G for k in (0,1))
                T.update(sub(v,i,k) for k in range(h,h+f))
        P = {(f+1,0,0),(f,1,0)}
        assert maximales(T)=={v[j:]+v[:j] for v in P for j in axis}
        H = Counter({f:1,f+1:3})
        H.update(k+d for k in range(f) for d in range(3) for _ in range(d+1))
        assert H==hilbert(T)
        C['pesos del ejemplo'] += 1


if __name__=='__main__':
    GD = list(ideales(3))
    assert len(GD)==20
    for U in product(ideales(2),repeat=3):
        aplicar(U,GD)
        C['ternas de cilindros'] += 1
    ejemplo()
    for k in sorted(C):
        print(k,C[k])
