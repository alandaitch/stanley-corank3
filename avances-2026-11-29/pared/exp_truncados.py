"""Disenos transversales truncados: prueba de los teoremas en disenos exactos con rayos desiguales.

Uso: python3 exp_truncados.py Q1 Q2 ...
TD(t, q) afin con centro p. Se quitan r1 puntos del ultimo grupo y r2 del anteultimo.
Rayos: grupos de tamanos q, ..., q - r2, q - r1. Exteriores: bloques de t, t-1 y t-2 puntos. Casi sin rectas de dos puntos.
Anota que teoremas aplican. Si ninguno aplica, prueba las cintas y avisa.
"""
import itertools
import sys
import time

import base as B
import cintas as C
import cobertura_total as CT
sys.path.insert(0, B.UPP2)
import torres  # noqa: E402


def espacio(t, q, r1, r2):
    n, rr, c = torres.td_afin(t, q)
    quitar = set()
    for y in range(r1):
        quitar.add((t - 1) * q + y)
    for y in range(r2):
        quitar.add((t - 2) * q + y)
    cons = [x for x in range(n) if x not in quitar]
    idx = {x: i for i, x in enumerate(cons)}
    R = []
    for L in rr:
        L2 = tuple(sorted(idx[x] for x in L if x in idx))
        if len(L2) >= 2:
            R.append(L2)
    m = len(cons)
    cub = set()
    for L in R:
        cub.update(itertools.combinations(L, 2))
    R += [pq for pq in itertools.combinations(range(m), 2) if pq not in cub]
    return m, R, idx[c]


def main():
    qs = [int(x) for x in sys.argv[1:]]
    cuenta = {}
    sin = []
    tot = 0
    t0 = time.time()
    for q in qs:
        for t in range(4, q + 1):
            for r1 in range(0, q - 1):
                for r2 in sorted({0, min(r1, 1), min(r1, 2)}):
                    if r2 > r1:
                        continue
                    m, R, p = espacio(t, q, r1, r2)
                    tot += 1
                    ts = CT.teoremas(m, R, p)
                    clave = ",".join(sorted(ts)) if ts else "NINGUNO"
                    cuenta[clave] = cuenta.get(clave, 0) + 1
                    if not ts:
                        rayos, ext = B.perfil_completo(m, R, p)
                        sin.append((q, t, r1, r2, rayos, sorted(set(ext), reverse=True)))
    print("casos", tot, "seg", round(time.time() - t0, 1))
    for kk in sorted(cuenta, key=lambda z: -cuenta[z]):
        print("  %-28s %d" % (kk, cuenta[kk]))
    for r in sin:
        print("  sin teorema:", r)


if __name__ == "__main__":
    main()
