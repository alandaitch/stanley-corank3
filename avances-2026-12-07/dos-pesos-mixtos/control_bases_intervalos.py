"""Control adicional del §9 de BASES_POR_DOS_BLOQUES. Python 3."""
import sys
from itertools import product, permutations
from collections import Counter

sys.dont_write_bytecode = True
import control_bases_por_dos_bloques as bb


def comprobar(A, c, cortes):
    # Rectas {a[2i],a[2i+1],b[0],b[i+1]}, para i=0,1,2.
    # Cada intervalo de B de una recta larga empieza donde indica cortes[i].
    G, H = sum(A), 4
    N = G + H + c
    pesos = A + (1,) * (4 + c)
    T = frozenset(range(len(pesos)))
    L = [frozenset((2*i, 2*i+1, 6, 7+i)) for i in range(3)]
    assert not any(all(abs(p[0]-p[a]) == 1 for a in (1, 2, 3))
                   for p in permutations(range(4)))
    lineas = bb.rectas(T, L)
    tabla = {}
    for l in lineas:
        a = l & set(range(6))
        b = l & set(range(6, 10))
        if not a or not b:
            continue
        i, j = min(a), max(a)
        assert a == set(range(i, j + 1))
        r, s = sum(A[:i]), sum(A[:j+1])
        k, u0 = i // 2, cortes[i // 2]
        par = [6, 7+k]
        palabra = [p for p in range(6, 10) if p not in par]
        palabra[u0:u0] = par
        u = min(palabra.index(p) for p in b)
        v = u + len(b)
        assert set(palabra[u:v]) == b
        for z in range(r, s):
            for y in range(u, v):
                assert (y, z) not in tabla
                tabla[y, z] = N - s - v
    assert len(tabla) == G * H
    centro = {(x, y, z) for (y, z), h in tabla.items() for x in range(h)}
    S = (1,) * c
    GS = bb.uniformes(S)
    LA = {q for q in bb.uniformes(S + A[::-1]) if q[2] < G}
    LB = {(x, z, y) for x, y, z in bb.uniformes(S + (1,)*H) if z < H}
    gamma = (centro | bb.trasladar(LA, 1, H) | bb.trasladar(LB, 2, G)
             | bb.trasladar(bb.trasladar(GS, 1, H), 2, G))
    bb.puro(gamma, N)
    # Comprueba el cociente completo con los generadores por complemento.
    formas = {p: [(1, bb.rng.randrange(1, bb.P), bb.rng.randrange(1, bb.P))
                  for _ in range(pesos[p])] for p in T}
    generadores = [bb.producto(3, (f for p in T - l for f in formas[p]))
                   for l in lineas]
    bb.es_base(3, generadores, [gamma], N - 2)


if __name__ == '__main__':
    control = Counter()
    for A, m in (((1,) * 6, 0), ((1,) * 6, 3), ((2, 1) * 3, 0)):
        for cortes in product(range(3), repeat=3):
            comprobar(A, m, cortes)
            control[A, m] += 1
    for (A, m), n in sorted(control.items()):
        print('A', A, 'masa de S', m, 'casos', n)
    print('grados', bb.cuenta['grados'])
    print('OK')
