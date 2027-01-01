"""RCLA1. Control auxiliar de identidades. Python 3.12 con aserciones."""
from collections import Counter
from itertools import combinations
from functools import cache


@cache
def triangulo(lista):
    # Suma directa de los productos de dos intervalos.
    res = Counter()
    for i, u in enumerate(lista[:-1]):
        v = sum(lista[i+1:])
        for x in range(u):
            for y in range(v):
                res[x+y] += 1
    return res


def perfil(lineas, peso):
    tipos = Counter(tuple(sorted(peso[x] for x in l)) for l in lineas)
    total = Counter()
    for t, n in tipos.items():
        for j, v in triangulo(t).items():
            total[j] += v*n
    return total


def rampa(w, j):
    return max(w-j-1, 0)


def caso(a, t):
    s = 2*a+2
    R0 = s+4*a
    C = R0+2*a
    # Tres bloques exteriores en sendas rectas. Dos de ellas
    # contienen un centro y la tercera evita a todos los centros.
    longitudes = (22+t, 16+t, 17+t, 9)
    e = sum(longitudes)
    Q = set(range(e))
    A = set(range(e, e+5*e))
    p = e
    v = {x: a for x in A | Q}
    for x in [2, e-1, p+1, p+6]:
        v[x] += 1
    v[0] = v[e-6] = v[p+5] = 1
    K = sum(v[x] for x in Q)
    especiales = [A]
    r = 0
    for i, l in enumerate(longitudes[:3]):
        especiales.append(set(range(r, r+l)) | ({p+i} if i < 2 else set()))
        r += l
    libres = set(combinations(range(6*e), 2))
    for l in especiales:
        for par in combinations(sorted(l), 2):
            libres.remove(par)
    rectas = especiales+[set(x) for x in libres]
    masa = lambda l: sum(v[x] for x in l)
    assert sum(max(0, masa(l)-s) for l in rectas) <= sum(v.values())-s
    f = Counter(x for l in rectas for x in l)
    assert min(f[x] for x in A) == f[p]
    trans = [l for l in rectas if p not in l]
    grandes = [l for l in trans if masa(l) > C]
    ordinarias = [l for l in trans if masa(l) <= C]
    assert len(grandes) == 2
    q = perfil(trans, v)
    V0 = perfil(ordinarias, v)
    fuera = set(range(p+3*e, p+5*e))
    assert all(v[x] == a for x in fuera)
    assert not any(l & fuera for l in grandes)
    retenidas = [l-fuera for l in ordinarias if len(l-fuera) >= 2]
    V = perfil(retenidas, v)
    delta = perfil([{x, y} for x in fuera for y in Q], v)
    assert V0 == V+delta
    assert sum(delta.values()) == len(fuera)*a*K
    b = 2*a-2
    gamma = Counter()
    for l in grandes:
        w = masa(l)
        R = R0+(w-R0) % a
        for x in range(w-R):
            for y in range(max(0, w-2-b-x)):
                gamma[w-2-x-y] += 1
    # Se descuenta el perfil exacto antes de la perturbación
    # acotada de CPP. Desde su índice f no cambia.
    z = q.copy()
    z.subtract(gamma)
    z.subtract(delta)
    assert min(z.values()) >= 0 and sum(z.values()) == (
        sum(q.values())-sum(gamma.values())-sum(delta.values()))
    esperado = V.copy()
    for l in grandes:
        w = masa(l)
        R = R0+(w-R0) % a
        for j in range(w):
            esperado[j] += rampa(R if j > b else w, j)
            esperado[j] -= sum(rampa(v[x], j) for x in l)
    assert z == esperado
    assert all(not z[j] for j in range(C-1, max(z)+1))
    for j in range(a):
        d = sum(max(0, j+1-v[x]) for l in retenidas+grandes for x in l)
        d -= sum(max(0, j+1-masa(l)) for l in retenidas+grandes)
        assert (j+1)*z[0]-z[j] == d
    return len(trans), len(grandes), sum(gamma.values())


if __name__ == "__main__":
    datos = [caso(a, t) for a in range(2, 9) for t in range(3)]
    print("Geometrías", len(datos))
    print("Transversales, grandes y celdas recortadas", *(sum(v) for v in zip(*datos)))
