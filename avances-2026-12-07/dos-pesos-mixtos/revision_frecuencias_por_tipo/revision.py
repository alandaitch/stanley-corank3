"""Revisión independiente FPTX por enumeración y caminos aumentantes. Python 3.10, -B."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import prod

cuenta = Counter()


def particiones(n, m=1):
    if not n:
        yield ()
    for i in range(m, n+1):
        for X in particiones(n-i, i):
            yield (i,)+X


def exacta(n, tamanos, centros):
    # Comparar todas las tablas posibles por enumeración de aristas
    # con todas las tablas que solo cumplen las desigualdades.
    clase = [i for i, a in enumerate(tamanos) for _ in range(a)]
    aristas = list(combinations(range(n), 2))
    tipos = [(clase[x], clase[y]) for x, y in aristas]
    T = sorted(set(tipos))
    caps = [tipos.count(t) for t in T]
    simples = []
    for k in range(n//2+1):
        for P in combinations(range(len(aristas)), k):
            if len({x for j in P for x in aristas[j]}) == 2*k:
                b = Counter(tipos[i] for i in P)
                simples.append((sum(1 << j for j in P), tuple(b[t] for t in T)))
    reales = set()
    for pares in product(simples, repeat=centros):
        mascaras = [m for m, _ in pares]
        if all(not (x & y) for x, y in combinations(mascaras, 2)):
            reales.add(tuple(f for _, f in pares))
    permitidas = []
    for k in range(n//2+1):
        for fila in combinations_with_replacement(T, k):
            b = Counter(i for t in fila for i in t)
            if all(b[i] <= a for i, a in enumerate(tamanos)):
                permitidas.append(tuple(fila.count(t) for t in T))
    for filas in product(permitidas, repeat=centros):
        cuenta['tablas'] += 1
        if all(sum(v) <= c for v, c in zip(zip(*filas), caps)):
            cuenta['validas'] += 1
            reales.remove(filas)
    assert not reales


def cumple(n):
    r = sum(n)-1
    return (all(a*(a-1)//2 % r == 0 for a in n) and
            all(a*b % r == 0 for a, b in combinations(n, 2)))


def completa(n):
    # En el caso saturado, preparar una posición por cada otro punto.
    # Un camino aumentante asigna cada una de las filas a una posición.
    r = sum(n)-1
    tipos = list(combinations_with_replacement(range(len(n)), 2))
    def tipo(i, j):
        return tuple(sorted((i, j)))
    base = Counter({(i, j): (n[i]*n[j] if i != j else n[i]*(n[i]-1)//2)//r
                    for i, j in tipos})
    filas = [base.copy() for _ in range(r)]
    c = list(n)
    originales = list(range(len(n)))
    while max(c) > 1:
        i = c.index(max(c))
        c[i] -= 1
        puestos = [j for j, a in enumerate(c) for _ in range(a)]
        filas_asignadas = {}
        def ampliar(h, usados):
            for k, j in enumerate(puestos):
                if k not in usados and filas[h][tipo(i, j)] > 0:
                    usados.add(k)
                    if k not in filas_asignadas or ampliar(filas_asignadas[k], usados):
                        filas_asignadas[k] = h
                        return True
            return False
        for h in range(r):
            assert ampliar(h, set())
        assert sorted(filas_asignadas.values()) == list(range(r))
        for k, h in filas_asignadas.items():
            j = puestos[k]
            filas[h][tipo(i, j)] -= 1
            filas[h][j, len(c)] += 1
        c.append(1)
        originales.append(originales[i])
        cuenta['separaciones'] += 1
    aristas = Counter()
    for fila in filas:
        A = list(fila.elements())
        assert sorted(i for p in A for i in p) == list(range(r+1))
        assert Counter(tipo(originales[i], originales[j]) for i, j in A) == base
        aristas.update(A)
    assert aristas == Counter(combinations(range(r+1), 2))
    cuenta['completas'] += 1
    cuenta['aristas'] += sum(aristas.values())


def congruencias(s):
    d = []
    p = 2*s+1
    while len(d) < s-1:
        if all(p % j for j in range(2, p)):
            d.append(p)
        p += 2
    R = prod(d)
    v = pow(R, -1, 6)
    M = 6
    for a in d:
        v += M*((pow(R//a, -1, a)-v)*pow(M, -1, a) % a)
        M *= a
    r = (v+M)*R
    n = [r//x for x in d]
    n.append(r+1-sum(n))
    assert r % 6 == 1 and min(n) >= 2 and cumple(n)
    cuenta['crt'] += 1


def binario(a, u):
    j = u << a
    r = 2**j-1
    n = []
    for i in range(a):
        d = 2**(u << i)+1
        z = r//d
        # Calcular el residuo idempotente mediante inversa modular.
        t = pow(z, -1, d)
        assert t == 2**((u << i)-(a-i))
        n.append(z*t)
    n.append(r+1-sum(n))
    assert n[-1]*(2**a) > r and min(n) >= 2 and cumple(n)
    cuenta['binario'] += 1


if __name__ == '__main__':
    for n in range(1, 7):
        for c in particiones(n):
            exacta(n, c, 3 if n < 6 else 2)
    # Probar toda división en dos clases hasta 45 centros y algunas de tres.
    for r in range(3, 46, 2):
        for i in range(1, (r+1)//2+1):
            n = (i, r+1-i)
            if cumple(n):
                completa(n)
    for n in [(15, 21, 70), (45, 55, 66)]:
        assert cumple(n)
        completa(n)
    for s in range(2, 26):
        congruencias(s)
    for a in range(1, 10):
        for u in range(max(2, a), max(2, a)+5):
            binario(a, u)
    print(dict(cuenta))
