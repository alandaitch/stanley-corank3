"""Teorema R-sat con bandas (TEOREMA_R_SAT_BANDAS.md).

Sea n = 2p + 1 >= 5, m = 2mu + 1 >= 7 y 1 <= k <= p - 1. Si el vector
(n, m, H, C - k, V + 2k, V3) cumple la hipótesis R-sat, DS″ tiene solución.
La construcción toma la solución de R-sat de ese vector. Agrega una banda en
cada par p-1-k, ..., p-2: las filas m-2 y m-1 de R_j pasan de (a, 0) a (w+a, w).
La banda del par p-1 es la cadena es. Las unidades son U = {n-3-2k, ..., n-3}.

Uso:
  python3 rsat_bandas.py vectores n,m,H,C,V,V3 ...   menor k y cuadrícula verificada
  python3 rsat_bandas.py barrido NS MMIN MMAX         todo vector con m impar, Δ >= 0 y V3 >= 1
NS es una lista de n separados por comas. El barrido no usa el modelo por punto.
Cuenta, para cada vector, el menor k >= 0 con R-sat en el vector corrido.
Cada cuadrícula pasa bandas.verificar_cuadricula: reglas para todo w >= a.
"""
import sys
import collections

import saturados as S
import bandas as B


def construir_k(n, m, H, C, V, V3, k, b):
    """Cuadrícula de DS″ con k bandas extra; b es la tupla de R-sat del vector corrido."""
    p, mu = n // 2, (m - 1) // 2
    seq = S.orden(b)
    assert len(seq) == p, (seq, p)
    if mu == 2:
        assert all(seq[i] != 'D6' for i in range(p - 1 - k, p - 1)), 'banda sobre un D6 con mu = 2'
    P = []
    for i, tipo in enumerate(seq):
        L, Rc = S.columnas(tipo, m, mu)
        assert Rc[m - 2:] == [1, 0], (tipo, Rc)
        if i >= p - 1 - k:
            # i = p - 1: la cadena es. p - 1 - k <= i <= p - 2: banda en modo 1.
            Rc[m - 2], Rc[m - 1] = 4, 3
        P += [L, Rc]
    cF, vF = b['cF'], b['vF']
    F = [2, 1, 0] * cF + [1, 0] * vF
    F += [0] * (m - 2 - len(F)) + [1, 0]
    P.append(F)
    U = set(range(n - 3 - 2 * k, n - 2))
    B.verificar_cuadricula(P, n, m, H, C, V, V3, tuple(3 * i for i in range(cF)), U)
    return seq, U


def menor_k(n, m, H, C, V, V3, kmin=0):
    """Menor k >= kmin con R-sat en (n, m, H, C - k, V + 2k, V3); construye y verifica."""
    p = n // 2
    for k in range(kmin, p):
        b = S.hipotesis(n, m, H, C - k, V + 2 * k, V3)
        if b is None:
            continue
        if k == 0:
            S.construir(n, m, H, C, V, V3, b)
            return 0, S.orden(b), {n - 3}, b
        seq, U = construir_k(n, m, H, C, V, V3, k, b)
        return k, seq, U, b
    return None


def vectores(args):
    for a in args:
        v = tuple(map(int, a.split(',')))
        r = menor_k(*v, kmin=1)
        if r is None:
            print(v, 'sin R-sat con bandas', flush=True)
            continue
        k, seq, U, b = r
        print(v, 'k', k, 'U', sorted(U), ' '.join(seq), 'cF', b['cF'], 'vF', b['vF'], flush=True)


def barrido(ns, m0, m1):
    for n in ns:
        p = n // 2
        for m in range(m0 | 1, m1 + 1, 2):
            if m < 7:
                continue
            mu = m // 2
            est = collections.Counter()
            for C in range(max(1, p * mu + 1 - p), n * m // 4 + 1):
                for H in range(0, (n * m - 4 * C) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 2 * H) // 2 + 1):
                        for V3 in range(1, (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                            r = menor_k(n, m, H, C, V, V3)
                            est['k = %d' % r[0] if r else 'sin R-sat con bandas'] += 1
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'vectores':
        vectores(sys.argv[2:])
    else:
        barrido([int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
