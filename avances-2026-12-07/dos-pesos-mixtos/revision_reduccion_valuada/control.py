"""Verifique el espectro mediante eliminación entera sobre los racionales."""
from itertools import combinations, product
from math import gcd
from random import Random


def admisible(g):
    for i, a in enumerate(g):
        for b in g[i+1:]:
            a -= b
            if not a:
                break
            if a < 0:
                return False
    return True


def repartos(g):
    # El segundo grado queda siempre en X por simetría.
    for bits in product((0, 1), repeat=len(g)-2):
        x = (1,) + tuple(i for i, b in enumerate(bits, 2) if b)
        z = tuple(i for i, b in enumerate(bits, 2) if not b)
        yield x, z


def cabe(g, e, x, z):
    for v, lista in ((e, x), (g[0]-e, z)):
        a = (v,) if v else ()
        if not admisible(a + tuple(g[i] for i in lista)):
            return False
    return True


def prod(fs):
    p = {0: 1}
    for f in fs:
        h = {}
        for i, a in f.items():
            for j, b in p.items():
                h[i+j] = h.get(i+j, 0) + a*b
        p = h
    return p


def cadena(g, inds, e, permutar):
    lista = [(i, g[i]) for i in inds][::-1]
    if e:
        lista.append((0, e))
    p, salida = {}, {}
    for i, b in lista:
        # Construya con constantes positivas distintas, también en la cola.
        s = b
        factores = []
        for j, h in reversed(list(p.items())):
            if not s:
                break
            s -= g[j]
            assert s >= 0
            factores.append(h)
        r = prod(factores+[{s: 1}])
        r[0] = r.get(0, 0) + 2*i + 1
        p[i] = r
        salida[i] = {(b-j if permutar else j): a << (b-j) for j, a in r.items()}
    return salida


def crear(g, e, x, z):
    u = cadena(g, x, e, False)
    v = cadena(g, z, g[0]-e, True)
    cero = prod([f[0] for f in (u, v) if 0 in f])
    return [cero] + [(u if i in x else v)[i] for i in range(1, len(g))]


def valor(a, p):
    assert a
    if p == 2:
        return (a & -a).bit_length()-1
    k = 0
    while a % p == 0:
        k += 1
        a //= p
    return k


def lider(f, p, w, signo):
    return min(f, key=lambda i: (11*valor(f[i], p)+i*w, signo*i))


def prueba(g, fs, p=2, w=0, signo=-1):
    # Los grados hasta G−2 sin relaciones determinan la pureza.
    G = sum(g)
    qs = [(G-a, prod(fs[:i]+fs[i+1:])) for i, a in enumerate(g)]
    anterior = set()
    for d in range(G-max(g), G-1):
        piv = {}
        for l, q in qs:
            for j in range(d-l+1):
                f = {i+j: b for i, b in q.items()}
                while True:
                    assert f, (g, d)
                    i = lider(f, p, w, signo)
                    if i not in piv:
                        piv[i] = f
                        break
                    r = piv[i]
                    a, b = f[i], r[i]
                    t = {k: b*f.get(k, 0)-a*r.get(k, 0) for k in f.keys() | r.keys()}
                    c = gcd(*t.values())
                    f = {k: v//c for k, v in t.items() if v}
        actual = set(range(d+1)) - piv.keys()
        if any(i not in actual and i+1 not in actual for i in anterior):
            return None
        anterior = actual
    cortes = [0] + sorted(j+1 for j in anterior) + [G]
    return tuple(b-a for a, b in zip(cortes, cortes[1:]))


def exigida(g, fs, p=2, w=0, signo=-1):
    ls = [lider(f, p, w, signo) for f in fs]
    if any(i not in (0, a) for i, a in zip(ls[1:], g[1:])):
        return None
    x = tuple(k for k in range(1, len(g)) if ls[k])
    z = tuple(k for k in range(1, len(g)) if not ls[k])
    if not cabe(g, ls[0], x, z):
        return None
    return tuple(g[i] for i in x[::-1]) + (g[0],) + tuple(g[i] for i in z)


def principal():
    assert __debug__
    total = casos = buenas = partidas = 0
    for r in range(2, 9):
        for g in combinations(range(8, 0, -1), r):
            total += 1
            posibles = 0
            for x, z in repartos(g):
                for e in range(g[0]+1):
                    if not cabe(g, e, x, z):
                        continue
                    fs = crear(g, e, x, z)
                    esperado = exigida(g, fs)
                    assert esperado and prueba(g, fs) == esperado
                    casos += 1
                    partidas += 0 < e < g[0]
                    posibles += 1
            buenas += posibles > 0
    print("Grados de 1 a 8, listas", total, "admisibles", buenas)
    print("Construcciones", casos, "con líder mixto", partidas)
    g = (24, 13, 12, 11, 7, 4, 3)
    soluciones = [(x, z, e) for x, z in repartos(g) for e in range(25) if cabe(g, e, x, z)]
    assert soluciones == [((1, 2), (3, 4, 5, 6), 13)]
    x, z, e = soluciones[0]
    fs = crear(g, e, x, z)
    escalera = prueba(g, fs)
    print("Siete grados, repartos salvo intercambio", len(soluciones), "anchos", escalera)
    assert escalera == (12, 13, 24, 11, 7, 4, 3)

    rng = Random(3081)
    for r in range(3, 7):
        positivos = negativos = excluidos = 0
        for k in range(24):
            g = tuple(sorted(rng.sample(range(1, 10), r), reverse=True))
            # Formas densas con todos los factores distintos por pendientes.
            pendientes = iter(rng.sample(range(1, 151), sum(g)))
            fs = [prod([{1: 1, 0: next(pendientes)} for _ in range(h)]) for h in g]
            for p, w, signo in product((2, 3), (-1, 0, 1), (-1, 1)):
                esperado = exigida(g, fs, p, w, signo)
                hallado = prueba(g, fs, p, w, signo)
                if hallado is not None:
                    assert esperado and hallado == esperado
                    positivos += 1
                else:
                    negativos += 1
                excluidos += esperado is None
        print("Densas", r, "puras", positivos, "impuras", negativos, "excluidas por líderes", excluidos)


if __name__ == "__main__":
    principal()
