"""Enlaces del §3 e inversión del §4. Control finito en Python 3.12."""
from collections import Counter, deque
from math import gcd
from random import Random


def enlaces(q, p, t):
    if 2*p == q:
        yield t, 1, 0
    elif 2*p < q:
        t = p+(t-p) % q
        if t <= 5*p:
            yield t, p, 0 if t <= 3*p else p
        else:
            r = min(t-2*p, q-p)
            assert 2*p <= r <= q-p and 2*p <= t-r <= 3*p
            yield t, r, p
            yield t-3*p, r-p, 0
    else:
        t = 1+(t-1) % q
        if 2 <= t <= p+1:
            yield t, 1, 0
        elif t == 1 and q-p == 1:
            yield t, 1, p
        else:
            r = -1 if t == 1 else t-p
            yield t, r, 0
            yield t-3, r-1, 0


def paso(q, pesos, fases, i, tipo):
    # Los anchos están divididos por D. Se exige el contacto real.
    a, b = fases[i:i+2]
    Y = pesos[i+1]
    r = (a-b-tipo*Y) % q
    if i+2 < len(pesos) and r:
        h = 1+(fases[i+2]-b-1) % q
        assert Y+(r-Y) % q <= pesos[i+2]+h
    nuevas = list(fases)
    nuevas[i:i+2] = [(a-r) % q, (b+r) % q]
    return tuple(nuevas), r


def ruta(q, pesos, fases, comienzo, meta):
    # Búsqueda de un camino reversible en la pareja o terna final.
    cola = deque([(fases, [])])
    vistos = {fases}
    while cola:
        f, camino = cola.popleft()
        if meta(f):
            return camino
        for i in range(comienzo, 4):
            for tipo in (0, 1):
                try:
                    g, r = paso(q, pesos, f, i, tipo)
                    if g in vistos:
                        continue
                    origen, s = paso(q, pesos, g, i, tipo)
                except AssertionError:
                    continue
                assert origen == f and (r+s) % q == 0
                vistos.add(g)
                cola.append((g, camino+[(i, tipo)]))
    raise AssertionError("No se encontró camino reversible")


def circuito(q, pesos, montos):
    fases = (0,)*5
    libro = Counter()
    pasos = []

    def hacer(i, tipo):
        nonlocal fases
        fases, r = paso(q, pesos, fases, i, tipo)
        pasos.append((i, tipo))
        if r:
            libro[i, r] -= 1
            libro[i+1, r] += 1
        return r

    def ajustar(j, meta):
        camino = ruta(q, pesos, fases, j, meta)
        for i, tipo in camino:
            hacer(i, tipo)
        assert meta(fases)
        return camino

    def cuatro(b, d):
        r = (fases[1]-b) % q
        v = (fases[1]-r) % q
        ajustar(2, lambda f: f[2] == f[3] == v)
        assert hacer(1, 0) == r
        ajustar(2, lambda f: f[2] == f[3] == d)
        assert fases[1] == b

    for r in montos:
        b = (fases[0]-r) % q
        cuatro(b, b)
        assert hacer(0, 0) == r
    cuatro(0, 0)
    assert fases == (0,)*5
    ida = list(pasos)
    registro = libro.copy()
    for i, tipo in reversed(ida):
        if i >= 2:
            hacer(i, tipo)
        else:
            v = fases[i+1]
            aux = ajustar(i+2, lambda f: f[i+2] == v)
            hacer(i, tipo)
            for j, k in reversed(aux):
                hacer(j, k)
    assert fases == (0,)*5
    # El regreso deja solo pares simétricos, dobles si r = -r.
    for i in range(5):
        for r in range(1, q):
            assert libro[i, r] == libro[i, q-r]
            if 2*r == q:
                assert libro[i, r] % 2 == 0
    return len(pasos), registro


def tres(q, pesos, r, repeticiones):
    # Se ignora la primera columna. Las cuatro finales son X,Y,V,U.
    f = (0,)*5
    libro = Counter()

    def avanzar(i, tipo):
        nonlocal f
        f, s = paso(q, pesos, f, i, tipo)
        if s:
            libro[i, s] -= 1
            libro[i+1, s] += 1

    preparar = ruta(q, pesos, f, 2, lambda g: g[2] == g[3] == (-r) % q)
    for j in preparar:
        avanzar(*j)
    base = f
    for _ in range(repeticiones):
        avanzar(1, 0)
        aux = ruta(q, pesos, f, 3, lambda g: g[3] == 0)
        for j in aux:
            avanzar(*j)
        avanzar(1, 0)
        for j in reversed(aux):
            avanzar(*j)
        assert f == base
    for j in reversed(preparar):
        avanzar(*j)
    assert f == (0,)*5
    for i in range(1, 5):
        for s in range(1, q):
            assert libro[i, s] == libro[i, q-s]
            if 2*s == q:
                assert libro[i, s] % 2 == 0
    return libro


def ensayar_tres():
    cantidad = 0
    for q in range(2, 14):
        for p in range(1, q):
            if gcd(p, q) > 1:
                continue
            for x in (2*q, 2*q+q//2):
                w = (0, q+p, x, 3*q+p, 4*q-1)
                inv = (0, x, q+p, 3*q+p, 4*q-1)
                orbitas = range(1, q//2+1)
                cargo = Counter()
                for r in orbitas:
                    b = tres(q, w, r, 0)
                    for s in orbitas:
                        cargo[s] -= b[2, s]//(1+(2*s == q))
                for elegido in orbitas:
                    saldo = Counter()
                    for r in orbitas:
                        b = tres(q, w, r, cargo[r]+(r == elegido))
                        for s in range(1, q):
                            saldo[s] += b[2, s]
                    assert saldo == Counter([elegido, q-elegido])
                    b = tres(q, inv, elegido, 1)
                    for s in range(1, q):
                        assert saldo[s]+b[1, s] == 0
                    cantidad += 1
    print("Correcciones en columnas no distinguidas", cantidad)


def main():
    n = dobles = 0
    for q in range(2, 161):
        for p in range(1, q):
            if gcd(q, p) != 1:
                continue
            for t in range(q):
                l = list(enlaces(q, p, t))
                d = p if 2*p < q else 1
                if len(l) == 1:
                    assert l[0][1] == d
                else:
                    assert l[0][1]-l[1][1] == d
                    dobles += 1
                for u, r, tau in l:
                    assert q-(u-2*tau-2*r) % q >= (r-p) % q
                    assert q-(u-2*tau-r) % q >= (-r-p) % q
                    n += 1
    print("Enlaces individuales, conexiones dobles", n, dobles)
    rng = Random(20261231)
    recorridos = acciones = 0
    for q in range(2, 17):
        opciones = [x for x in range(q+1, 3*q) if gcd(x, q) == 1]
        for _ in range(12):
            w = sorted(rng.choices(opciones, k=4))
            m = [rng.randrange(1, q) for _ in range(5)]
            if sum(m) % q:
                m.append(-sum(m) % q)
            a, b = rng.choices(opciones, k=2)
            k, f = circuito(q, [a]+w, m)
            j, g = circuito(q, [b]+w, m)
            assert k == j and f == g
            assert Counter({r: -f[0, r] for r in range(1, q)}) == Counter(m)
            recorridos += 2
            acciones += k+j
    print("Recorridos completos con regreso, operaciones", recorridos, acciones)


if __name__ == "__main__":
    main()
    ensayar_tres()
