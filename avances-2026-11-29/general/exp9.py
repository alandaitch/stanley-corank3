"""Experimento 9: insercion tropical donde falla la insercion por el piso de abajo.

Busca ternas (S, a, p) sin pila real con primer centro p.
En ellas toma certificados de N - p y prueba la insercion monotona de p.
"""
import itertools
import sys
import time
import geom_local  # noqa: F401
import geom
from nps import Buscador, ideal_de
from insercion import insertar, restringir
from pelar import clausura
from tropical import hilb


class PrimerCentro(Buscador):
    def __init__(self, g, p, **kw):
        super().__init__(g, regla="libre", **kw)
        self.p0 = p
        self.full = (1 << g.m) - 1

    def centros(self, Q):
        if Q == self.full:
            return [self.p0]
        return [i for i in range(self.g.m) if Q >> i & 1]


def certificados_reales(g, cuantos=6):
    """Varios certificados de pila real: uno por cada primer centro posible."""
    out = []
    for q in range(g.m):
        b = PrimerCentro(g, q, solo_real=True, limite=10 ** 5)
        s = b.buscar()
        if s:
            G = set(ideal_de(g, s))
            d = g.n - 3
            out.append(tuple(sorted(x for x in G if sum(x) == d)))
        if len(out) >= cuantos:
            break
    return out


if __name__ == "__main__":
    m, tope = int(sys.argv[1]), int(sys.argv[2])
    cat = geom.catalogo(m)
    malos = rescatados = sin_rescate = 0
    t0 = time.time()
    for gi, big in enumerate(cat):
        for a in itertools.product(range(1, tope + 1), repeat=m):
            for p in range(m):
                if a[p] != 1:
                    continue  # el peso del primer centro no importa: se toma uno
                g = geom.Geo(m, big, a)
                if g.collinear(((1 << m) - 1) & ~(1 << p)):
                    continue
                b = PrimerCentro(g, p, solo_real=True, limite=10 ** 5)
                if b.buscar() is not None:
                    continue
                malos += 1
                g2, mapa = restringir(g, p)
                ok = False
                for T in certificados_reales(g2):
                    sol = insertar(g, p, T)
                    if sol is not None:
                        assert hilb(clausura(sol)) == geom.hvec_recursivo(g)
                        ok = True
                        break
                if ok:
                    rescatados += 1
                else:
                    sin_rescate += 1
                    print("SIN RESCATE", gi, big, a, p, flush=True)
    print("m", m, "tope", tope, "ternas sin pila real con primer centro p:", malos,
          "rescatadas por insercion monotona:", rescatados, "sin rescate:", sin_rescate,
          "seg", round(time.time() - t0, 1), flush=True)
