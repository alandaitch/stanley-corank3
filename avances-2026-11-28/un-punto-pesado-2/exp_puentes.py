"""Teorema TP (puentes) en las tres clases fuera de 10.1', T y TX', y en una muestra donde falla T.

Verifica cada certificado contra h (cierre, pureza, funcion de Hilbert).
Uso: python3 exp_puentes.py N
"""
import collections
import json
import random
import sys

import grandes as G
import nucleo as K
import puentes as P


def main():
    N = int(sys.argv[1])
    c = collections.Counter()
    casos = [(6, 7, [(1, 0, 0), (0, 1, 0)]), (6, 7, [(1, 0, 0), (0, 1, 0), (1, 1, 0)]),
             (5, 7, [(1, 0, 0)]), (3, 5, [(1, 0, 0)]), (4, 6, [(1, 0, 0)]), (5, 8, [(1, 0, 0)]),
             (6, 8, [(1, 0, 0)]), (4, 7, [(1, 0, 0)]), (3, 6, [(1, 0, 0)])]
    for mm, nn, inf in casos:
        m, R = G.grilla(mm, nn, inf)
        for p in range(mm * nn, m):
            r, e = K.perfil(m, R, p)
            et = [len(L) for L in R if p not in L]
            s = P.buscar(r, et, [tuple(sorted(r)), tuple(sorted(r, reverse=True))])
            v = P.verificar(m, R, p, *s, pesos_a=(1, 2)) if s else None
            print("grilla%dx%d+%d p=%d" % (mm, nn, len(inf), p), r, "TP" if s else "-", v, flush=True)
            c["grillas con TP" if s else "grillas sin TP"] += 1
            if v and v[0]:
                c["verificados"] += 1
            elif v:
                c["verificacion mala"] += 1
    sin = json.load(open("registros/torres_grandes.json"))["sin_T"]
    random.Random(11).shuffle(sin)
    fam = {nom: (m, R) for nom, m, R in G.familia()}
    k = 0
    for d in sin:
        m, R = fam[d["nom"]]
        if m > 30:
            continue
        k += 1
        if k > N:
            break
        p = d["p"]
        r, e = K.perfil(m, R, p)
        et = [len(L) for L in R if p not in L]
        s = P.buscar(r, et, [tuple(sorted(r)), tuple(sorted(r, reverse=True))], tiempo=30)
        if s:
            ok, msg = P.verificar(m, R, p, *s, pesos_a=(1, 2))
            c["muestra con TP"] += 1
            c["verificados" if ok else "verificacion mala"] += 1
            if not ok:
                print("MAL", d["nom"], p, r, msg, flush=True)
        else:
            c["muestra sin TP"] += 1
    print("RESUMEN", dict(c))


if __name__ == "__main__":
    main()
