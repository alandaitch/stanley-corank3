"""Prueba del teorema de las cintas en familias con nombre. Verifica cada ideal contra h."""
import sys
import time

import base as B
import cintas as C
sys.path.insert(0, B.UPP2)
import grandes as G  # noqa: E402


def main():
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    filtro = sys.argv[2] if len(sys.argv) > 2 else ""
    vistos = set()
    tot = ok = 0
    for nom, m, R in G.familia():
        if "[" in nom or m > lim or filtro not in nom:
            continue
        for p in range(m):
            rayos, ext = B.perfil_completo(m, R, p)
            if (nom, rayos, ext) in vistos or len(rayos) < 2:
                continue
            vistos.add((nom, rayos, ext))
            tot += 1
            t0 = time.time()
            r = C.buscar(rayos, ext)
            if r is None:
                print("SIN CINTAS", nom, "p=%d" % p, rayos, sorted(set(ext), reverse=True), flush=True)
                continue
            o, filas, n, x = r
            good, msg = B.verificar_ideal(m, R, p, o, filas)
            ok += good
            print("ok" if good else "MAL", nom, "p=%d" % p, "orden", o, "franjas", n, "x", x,
                  round(time.time() - t0, 1), flush=True)
    print("RESUMEN casos", tot, "con cintas y verificados", ok)


if __name__ == "__main__":
    main()
