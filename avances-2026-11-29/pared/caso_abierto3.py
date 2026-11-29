"""Caso PG(2,9)[41], p = 32: criterio de filas por programa entero y verificacion del ideal.

Uso: python3 caso_abierto3.py TIEMPO
"""
import pickle
import sys
import time

import base as B
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    tiempo = float(sys.argv[1])
    m, R, p = pickle.load(open("registros/caso_abierto.pkl", "rb"))
    rayos, ext = B.perfil_completo(m, R, p)
    b = B.b_de(list(ext))
    for o in (tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))):
        t0 = time.time()
        st, filas = buscar_marcas(o, b, tiempo=tiempo)
        print("orden", o, "estado", st, round(time.time() - t0, 1), flush=True)
        if st == "si":
            print("  filas:", B.filas_ok(o, filas, b), flush=True)
            print("  ideal:", B.verificar_ideal(m, R, p, o, filas, pesos_a=(1, 2)), flush=True)
            pickle.dump((o, [sorted(f) for f in filas]), open("registros/caso_abierto_filas.pkl", "wb"))
            for y, f in enumerate(filas):
                prev, comp = 0, []
                for e in sorted(f):
                    comp.append(e - prev)
                    prev = e
                print("  %2d" % y, comp)
            break


if __name__ == "__main__":
    main()
