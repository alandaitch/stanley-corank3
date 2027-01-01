"""Prueba independiente por máscaras en dos grados consecutivos."""
from itertools import product


def capa(d):
    return [(a,b,d-a-b) for b in range(d+1) for a in range(d-b+1)]


def piezas(mask):
    while mask:
        x = mask & -mask
        yield x
        mask -= x


def subconjuntos(mask):
    m = mask
    while m:
        yield m
        m = (m-1) & mask
    yield 0


def union(items):
    r = 0
    for i in items:
        r |= i
    return r


def control(d,restriccion):
    A = {1<<i:a for i,a in enumerate(capa(d))}
    B = {1<<i:b for i,b in enumerate(capa(d+1))}
    X, Y = sum(A), sum(B)
    inc = {}
    pre = {v:0 for v in B}
    colores = range(3)
    for u,(a,b,c) in A.items():
        for i in colores:
            w = (a+(i==0),b+(i==1),c+(i==2))
            v = next(x for x in B if B[x]==w)
            inc[u,i] = v
            pre[v] |= u
    cono = {(t,i):sum(u for u in A if all(A[u][j] <= A[t][j]
                        for j in colores if j!=i)) for t in A for i in colores}
    pared = {k:sum(inc[u,k[1]] for u in piezas(cono[k])) for k in cono}
    sombra = {v:union(pre[w] for w in piezas(v)) for v in range(Y+1)}
    hasta_dos = [0,0,0]
    compatibles = capas = largos = cortos = 0

    for T in range(X+1):
        top = tuple(piezas(T))
        ini = {t:{i for i in colores if not restriccion or
                  i != (A[t][0]+2*A[t][1]) % 3} for t in top}
        def asignar(D):
            """Pintado por herencia y los dos cierres."""
            H = {t:{i for i in D[t] if all(i in D[u] for u in top if u & cono[t,i])}
                 for t in top}
            if not all(H.values()):
                return None
            azules = union(cono[t,2] for t in top if H[t]=={2})
            rojos = [t for t in top if not t & azules and 1 not in H[t]]
            f = {}
            for u in top:
                if u & azules:
                    f[u] = 2
                elif any(A[u][0]>=A[t][0] and A[u][1]<=A[t][1] for t in rojos):
                    f[u] = 0
                else:
                    f[u] = 1
            for u,i in f.items():
                assert i in D[u] and all(f[t]==i for t in top if t & cono[u,i])
            return f

        validos = set()
        for vec in product(*(ini[t] for t in top)):
            f = dict(zip(top,vec))
            # Definición con desigualdades, sin depender de las máscaras de conos.
            if any(i!=j and all(A[u][k]<=A[t][k] for k in colores if k!=i)
                    for t,i in f.items() for u,j in f.items()):
                continue
            marcas = sum(inc[t,i] for t,i in f.items())
            extra = sum(v for v in B if not any(B[v][i]>A[t][i] and
                    all(B[v][j]<=A[t][j] for j in colores if j!=i)
                    for t,i in f.items()))
            validos.update(marcas|e for e in subconjuntos(extra))
        compatibles += len(validos)
        assert bool(validos) == (asignar(ini) is not None)
        firmas = {(t,i):sum(inc[u,i] for u in piezas(cono[t,i]&T))
                 for t in top for i in ini[t]}
        for v in range(Y+1):
            D = {t:{i for i in ini[t] if v&pared[t,i]==firmas[t,i]} for t in top}
            assert (v in validos) == (all(D.values()) and asignar(D) is not None)
        datos = {w:set() for w in range(X+1)}
        for v in validos:
            datos[sombra[v]].add(v.bit_count())
        for L in subconjuntos(X ^ T):
            k = L.bit_count()
            capas += 1
            objetivo = T|L
            U = sum(v for v in B if pre[v]&objetivo==pre[v])
            W = sum(v for v in piezas(U) if pre[v]&L)
            U0 = U ^ W
            assert W.bit_count() <= 3*k
            principal, rapido = set(), set()
            for usadas in subconjuntos(W):
                if sombra[usadas]&L != L:
                    continue
                libres = U0 | usadas
                listas = {t:{i for i in ini[t] if inc[t,i]&libres} for t in top}
                cortas = {t:{i for i in listas[t] if not
                           any(inc[l,i]&usadas for l in piezas(L&cono[t,i]))}
                           for t in top}
                if asignar(cortas) is not None:
                    rapido.update(range(objetivo.bit_count(),libres.bit_count()+1))
                opciones = []
                for w in piezas(usadas):
                    opciones.append([None] + [(t,i) for t in top for i in ini[t]
                                                if inc[t,i]==w])
                for ops in product(*opciones):
                    extra = sum(w for w,o in zip(piezas(usadas),ops) if o is None)
                    D = {t:{i for i in listas[t] if not extra&pared[t,i]} for t in top}
                    for o in ops:
                        if o is not None:
                            D[o[0]].intersection_update([o[1]])
                    if all(D.values()) and asignar(D) is not None:
                        principal.update(range(len(top)+extra.bit_count(),
                                               libres.bit_count()+1))
            assert principal == datos[objetivo]
            assert rapido == {s for s in principal if s>=len(top)+k}
            if k<=2:
                hasta_dos[0] += 1
                hasta_dos[1] += len(principal)
                hasta_dos[2] += len(rapido)
            largos += len(principal)
            cortos += len(rapido)
    print(d, "restringidas" if restriccion else "libres", compatibles,
          capas, largos, cortos, hasta_dos)


if __name__=="__main__":
    print("grado listas pares_aceptados capas_consultadas general reducido [capa,general,reducido con k<=2]")
    for d in range(3):
        for modo in (False,True):
            control(d,modo)
