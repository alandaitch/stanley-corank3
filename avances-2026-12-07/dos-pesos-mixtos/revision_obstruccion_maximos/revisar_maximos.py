"""Exploración inversa con las vecindades de los horizontales."""

from itertools import product, combinations
from collections import Counter

PUNTOS = [v for v in product(range(3), repeat=3) if any(v) and next(x for x in v if x)==1]
N = len(PUNTOS)
TOTAL = (1 << N) - 1
RECTAS = tuple(sum(1 << i for i,p in enumerate(PUNTOS)
                   if sum(a*b for a,b in zip(p,l)) % 3 == 0)
               for l in PUNTOS)
assert len(RECTAS) == N == 13
assert all(x.bit_count()==4 for x in RECTAS)
assert all((x & y).bit_count()==1 for x,y in combinations(RECTAS,2))

MIEMBROS = [tuple(i for i in range(N) if X & (1 << i)) for X in range(TOTAL+1)]


def restar(grupos, L, P, Q):
    return tuple(B for B in grupos if B != L) + tuple(B for B in (P,Q) if B.bit_count()>=2)


def prefijos(L, P, masa):
    cuenta = Counter()
    max_fin = Counter()

    def paso(E, grupos, minimo, nivel):
        cuenta[nivel] += 1
        assert nivel < 39
        filas = {}
        for i,e in enumerate(E):
            filas[e] = filas.get(e, 0) | (1 << i)
        anterior = TOTAL
        U = 0
        for V in sorted(filas, reverse=True):
            T = filas[V]
            assert V & anterior == V
            D = anterior ^ V
            coste = masa[U] + masa[V]
            if coste + cota >= minimo:
                for L in grupos:
                    t = coste + masa[L]
                    if t < minimo or L & ~(T | D):
                        continue
                    obligatorio = L & ~D
                    libre = L & T & D
                    S = libre
                    while True:
                        P = obligatorio | S
                        Q = L ^ P
                        if P and Q:
                            z = list(E)
                            for i in MIEMBROS[P]:
                                z[i] |= Q
                            paso(z, restar(grupos,L,P,Q), t, nivel+1)
                        if not S:
                            break
                        S = (S-1) & libre
            U |= T
            anterior = V
        max_fin[minimo] += 1

    cota = max(masa[B] for B in RECTAS)
    Q = L ^ P
    E = tuple(Q if i in MIEMBROS[P] else 0 for i in range(N))
    paso(E, restar(RECTAS,L,P,Q), masa[L], 1)
    return cuenta, max_fin


def recorrer(tamano):
    L = RECTAS[0]
    P = sum(1 << i for i in MIEMBROS[L][:tamano])
    cuenta, max_fin = prefijos(L, P, [len(J) for J in MIEMBROS])
    print(tamano, "niveles", *(cuenta[m] for m in range(1,max(cuenta)+1)), "total", sum(cuenta.values()))
    print("por etiqueta", sorted(max_fin.items()))


if __name__ == '__main__':
    for r in (1,2,3):
        recorrer(r)
