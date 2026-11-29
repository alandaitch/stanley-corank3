"""Experimento 6: valida el teorema de inflado tropical y mide su alcance.

Para cada geometria simple S del catalogo y cada punto p:
  toma un certificado Gamma de pesos uno (pila real);
  recorre todos los apices;
  si el apice cumple (C1) y la condicion de seccion, exige Hilbert correcto para k = 1..5;
  cuenta los pares (S, p) con apice de eje y con apice tropical.
"""
import sys
import geom_local  # noqa: F401
import geom
from nps import Buscador, ideal_de
from pelar import clausura, rango2
from tropical import sector, inflar, c1, en_Y, hilb

def analizar(g, G, p, kmax=5):
    d = g.n - 3
    T = [m for m in G if sum(m) == d]
    Q = (1 << g.m) - 1
    hc = rango2([g.w(x) for x in g.groups(Q, p)])
    hk = {}
    R = 2 * d + 4
    vals = [x + 0.5 for x in range(-R, R)]
    firmas = {}
    violaciones = 0
    for al in vals:
        for be in vals:
            firma = tuple(sector(t, al, be) for t in T)
            if firmas.get(firma) == "teo":
                continue
            if not c1(G, T, al, be):
                firmas.setdefault(firma, "no")
                continue
            G1 = clausura(inflar(T, al, be))
            xi = [m for m in G1 if en_Y(m, al, be)]
            if hilb(xi) != hc:
                firmas.setdefault(firma, "no")
                continue
            # hipotesis del teorema cumplidas: verificar k = 1..kmax
            for k in range(1, kmax + 1):
                if k not in hk:
                    a2 = g.a[:]
                    a2[p] += k
                    hk[k] = geom.hvec_recursivo(geom.Geo(g.m, g.big, a2))
                if hilb(clausura(inflar(T, al, be, k))) != hk[k]:
                    violaciones += 1
            firmas[firma] = "teo"
    eje = any(v == "teo" and len(set(f)) == 1 for f, v in firmas.items())
    trop = any(v == "teo" for v in firmas.values())
    return eje, trop, violaciones

if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]]:
        cat = geom.catalogo(m)
        tot = ne = nt = viol = 0
        sin = []
        for gi, big in enumerate(cat):
            g = geom.Geo(m, big, [1] * m)
            s_ = Buscador(g, regla="libre", solo_real=True).buscar()
            G = set(ideal_de(g, s_))
            for p in range(m):
                e, t, v = analizar(g, G, p)
                tot += 1
                ne += e
                nt += t
                viol += v
                if not t:
                    sin.append((gi, p))
        print("m", m, "pares", tot, "con apice de eje", ne, "con apice tropical", nt,
              "violaciones del teorema", viol, "sin apice:", sin[:10], flush=True)
