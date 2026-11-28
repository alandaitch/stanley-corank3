"""Conjetura I1 canonica: rayos decrecientes, piso 1 de Q = encogimiento, masa final 2.

Encogimiento: rayos >= 3 sueltan una unidad (el ultimo pierde una); rayos de 2 se parten.

Uso: python3 canonica.py MMAX [enc_fin2 | enc | fin2]
Si ningun rayo tiene 3 o mas puntos, el piso 1 de Q es libre.
"""
import json
import sys

import nucleo as K
from hipotesis_i1 import prueba


def main():
    mmax = int(sys.argv[1])
    modo = sys.argv[2] if len(sys.argv) > 2 else "enc_fin2"
    fin = 2 if "fin2" in modo else None
    vistos, fallas, n = set(), [], 0
    for m in range(4, mmax + 1):
        for big in K.catalogo(m):
            R = K.rectas_completas(m, big)
            for p in range(m):
                pf = K.perfil(m, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                rayos, ext = pf
                if all(g == 1 for g in rayos) and sum(rayos) in ext:
                    continue
                n += 1
                dec = [tuple(sorted(rayos, reverse=True))]
                enc = ("enc" in modo) and any(g >= 3 for g in rayos)
                if not prueba(rayos, ext, dec, fin=fin, encoge=enc):
                    fallas.append({"m": m, "big": big, "p": p, "rayos": rayos, "ext": ext})
        print(m, "perfiles", n, "fallas", len(fallas), flush=True)
    print(fallas[:10])
    json.dump({"perfiles": n, "fallas": fallas}, open("registros/canonica_%s_m%d.json" % (modo, mmax), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
