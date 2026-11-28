"""I1 por programacion entera (milp.buscar_pve de la estrategia).

Busca una PVE fina de N(1) con primer piso pi_p. Prueba masas finales
desde la recta maxima hacia abajo. Verifica el ideal para a = 1 y a = 3.
"""
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
import milp  # noqa: E402
import nucleo as K  # noqa: E402


def comps_de_ideal(pts, taus):
    """Recupera las composiciones de cada piso desde las esquinas."""
    out = []
    c = 0
    for t in taus:
        sec = {(u, v) for (u, v, z) in pts if z == c}
        if not sec:
            return None
        D = max(u + v for u, v in sec)
        W = D + 2
        cuts = sorted(v + 1 for (u, v) in sec if u + v == D and (u + 1, v) not in sec and (u, v + 1) not in sec)
        comp, last = [], 0
        for l in cuts:
            comp.append(l - last)
            last = l
        comp.append(W - last)
        out.append(tuple(comp))
        c += t
    return out


def i1_milp(m, R, p, tiempo=300, orden=None, finales=None):
    rayos, ext = K.perfil(m, R, p)
    W = sum(rayos)
    pesos = [1] * m
    h = K.hvec(m, R, pesos)
    sizes = K.lineas_Q(rayos, ext)
    kmax = max(sizes) if sizes else 2
    ords = [orden] if orden else K.ordenes(rayos)
    fins = finales or list(range(kmax, 1, -1))
    for Wk in fins:
        nf = W + 1 - Wk  # pisos de N(1): masas W, ..., Wk
        for o in ords:
            t0 = time.time()
            r, pts = milp.buscar_pve(h, [1] * nf, tiempo=tiempo, piso0=list(o))
            print("   Wk", Wk, "orden", o, r, round(time.time() - t0, 1), flush=True)
            if r == "si":
                comps = comps_de_ideal(pts, [1] * nf)
                return Wk, comps
    return None


def verificar_i1_comps(m, R, p, comps, pesos_a=(1, 3, 7)):
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        h = K.hvec(m, R, pesos)
        taus = [a] + [1] * (len(comps) - 1)
        if not K.ventanas_ok(taus, comps):
            return False, "ventanas"
        ok, msg = K.verificar(taus, comps, h)
        if not ok:
            return False, "a=%d %s" % (a, msg)
    return True, "ok"
