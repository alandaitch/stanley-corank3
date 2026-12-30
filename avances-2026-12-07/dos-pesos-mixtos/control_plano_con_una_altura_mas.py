"""Comprobación de la clasificación y del obstáculo por caminos."""
from collections import Counter
from itertools import product


def plano(q):
    mod = {4: 7, 8: 11, 16: 19}[q]

    def mul(a, b):
        p = 0
        while b:
            if b & 1:
                p ^= a
            a <<= 1
            if a >= q:
                a ^= mod
            b >>= 1
        return p

    E = range(q*q)
    D = [lambda i, a=a: (i % q) ^ mul(a, i//q) for a in range(q)]
    D.append(lambda i: i//q)
    P = [[{i for i in E if f(i) == b} for b in range(q)] for f in D]
    assert all(len(A) == q for lista in P for A in lista)
    assert all(len(A & B) == 1 for i, lista in enumerate(P) for A in lista
               for otra in P[:i] for B in otra)
    return E, P, D


def clasificar():
    E, P, D = plano(4)
    fuertes = Counter()
    for r in product(range(4), repeat=5):
        m = tuple(sum(f(i) == b for b, f in zip(r, D))-1 for i in E)
        assert sum(m) == 4 and sum(x*x for x in m) == 16
        if 4 in m:
            continue
        assert m.count(-1) >= 3
        fuertes[m] += 1
    assert all(t == 1 for t in fuertes.values())
    casos = Counter()
    for m in fuertes:
        for n in fuertes:
            for signo in (1, -1):
                dif = [a-signo*b for a, b in zip(m, n)]
                if any(x % 4 for x in dif):
                    continue
                if signo == 1 and m != n:
                    assert max(m) == max(n) == 3
                    assert Counter(dif) == {4: 1, -4: 1, 0: 14}
                if signo == -1:
                    assert Counter(dif) == {4: 2, 0: 14}
                casos[signo, m == n] += 1
    print("Orden cuatro, no concurrentes", len(fuertes), sorted(casos.items()))


def ejemplo(q):
    E, P, direcciones = plano(q)
    h = q//2
    A, B = P[-1][:2]
    a, b = sorted(A), sorted(B)
    z, c = 2*q, a[-1]
    T, U = set(a[:h]), set(b[:h])
    pasos = []
    for x, y in zip(a[:h], b[h:]):
        pasos.extend([(x, 1, {x, z}, set()), (y, 0, {y}, {z})])
    pasos += [(c, 1, U, T), (c, 0, T | {c, z}, U)]
    for j in range(h):
        pasos.append((b[j], -1, {b[j]}, {z}))
        if j != h-1:
            x = a[h+j]
            pasos.append((x, 0, {x, z}, set()))
    pasos.extend((x, 0, {x}, set()) for x in E if x not in A | B)
    assert len(pasos) == q*q+1
    S = [set()]
    D = []
    for x, s, mas, menos in pasos:
        assert not S[-1] & mas and menos <= S[-1]
        S.append((S[-1] - menos) | mas)
        D.append([(i in mas)-(i in menos) for i in E])
        w = [h if i == z else 2*h+(i in B) for i in E]
        assert sum(x*y for x, y in zip(w, D[-1])) > 0
    assert S[-1] == set(E)
    assert all(sum(t * d[i] for (_, t, _, _), d in zip(pasos, D))
               == q * (i == z) for i in E)
    fallos = 0
    for j, f in enumerate(direcciones):
        for k, R in enumerate(P[j]):
            indices = [l for l, (x, t, _, _) in enumerate(pasos)
                       if f(x)+(t if j == q else 0) == k]
            assert all(sum(D[l][i] for l in indices) == (i in R) for i in E)
            if not T & R or not U & R or z in R:
                continue
            m, n = indices[:2]
            assert pasos[m][0] in T and pasos[n][0] in U
            assert n > m+1 and pasos[m][0] in S[n]
            assert D[m][z] == 1 and D[n][z] == -1
            assert all(not D[l][z] for l in indices[2:])
            fallos += 1
    assert fallos >= h*(h-1)
    print("Orden", q, "rectas verificadas", q*(q+1),
          "obstáculos del §4", fallos)


if __name__ == "__main__":
    clasificar()
    for q in (4, 8, 16):
        ejemplo(q)
    for q in range(40, 10001):
        assert (2*q-4+5)//6 >= 12
        for a in (1, 2):
            assert a+9 < 12
    print("Cota de regulares verificada para 40 a 10000")
