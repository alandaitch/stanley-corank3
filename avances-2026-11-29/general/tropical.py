"""Inflado tropical: engordar un punto a lo largo de una recta tropical.

Gamma es un ideal puro de grado d con conjunto de maximos T.
Un apice c parte N^3 en tres sectores: m esta en el sector i si m_i - c_i es maximo.
El apice se da por (alfa, beta) = (c_1 - c_3, c_2 - c_3), con semienteros.
psi(m) = m + e_i para m en el sector i. T' = psi(T). Gamma' = clausura de T'.
Condicion (C1): psi(Gamma) esta contenido en Gamma'.
Recta tropical Y: los monomios fuera de la imagen de psi.
Si (C1) vale y Gamma' cortado con Y tiene la funcion de Hilbert de N/p,
entonces la clausura de {t + k e_i} certifica N con k elementos mas en p, para todo k.
"""
import itertools
import random
import geom_local  # noqa: F401
import geom
from pelar import clausura, rango2


def sector(m, al, be):
    # compara m_1 - alfa, m_2 - beta, m_3 (apice (alfa, beta, 0)); semienteros evitan empates
    v = (m[0] - al, m[1] - be, m[2])
    return max(range(3), key=lambda i: v[i])


def psi(m, al, be):
    i = sector(m, al, be)
    q = list(m)
    q[i] += 1
    return tuple(q)


def hilb(G):
    if not G:
        return [0]
    d = max(sum(m) for m in G)
    h = [0] * (d + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def inflar(T, al, be, k=1):
    out = []
    for t in T:
        i = sector(t, al, be)
        q = list(t)
        q[i] += k
        out.append(tuple(q))
    return out


def c1(G, T, al, be):
    """psi(Gamma) contenido en la clausura de psi(T)."""
    T2 = inflar(T, al, be)
    for m in G:
        q = psi(m, al, be)
        if not any(q[0] <= t[0] and q[1] <= t[1] and q[2] <= t[2] for t in T2):
            return False
    return True


def en_Y(m, al, be):
    for i in range(3):
        if m[i] >= 1:
            q = list(m)
            q[i] -= 1
            if sector(tuple(q), al, be) == i:
                return False
    return True


def cortes(g, G, p, kmax=3):
    """Firmas validas para engordar el punto p.
    Una firma asigna un sector a cada maximo. Devuelve dict firma -> (ok_k, teorema).
    ok_k: la clausura de {t + k e_i} tiene la funcion de Hilbert correcta para k = 1..kmax.
    teorema: algun apice con esa firma cumple (C1) y la condicion de la seccion tropical."""
    d = g.n - 3
    T = [m for m in G if sum(m) == d]
    Q = (1 << g.m) - 1
    hc = rango2([g.w(x) for x in g.groups(Q, p)])
    hk = []
    for k in range(1, kmax + 1):
        a2 = g.a[:]
        a2[p] += k
        hk.append(geom.hvec_recursivo(geom.Geo(g.m, g.big, a2)))
    res = {}
    R = 3 * d + 6
    vals = [x + 0.5 for x in range(-R, R)]
    for al in vals:
        for be in vals:
            firma = tuple(sector(t, al, be) for t in T)
            if firma not in res:
                ok = all(hilb(clausura(inflar(T, al, be, k))) == hk[k - 1] for k in range(1, kmax + 1))
                res[firma] = [ok, False]
            if res[firma][0] and not res[firma][1]:
                if c1(G, T, al, be):
                    G1 = clausura(inflar(T, al, be))
                    xi = [m for m in G1 if en_Y(m, al, be)]
                    if hilb(xi) == hc:
                        res[firma][1] = True
    return res


if __name__ == "__main__":
    import sys
    from nps import Buscador, ideal_de
    ms = [int(x) for x in sys.argv[1:]] or [5, 6, 7]
    for m in ms:
        cat = geom.catalogo(m)
        tot = con_eje = con_trop = sin_teo = 0
        for gi, big in enumerate(cat):
            g = geom.Geo(m, big, [1] * m)
            s_ = Buscador(g, regla="libre", solo_real=True).buscar()
            G = set(ideal_de(g, s_))
            for p in range(m):
                r = cortes(g, G, p)
                tot += 1
                buenas = [f for f, v in r.items() if v[0]]
                if any(len(set(f)) == 1 for f in buenas):
                    con_eje += 1
                if buenas:
                    con_trop += 1
                if any(not r[f][1] for f in buenas):
                    sin_teo += 1
        print("m", m, "pares (S,p)", tot, "con firma de eje", con_eje, "con firma tropical", con_trop,
              "pares con alguna firma buena sin apice del teorema", sin_teo, flush=True)
