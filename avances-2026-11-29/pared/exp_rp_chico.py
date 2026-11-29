"""Sondeo: criterio de filas (RP) por programacion entera en el catalogo chico.

Uso: python3 exp_rp_chico.py MMAX TIEMPO
Solo mira perfiles con alguna exterior de cuatro o mas puntos.
Prueba orden creciente y decreciente de los rayos.
"""
import sys
import time

import base as B
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    mmax, tiempo = int(sys.argv[1]), float(sys.argv[2])
    pf = B.catalogo_perfiles(mmax)
    duros = {k: v for k, v in pf.items() if k[1] and k[1][0] >= 4}
    print("perfiles", len(pf), "con exterior >= 4:", len(duros), flush=True)
    res = {"cre": 0, "dec": 0, "ninguno": []}
    t0 = time.time()
    for (rayos, ext), (m, R, p) in sorted(duros.items()):
        b = B.b_de(list(ext))
        ok = {}
        for nom, o in (("cre", tuple(sorted(rayos))), ("dec", tuple(sorted(rayos, reverse=True)))):
            if len(o) < 2:
                continue
            st, f = buscar_marcas(o, b, tiempo=tiempo)
            ok[nom] = st
            if st == "si":
                good, msg = B.filas_ok(o, f, b)
                assert good, (o, msg)
                res[nom] += 1
        if "si" not in ok.values():
            res["ninguno"].append((rayos, ext, ok))
            print("SIN RP", rayos, ext, ok, flush=True)
    print("creciente", res["cre"], "decreciente", res["dec"], "ninguno", len(res["ninguno"]),
          "seg", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
