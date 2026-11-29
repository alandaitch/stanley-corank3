"""Baldosas en el catalogo: pila fina con pared (conjetura de la pared en forma de pisos).

Uso: python3 exp_baldosas.py MMAX
Para cada perfil prueba cada orden de rayos distinto. Busca una grilla por bloque.
Verifica ventanas, cierre, pureza y funcion de Hilbert de la pila de N(a).
"""
import sys
import time

import base as B
import baldosas as T

K = B.K


def main():
    mmax = int(sys.argv[1])
    pf = B.catalogo_perfiles(mmax)
    t0 = time.time()
    tot = ok = mal = sin = 0
    sin_lista = []
    for (rayos, ext), (m, R, p) in sorted(pf.items()):
        if len(rayos) < 2:
            continue
        tot += 1
        hallado = None
        for orden in K.ordenes(rayos):
            bal = T.buscar_grillas(orden, list(ext))
            if bal is not None:
                hallado = (orden, bal)
                break
        if hallado is None:
            sin += 1
            sin_lista.append((rayos, ext))
            continue
        orden, bal = hallado
        U = T.marcas_de(bal)
        f = T.distancias(orden, U)
        if not T.histograma_ok(f, list(ext)):
            mal += 1
            print("HISTOGRAMA MAL", rayos, ext, flush=True)
            continue
        comps = T.pisos_de(orden, U)
        good, msg = T.verificar_pila(m, R, p, orden, comps)
        if good:
            ok += 1
        else:
            mal += 1
            print("PILA MAL", rayos, ext, orden, msg, flush=True)
    print("perfiles", tot, "con baldosas y pila verificada", ok, "mal", mal, "sin baldosas", sin,
          "seg", round(time.time() - t0, 1))
    for r in sin_lista[:25]:
        print("  sin:", r)


if __name__ == "__main__":
    main()
