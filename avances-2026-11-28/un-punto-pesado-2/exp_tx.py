"""Teorema TX (ranuras compuestas y deslizantes) en los perfiles del regimen duro donde falla T (registros/torres_grandes.json).

Ordenes: creciente y decreciente, y todos si hay a lo sumo 6.
Verifica el ideal hasta 30 puntos. Uso: python3 exp_tx.py
"""
import collections
import json

import grandes as G
import nucleo as K
import torres_ext as X


def main():
    sin = json.load(open("registros/torres_grandes.json"))["sin_T"]
    fam = {nom: (m, R) for nom, m, R in G.familia()}
    c = collections.Counter()
    fuera = []
    tipos_usados = collections.Counter()
    for i, d in enumerate(sin):
        m, R = fam[d["nom"]]
        p = d["p"]
        rayos, _ = K.perfil(m, R, p)
        et = [len(L) for L in R if p not in L]
        ords = K.ordenes(rayos)
        if len(ords) > 6:
            ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
        s = X.buscar_mixto(rayos, et, [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))])
        if s is None:
            c["sin TX"] += 1
            fuera.append(d)
            continue
        c["con TX"] += 1
        for v, n in s[1].items():
            if v[0] == "n":
                tipos_usados["deslizante" if v[2] and v[2][0] == "d" else "compuesta"] += n
        if m <= 30 and c["verificados"] + c["verificacion mala"] < 600:
            ok, msg = X.verificar_mixto(m, R, p, *s)
            c["verificados" if ok else "verificacion mala"] += 1
        if i % 200 == 0:
            print(i, dict(c), flush=True)
    print("RESUMEN", dict(c), "partes por ranura:", dict(tipos_usados))
    json.dump({"cuenta": dict(c), "sin_TX": fuera}, open("registros/tx_grandes.json", "w"), default=str)


if __name__ == "__main__":
    main()
