"""Teorema T en grandes.py, solo perfiles con al menos tres rayos de 3 o mas puntos.

Ordenes: creciente y decreciente. Programa entero con 5 segundos.
Verifica el ideal hasta 30 puntos. Uso: python3 torres_grandes.py
"""
import collections
import json

import grandes as G
import nucleo as K
import torres_flex as T


def main():
    vistos = set()
    cuenta = collections.Counter()
    sin = []
    for nom, m, R in G.familia():
        for p in range(m):
            rayos, ext = K.perfil(m, R, p)
            et = tuple(sorted((len(L) for L in R if p not in L), reverse=True))
            if (rayos, et) in vistos:
                continue
            vistos.add((rayos, et))
            if sum(1 for g in rayos if g >= 3) < 3:
                cuenta["menos de tres rayos grandes"] += 1
                continue
            ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
            b = T.b_de(list(et))
            sol = None
            for o in ords:
                n = T.ranuras(o, b, tiempo=5)
                if n is not None:
                    sol = (o, n)
                    break
            if sol is None:
                cuenta["sin T"] += 1
                sin.append({"nom": nom, "p": p, "rayos": rayos, "ext": ext})
                print("SIN T", nom, p, rayos, flush=True)
                continue
            cuenta["con T"] += 1
            if m <= 30:
                ok, msg = T.verificar(m, R, p, *sol, pesos_a=(1, 3))
                cuenta["verificados" if ok else "verificacion mala"] += 1
        print(nom, dict(cuenta), flush=True)
    print("RESUMEN", dict(cuenta))
    json.dump({"cuenta": dict(cuenta), "sin_T": sin}, open("registros/torres_grandes.json", "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
