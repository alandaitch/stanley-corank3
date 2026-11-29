"""Prueba del lema de separacion y del teorema mixto.

Uso: python3 prueba_mixto.py LIMITE [filtro]
Recorre los espacios de grandes.py y el catalogo. Toma pares (N, p) con algun rayo unitario
y algun rayo de dos o mas puntos. Arma el certificado mixto y verifica el ideal contra h.
"""
import sys
import time

import base as B
import mixto as M
sys.path.insert(0, B.UPP2)
import grandes as G  # noqa: E402


def correr(nom, m, R, vistos, cuenta, verificar=True):
    for p in range(m):
        rayos, ext = B.perfil_completo(m, R, p)
        if (rayos, ext) in vistos or len(rayos) < 2:
            continue
        vistos.add((rayos, ext))
        if rayos[0] != 1 or rayos[-1] == 1:
            continue
        cuenta["tot"] += 1
        r = M.mixto(m, R, p)
        if r is None:
            continue
        orden, filas = r
        good, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
        if good and verificar:
            good, msg = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 3))
        if good:
            cuenta["ok"] += 1
            if max(ext) >= 4:
                cuenta["ok4"] += 1
        else:
            cuenta["mal"] += 1
            print("MAL", nom, p, rayos, msg, flush=True)


def main():
    lim = int(sys.argv[1])
    filtro = sys.argv[2] if len(sys.argv) > 2 else ""
    vistos = set()
    cuenta = {"tot": 0, "ok": 0, "ok4": 0, "mal": 0}
    t0 = time.time()
    for mm in range(5, 11):
        for big in B.K.catalogo(mm):
            R = B.K.rectas_completas(mm, big)
            correr("cat%d" % mm, mm, R, vistos, cuenta)
    print("catalogo:", cuenta, "seg", round(time.time() - t0, 1), flush=True)
    cuenta2 = {"tot": 0, "ok": 0, "ok4": 0, "mal": 0}
    for nom, m, R in G.familia():
        if m > lim or filtro not in nom:
            continue
        correr(nom, m, R, vistos, cuenta2)
    print("grandes:", cuenta2, "seg", round(time.time() - t0, 1), flush=True)


if __name__ == "__main__":
    main()
