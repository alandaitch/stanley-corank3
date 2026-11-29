"""Insercion tropical: agregar un punto nuevo a lo largo de una recta tropical.

Dato: un ideal puro Gamma = <T> que certifica N - p (rango 3).
Paso: se elige una firma monotona sigma en T. Cada maximo t sube a t + e_sigma(t).
Luego se agregan d_p - 1 caras nuevas de grado maximo.
El resultado debe certificar N (con p de peso uno).
Identidad usada: H_N = y H_(N-p) + H_(N/p).
Una pila real es el caso en que todos los maximos suben por el mismo eje.
"""
import itertools
import sys
import geom_local  # noqa: F401
import geom
from pelar import todos_T, clausura
from tropical import hilb
from camino import Camino


def restringir(g, p):
    """Geometria N - p con los puntos renumerados. Devuelve (geo, mapa viejo -> nuevo)."""
    idx = [i for i in range(g.m) if i != p]
    mapa = {v: k for k, v in enumerate(idx)}
    big = []
    for L in g.big:
        L2 = tuple(mapa[i] for i in L if i != p)
        if len(L2) >= 3:
            big.append(L2)
    return geom.Geo(g.m - 1, big, [g.a[i] for i in idx]), mapa


def insertar(g, p, T, solo_eje=False, todas=False):
    """Busca una insercion de p (peso g.a[p] = 1) sobre el certificado T de N - p.
    Devuelve el nuevo conjunto de maximos o None."""
    assert g.a[p] == 1
    h = geom.hvec_recursivo(g)
    d = g.n - 3
    T = sorted(T)
    cam = Camino(g.m, g.big)
    nuevas = h[d] - len(T)
    firmas = cam.firmas_monotonas(T)
    if solo_eje:
        firmas = [f for f in firmas if len(set(f)) == 1]
    tops = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    res = []
    for f in firmas:
        T1 = []
        for t, i in zip(T, f):
            q = list(t)
            q[i] += 1
            T1.append(tuple(q))
        G1 = clausura(T1)
        c1 = hilb(G1) + [0] * (d + 1)
        c1 = c1[:d + 1]
        if any(c1[j] > h[j] for j in range(d + 1)):
            continue
        cand = [t for t in tops if t not in G1]
        S = set(G1)
        cuenta = c1[:]
        elegidas = []

        def rec(i0, faltan):
            if faltan == 0:
                return cuenta == h
            for i in range(i0, len(cand) - faltan + 1):
                a, b, c = cand[i]
                nv = [(x, y, z) for x in range(a + 1) for y in range(b + 1) for z in range(c + 1)
                      if (x, y, z) not in S]
                for mm in nv:
                    cuenta[sum(mm)] += 1
                ok = all(cuenta[j] <= h[j] for j in range(d + 1))
                if ok:
                    S.update(nv)
                    elegidas.append(cand[i])
                    if rec(i + 1, faltan - 1):
                        return True
                    elegidas.pop()
                    S.difference_update(nv)
                for mm in nv:
                    cuenta[sum(mm)] -= 1
            return False

        if rec(0, nuevas):
            sol = tuple(sorted(T1 + elegidas))
            if not todas:
                return sol
            res.append(sol)
    if todas:
        return res
    return None


if __name__ == "__main__":
    ms = [int(x) for x in sys.argv[1:]] or [5, 6]
    for m in ms:
        cat = geom.catalogo(m)
        tot = fall = fall_eje = 0
        peor = []
        for gi, big in enumerate(cat):
            g = geom.Geo(m, big, [1] * m)
            for p in range(m):
                g2, mapa = restringir(g, p)
                if g2.collinear((1 << g2.m) - 1):
                    continue
                h2 = geom.hvec_recursivo(g2)
                certs = todos_T(h2)
                for T in certs:
                    tot += 1
                    if insertar(g, p, T) is None:
                        fall += 1
                        if len(peor) < 5:
                            peor.append((gi, p, T))
                    if insertar(g, p, T, solo_eje=True) is None:
                        fall_eje += 1
        print("m", m, "ternas (S, p, certificado de S-p)", tot, "sin insercion monotona", fall,
              "sin insercion de eje", fall_eje, peor[:3], flush=True)
