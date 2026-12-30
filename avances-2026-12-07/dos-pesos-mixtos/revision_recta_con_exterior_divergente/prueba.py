"""Control independiente de RECTA_CON_EXTERIOR_DIVERGENTE. Python 3.10+, sin -O."""

from collections import Counter
from functools import lru_cache
from itertools import combinations


def geometria(a, variante):
    """Un rayo exterior largo, otros cortos y dos transversales grandes."""
    e = 86
    q = [a]*84+[1, a-1]
    if variante >= 1:
        q[24] = 2*a+1
    if variante == 2:
        for i in range(60, 70):
            q[i] += 1
    k = sum(q)
    m = 2*k
    p = e
    centros = [a]*m
    centros[0:3] = [2*a+1, 1, a-1]
    w = q+[a]+centros+[a]*36
    todos = list(range(len(w)))
    fuera = set(todos[p+m+1:])
    A = tuple(todos[p:])
    rectas = [A, (p,)+tuple(range(22)), (p+1,)+tuple(range(22, 41)),
              tuple(range(41, 58))]
    rectas.append((p+m+1, e-2, e-1))
    if variante:
        for j in range(8):
            rectas.append((p+m+2+j, 60+j, 76+j))
    pares = {(x, y) for x in range(e) for y in range(x+1, len(w))}
    for recta in rectas[1:]:
        for pareja in combinations(sorted(recta), 2):
            pares.remove(pareja)
    rectas.extend(sorted(pares))
    assert len(w)-max(map(len, rectas)) == e
    return k, m, p, w, A, rectas, fuera


@lru_cache(None)
def polinomio(v):
    """Descomposición por rectángulos."""
    h = [0]*(sum(v)-1)
    for i in range(1, len(v)):
        for x in range(v[i-1]):
            for y in range(sum(v[i:])):
                h[x+y] += 1
    return tuple(h)


def objetivo(w, rectas):
    q = Counter()
    tipos = Counter(tuple(sorted(w[x] for x in l)) for l in rectas)
    for v, t in tipos.items():
        for j, cantidad in enumerate(polinomio(v)):
            q[j] += t*cantidad
    return q


def bandas(a, k, perfiles):
    """Las listas de igual altura ya tienen paridades distintas o son idénticas."""
    posiciones = set()
    y = 0
    firmas = {}
    for partes, rep in Counter(perfiles).items():
        firma = frozenset(b for b, n in Counter(partes).items() if n % 2)
        assert firmas.setdefault(firma, partes) == partes
        assert sum(partes) == k and partes[0] >= a
        for _ in range(rep):
            y += a
            x = 0
            for b in partes:
                x += b
                posiciones.add((x-1, y-1))
    t, r = divmod(k, a)
    fin = y+a*(2*a-1)
    x = 0
    for b in [a+1]*r+[a]*(t-r):
        h = 2*a-1 if b > a else a
        for i in range(y, fin, h):
            posiciones.add((x+a-1, i+a-1))
            posiciones.add((x+b-1, i+h-1))
        x += b
    assert x == k
    beta = Counter()
    d = [a-1]*k+[10**8]
    for y in reversed(range(fin)):
        for x in reversed(range(k)):
            d[x] = 0 if (x, y) in posiciones else 1+min(d[x], d[x+1])
            beta[d[x]] += 1
    return beta


def rampa(u, j):
    return max(0, u-j-1)


def altos(a, w, r0):
    """Enumerar directamente todas las celdas distinguidas."""
    r = r0 + (w-r0) % a
    hist = Counter()
    for x in range(w-r):
        for y in range(w-2*a-x):
            hist[w-2-x-y] += 1
    for j in range(2*a-1, w):
        assert hist[j] == rampa(w, j)-rampa(r, j)
    return r, hist


def comprobar(a, variante, totales):
    k, m, p, w, A, rectas, fuera = geometria(a, variante)
    s = 3*a+2
    # Parámetros locales de corte. No se usan como umbral general de DMB1.
    r0, c = 11*a, 14*a
    f = 3*a if variante else 2*a-1
    d = 2*a if variante == 2 else 2*a-1

    def masa(l):
        return sum(w[x] for x in l)

    assert max(w) < s
    assert sum(max(0, masa(l)-s) for l in rectas) <= sum(w)-s
    inc = Counter(x for l in rectas for x in l)
    assert inc[p] == min(inc[x] for x in A)
    assert min(inc[x]-1 for x in A[1:])*2*s >= k
    trans = [l for l in rectas if p not in l]
    grandes = [l for l in trans if masa(l) > c]
    ordinarias = [l for l in trans if masa(l) <= c]
    assert len(grandes) == 2
    assert not any(fuera.intersection(l) for l in grandes)
    assert all(sum(x > p for x in l) <= 1 for l in trans)
    assert all(masa(l) <= k+s-1 for l in grandes)
    assert sum(masa(l)-s for l in grandes) <= k
    q = objetivo(w, trans)
    v0 = objetivo(w, ordinarias)
    actual = [tuple(x for x in l if x not in fuera) for l in ordinarias]
    actual = [l for l in actual if len(l) >= 2]
    v = objetivo(w, actual)
    perfiles = {x: [] for x in fuera}
    for l in ordinarias:
        for x in l:
            if x in fuera:
                perfiles[x].append(masa(l)-w[x])
    partes = [tuple(sorted(perfiles[x], reverse=True)) for x in sorted(perfiles)]
    retirado = Counter()
    for bb in partes:
        for b in bb:
            retirado.update(dict(enumerate(polinomio((a, b)))))
    assert v+retirado == v0
    assert min(v[j] for j in range(f)) >= m and max(retirado) < f
    assert all(v[j] == v0[j] for j in range(f, c))
    assert all((j+1)*v[j-1] > j*v[j] for j in range(a, d+1))

    beta = bandas(a, k, partes)
    assert max(beta) < f
    assert sum(beta.values()) == (len(fuera)*a+a*(2*a-1))*k
    gamma = Counter()
    modificadas = {}
    for l in grandes:
        modificadas[l], altas = altos(a, masa(l), r0)
        gamma.update(altas)
    z = q.copy()
    z.subtract(beta)
    z.subtract(gamma)
    assert min(z.values()) >= 0 and all(t == 0 or j <= c-2 for j, t in z.items())
    rayos = [masa(l)-w[p] for l in rectas if p in l]
    area = sum(x*y for x, y in combinations(rayos, 2))
    assert sum(z.values()) == area-sum(beta.values())-sum(gamma.values())

    corrientes = actual+grandes
    incidencias = Counter(w[x] for l in corrientes for x in l)
    masas = Counter(masa(l) for l in corrientes)
    mod = Counter(modificadas.get(l, masa(l)) for l in corrientes)
    for j in range(a):
        defecto = sum(n*max(0, j+1-u) for u, n in incidencias.items())
        defecto -= sum(n*max(0, j+1-u) for u, n in masas.items())
        assert (j+1)*z[0]-z[j] == defecto
    for j in range(d, c):
        parte = sum(n*rampa(u, j) for u, n in mod.items())
        parte -= sum(n*rampa(u, j) for u, n in incidencias.items())
        assert z[j] == parte+retirado[j]-beta[j]
        if j >= f:
            assert parte == z[j]
        if j >= max(f, max(w)):
            assert z[j]-2*z[j+1]+z[j+2] == mod[j+2]
    totales.update(geometrias=1, ordinarias=len(ordinarias), grandes=len(grandes),
                   bandas=sum(beta.values()), excluidas=sum(gamma.values()), celdas=area)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    totales = Counter()
    for a in range(2, 9):
        for variante in range(3):
            comprobar(a, variante, totales)
    for k in sorted(totales):
        print(k, totales[k])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
