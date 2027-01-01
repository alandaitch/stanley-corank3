"""Contraste independiente por búsqueda de marcas a histograma fijo. Python 3."""
from itertools import product, combinations, accumulate
from functools import lru_cache
from collections import Counter


@lru_cache(None)
def particiones(k, m=1):
    if k == 0:
        return ((),)
    return tuple((i,)+r for i in range(m, k+1) for r in particiones(k-i, i))


def posibles(p, q, n):
    return len(q) >= len(p) and all(sum(max(0, a-len(y)) for a in x) <= sum(p)-n
                                    for x, y in ((p,q), (q,p)))


@lru_cache(None)
def opciones(p):
    if not p:
        return ((),)
    return tuple((p[i],)+q for i in reversed(range(len(p)))
                 if not i or p[i]!=p[i-1] for q in opciones(p[:i]+p[i+1:]))


@lru_cache(None)
def altos(c):
    K, e = sum(c), 0
    h = []
    for b in c:
        e += b
        h.extend([K-e]*b)
    return tuple(h)


def pasa(c, z):
    return all(a+1 >= b for a, b in zip(altos(c), altos(z)))


@lru_cache(None)
def adyacentes(c, z):
    return pasa(c,z) or pasa(z,c)


def torneo(opciones_pendientes, asignados, desempate):
    if not opciones_pendientes:
        return asignados
    if desempate:
        p = min(opciones_pendientes, key=lambda x:(len(opciones(x)), x[::-1]))
    else:
        p = min(opciones_pendientes, key=lambda x:(len(opciones_pendientes[x]), len(x), x))
    for c in opciones_pendientes[p]:
        nuevos = {}
        for q in opciones_pendientes:
            if p == q:
                continue
            nuevos[q] = [z for z in opciones_pendientes[q] if adyacentes(c,z)]
            if not nuevos[q]:
                break
        else:
            r = torneo(nuevos, asignados+[(p,c)], desempate)
            if r is not None:
                return r


@lru_cache(None)
def linea(t):
    # (1-X)^2 T=(longitud-1)-suma X^peso+X^masa.
    return tuple((len(t)-1)*(j+1)-sum(max(0,j+1-x) for x in t)
                 +max(0, j+1-sum(t)) for j in range(9))


def hist(p, minimo):
    usados = set()
    for rayos in product(*(particiones(k) for k in p)):
        n = sum(map(len, rayos))
        if n < minimo:
            continue
        pares = Counter()
        otras = set()
        for i in range(2, len(rayos)+1):
            for indices in combinations(rayos, i):
                for t in product(*indices):
                    t = tuple(sorted(t))
                    if i == 2:
                        pares[t] += 1
                    else:
                        otras.add(t)
        cambios = {}
        for t in otras:
            consumo = Counter(combinations(t, 2))
            alter = tuple(linea(t)[i]-sum(w*linea(c)[i] for c,w in consumo.items())
                          for i in range(9))
            cambios[t] = consumo, alter
        tipos = sorted(otras, key=lambda a:(len(a),a), reverse=True)
        def probar(desde, max_l, libre, v):
            usados.add(v)
            for i in range(desde, len(tipos)):
                t = tipos[i]
                if len(t) > max_l:
                    continue
                gasto, delta = cambios[t]
                if all(gasto[x] <= libre[x] for x in gasto):
                    probar(i, min(max_l,n+1-len(t)), libre-gasto, tuple(a+b for a,b in zip(v,delta)))
        inicio = tuple(sum(w*linea(c)[i] for c,w in pares.items()) for i in range(9))
        probar(0, n, pares, inicio)
    return usados


def buscar(c, objetivo):
    # Columnas de derecha a izquierda y de arriba abajo en cada columna.
    h = altos(c)
    casillas = [(x,y) for x in reversed(range(sum(c)))
                for y in reversed(range(h[x]))]
    assert len(casillas) == sum(objetivo)
    @lru_cache(None)
    def completar(i, bordes, faltan):
        if i == len(casillas):
            return ()
        x, y = casillas[i]
        techo = bordes[y+1] if y+1 < h[x] else 20
        natural = min(bordes[y], techo)+1
        for z in (natural, 0):
            if z >= len(faltan) or faltan[z] <= 0:
                continue
            sig = bordes[:y]+(z,)+bordes[y+1:]
            resto = faltan[:z]+(faltan[z]-1,)+faltan[z+1:]
            fin = completar(i+1, sig, resto)
            if fin is not None:
                return (z,)+fin
    resultado = completar(0, (20,)*max(h), objetivo)
    completar.cache_clear()
    if resultado is None:
        return False
    marcas = [(x,y) for (x,y),z in zip(casillas, resultado) if z == 0]
    edades = Counter(min(i+j-x-y for i,j in marcas if i >= x and j >= y)
                     for x,y in casillas)
    assert tuple(edades[j] for j in range(9)) == objetivo
    return True


def control(K,n,desempate):
    P = particiones(K)
    tests = {}
    usados = set()
    incidencias = 0
    for p in P:
        requeridas = {p} | {q for q in P if posibles(p,q,n)}
        dom = {t:opciones(t) for t in sorted(requeridas)}
        if desempate:
            for t in dom:
                dom[t] = sorted(dom[t],key=lambda v:sum(2**r for r in accumulate(v)))
        asignacion = torneo(dom, [], desempate)
        assert asignacion and {t for t,_ in asignacion} == requeridas
        incidencias += len(asignacion)
        camino = []
        for t,c in asignacion:
            assert tuple(sorted(c)) == t
            for anterior in camino:
                assert pasa(c,anterior) or pasa(anterior,c)
            camino.insert(next((i for i,v in enumerate(camino) if pasa(c,v)),len(camino)),c)
            if c not in usados:
                if t not in tests:
                    tests[t] = hist(t,n)
                for objetivo in tests[t]:
                    assert buscar(c, objetivo), (c,objetivo)
                usados.add(c)
        assert all(pasa(a,b) for a,b in zip(camino,camino[1:]))
    print(K,n,len(P),incidencias,len(usados),sum(map(len,tests.values())),
          sum(len(tests[tuple(sorted(c))]) for c in usados), flush=True)


if __name__ == '__main__':
    print("K, mínimo, familias, perfiles con repetición, tableros, histogramas por perfil y por tablero")
    for K, n in ((6,6),(7,6),(8,6),(9,8),(10,10)):
        control(K,n,False)
    print("Con los criterios de desempate comunicados por el autor")
    for K, n in ((6,6),(7,6),(8,6),(9,8),(10,10)):
        control(K,n,True)
