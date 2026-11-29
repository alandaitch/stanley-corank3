"""Criterio M en los perfiles del regimen duro donde falla el teorema T.

Uso: python3 exp_marcas.py SEMILLA N
Toma N perfiles al azar de registros/torres_grandes.json (sin_T), reconstruye la geometria,
busca marcas con orden decreciente y creciente, verifica el ideal hasta 30 puntos.
Guarda las filas halladas para estudiar su forma.
"""
import json
import random
import sys
import time

import grandes as G
import nucleo as K
import torres_flex as T
from marcas_milp import buscar_marcas, verificar_marcas


def main():
    sem, N = int(sys.argv[1]), int(sys.argv[2])
    sin = json.load(open("registros/torres_grandes.json"))["sin_T"]
    rng = random.Random(sem)
    rng.shuffle(sin)
    fam = {nom: (m, R) for nom, m, R in G.familia()}
    res = {"si": 0, "no": [], "?": [], "verif_mal": [], "certificados": []}
    for d in sin[:N]:
        m, R = fam[d["nom"]]
        p = d["p"]
        rayos, _ = K.perfil(m, R, p)
        b = T.b_de([len(L) for L in R if p not in L])
        t0 = time.time()
        est = None
        for o in (tuple(sorted(rayos, reverse=True)), tuple(sorted(rayos))):
            st, f = buscar_marcas(o, b, tiempo=60)
            if st == "si":
                est = "si"
                ok, msg = verificar_marcas(m, R, p, o, f) if m <= 30 else (True, "sin verificar")
                if not ok:
                    res["verif_mal"].append(d)
                res["certificados"].append({"nom": d["nom"], "p": p, "orden": o,
                                            "filas": [sorted(e) for e in f]})
                break
            est = st if est != "?" else est
        if est == "si":
            res["si"] += 1
        else:
            res[est].append(d)
            print(est, d["nom"], p, rayos, flush=True)
        print(d["nom"], p, rayos, est, round(time.time() - t0, 1), flush=True)
    print("RESUMEN si", res["si"], "no", len(res["no"]), "indeciso", len(res["?"]),
          "verif mal", len(res["verif_mal"]))
    json.dump(res, open("registros/marcas_%d.json" % sem, "w"), default=str)


if __name__ == "__main__":
    main()
