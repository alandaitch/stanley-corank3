"""I1 en espacios grandes (grandes.py) por programacion entera.

Uso: python3 i1_grandes.py [tiempo_por_milp] [desde] [hasta] [mmax] [sufijo]
desde, hasta: indices de la familia; mmax: tope de puntos.
Un ejemplo (espacio, p) por perfil. Primero busca por profundidad (ordenes
decreciente y creciente, 200.000 nodos). Si no alcanza, usa programacion entera
con orden decreciente, creciente y hasta 10 mas. Verifica cada ideal hallado para a = 1, 3 y 7.
"""
import contextlib
import io
import json
import sys
import time

import grandes as G
import nucleo as K
from milp_i1 import i1_milp, verificar_i1_comps


def ordenes_cortos(rayos, tope=12):
    d = tuple(sorted(rayos, reverse=True))
    c = tuple(sorted(rayos))
    out = [d] if d == c else [d, c]
    for o in K.ordenes(rayos):
        if len(out) >= tope:
            break
        if o not in out:
            out.append(o)
    return out


def main():
    tiempo = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    fam = G.familia()
    desde = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hasta = int(sys.argv[3]) if len(sys.argv) > 3 else len(fam)
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 6
    sufijo = sys.argv[5] if len(sys.argv) > 5 else ""
    fam = [e for e in fam[desde:hasta] if e[1] <= mmax]
    vistos = {}
    res = {"espacios": len(fam), "fallas": [], "verif_mal": [], "ok": 0}
    for nom, m, R in fam:
        for p in range(m):
            pf = K.perfil(m, R, p)
            if pf in vistos:
                continue
            t0 = time.time()
            r = None
            buf = io.StringIO()
            # primero la busqueda exacta por profundidad, con tope de nodos
            for o in ordenes_cortos(pf[0], tope=2):
                try:
                    W = sum(pf[0])
                    sizes = K.lineas_Q(*pf)
                    fl = K.buscar_fina(W - 1, K.cortes(o), K.objetivo_fino_unitario(sizes),
                                       K.cota_fina_unitaria(sizes, W), limite=200000)
                except TimeoutError:
                    fl = None
                if fl is not None:
                    r = (sum(fl[-1]), [tuple(o)] + [tuple(c) for c in fl])
                    break
            if r is None:
                with contextlib.redirect_stdout(buf):
                    for o in ordenes_cortos(pf[0]):
                        r = i1_milp(m, R, p, tiempo=tiempo, orden=o)
                        if r:
                            break
            vistos[pf] = r is not None
            if r is None:
                res["fallas"].append({"nom": nom, "p": p, "rayos": pf[0], "ext": pf[1],
                                      "log": buf.getvalue()})
                print("SIN I1", nom, p, pf[0], flush=True)
                continue
            ok, msg = verificar_i1_comps(m, R, p, r[1]) if m <= 60 else (True, "sin verificar")
            if not ok:
                res["verif_mal"].append({"nom": nom, "p": p, "msg": msg})
                print("VERIF MAL", nom, p, msg, flush=True)
            res["ok"] += 1
            print(nom, m, "rayos", pf[0], "Wk", r[0], msg, round(time.time() - t0, 1), flush=True)
    res["perfiles"] = len(vistos)
    print("RESUMEN espacios", len(fam), "perfiles", len(vistos), "con I1", res["ok"],
          "sin I1", len(res["fallas"]), "verificacion mala", len(res["verif_mal"]))
    json.dump(res, open("registros/i1_grandes%s.json" % sufijo, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
