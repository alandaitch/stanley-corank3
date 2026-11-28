"""Control de las construcciones explicitas de los corolarios T2 y T3.

Para q <= QMAX revisa las dos desigualdades del teorema T con las ranuras del texto.
Para q en {3,4,5,7} construye el ideal en la geometria real y lo verifica contra h.
Uso: python3 corolarios_t.py QMAX
"""
import itertools
import sys

import grandes as G
import nucleo as K
import torres_flex as T


def ranuras_t2(q):
    g = q - 1
    n = {}
    for w in range(2, g + 1):
        for c in (w + 1, g + 1 - w):
            n[(w, c)] = n.get((w, c), 0) + 1  # torre j = c + 1 -> indice 0-based c
    return n


def ranuras_t3(q):
    n = {}
    for w in range(2, q - 1):
        for c in (w, q - w):
            n[(w, c)] = n.get((w, c), 0) + 1
    n[(q - 1, q)] = n.get((q - 1, q), 0) + 1
    n[(q, q - 1)] = n.get((q, q - 1), 0) + 1
    return n


def controla(orden, b, n):
    h = list(itertools.accumulate(orden))
    t = len(orden)
    for j in range(1, t):
        if sum(w * k for (w, jj), k in n.items() if jj == j) > orden[j]:
            return False
    for w in b:
        if w >= 2 and b[w] > sum(h[j - 1] * k for (ww, j), k in n.items() if ww == w):
            return False
    return True


def b_ag(q):
    return {w: (q * q - 1 if w <= q - 1 else 0) for w in range(2, q + 1)}


def b_pgp(q):
    return {w: (q * q if w <= q - 1 else (q * q - q if w == q else 0)) for w in range(2, q + 2)}


def main():
    qmax = int(sys.argv[1])
    for q in range(3, qmax + 1):
        o2 = (q - 1,) * (q + 1)
        o3 = (q,) * q + (q - 1,)
        ok2 = controla(o2, b_ag(q), ranuras_t2(q))
        ok3 = controla(o3, b_pgp(q), ranuras_t3(q))
        if not (ok2 and ok3):
            print("FALLA q=%d T2=%s T3=%s" % (q, ok2, ok3))
    print("desigualdades controladas para 3 <= q <=", qmax)
    for q in (3, 4, 5, 7):
        pts, R = G.pg(q)
        M = len(pts)
        L0 = R[0]
        m2, R2 = G.restringir(M, R, [x for x in range(M) if x not in L0])
        m3, R3 = G.restringir(M, R, list(range(1, M)))
        for nom, m, RR, nfun in (("AG", m2, R2, ranuras_t2), ("PG-p", m3, R3, ranuras_t3)):
            for p in range(m):
                rayos = K.perfil(m, RR, p)[0]
                if nom == "PG-p" and rayos.count(q - 1) != 1:
                    continue
                orden = tuple(sorted(rayos, reverse=True))
                ok, msg = T.verificar(m, RR, p, orden, nfun(q), pesos_a=(1, 3))
                print("q=%d %s p=%d %s" % (q, nom, p, msg), flush=True)
                break


if __name__ == "__main__":
    main()
