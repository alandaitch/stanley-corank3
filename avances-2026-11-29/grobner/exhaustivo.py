"""Barrido exhaustivo de cambios de coordenadas sobre F_q.

Todo cambio lineal sobre F_q equivale, modulo escalas diagonales y permutaciones
(que no cambian los ideales iniciales salvo renombrar variables), a un marco:
tres puntos independientes de PG(2,q). Se prueban todos, con todos los ordenes de grob.ORDENES.
Uso: python3 exhaustivo.py NOMBRE q 'vecs' 'pesos' [tipo]
"""
import itertools
import json
import sys
import time

from grob import Campo, Geo, Monos, defecto, det3, hvec_subsets, matroide, medir, todos_los_ordenes
from medir import puntos_pg


def barrer(q, vecs, a, tipo="K", limite=170):
    F = Campo(q)
    g = Geo(len(vecs), matroide(F, vecs), a)
    h = hvec_subsets(g)
    d = g.n - 3
    MN = Monos(d + 1)
    P = puntos_pg(F)
    ORD = todos_los_ordenes(d)
    t0 = time.time()
    tot = 0
    puros = 0
    marcos_puros = []
    dmin = None
    completo = True
    for T in itertools.combinations(range(len(P)), 3):
        b = [P[i] for i in T]
        if det3(F, *b) == 0:
            continue
        if time.time() - t0 > limite:
            completo = False
            break
        res, hil = medir(F, g, vecs, b, tipo, ordenes=ORD, MN=MN)
        assert hil[:d + 1] == h and hil[d + 1] == 0, (hil, h)
        tot += 1
        k = sum(1 for (pu, S) in res.values() if pu)
        dd = min(defecto(S, d) for (pu, S) in res.values())
        dmin = dd if dmin is None else min(dmin, dd)
        if k:
            puros += 1
            if len(marcos_puros) < 5:
                marcos_puros.append(b)
    return {"q": q, "vecs": vecs, "a": a, "big": g.big, "n": g.n, "h": h, "marcos": tot, "ordenes": len(ORD),
            "marcos_con_puro": puros, "defecto_min": dmin, "completo": completo,
            "ejemplos": marcos_puros, "seg": round(time.time() - t0, 1)}


if __name__ == "__main__":
    nom, q, vecs, a = sys.argv[1], int(sys.argv[2]), json.loads(sys.argv[3]), json.loads(sys.argv[4])
    tipo = sys.argv[5] if len(sys.argv) > 5 else "K"
    vecs = [tuple(v) for v in vecs]
    r = barrer(q, vecs, a, tipo)
    r["nombre"] = nom
    print(json.dumps(r))
    with open("exhaustivo.jsonl", "a") as fo:
        fo.write(json.dumps(r) + "\n")
