"""Experimento 7: con la forma Gprimero, que primer centro sirve.

Tabula exitos por rango del primer centro y rango del companero x0 del punto mas pesado.
Uso: python3 exp_gprimero.py pruebas semilla forma
"""
import random
import sys

from bloques import PorBloques, orden_r1, tabla_rectas
from nucleo import ag23, fano, pesos, sts13


def main():
    pruebas, semilla, forma = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(semilla)
    for nombre, (m, R) in (("fano", fano()), ("ag23", ag23()), ("sts13", sts13())):
        otros = tabla_rectas(m, R)
        tab = {}
        sin = 0
        for i in range(pruebas):
            a = pesos(m, rng, rng.choice(["casi", "perm", "ancho", "pot"]))
            if len(set(a)) < m:
                continue
            r = sorted(range(m), key=lambda x: -a[x])
            rk = {p: i for i, p in enumerate(r)}
            alguno = False
            for p in range(m):
                h = r[0] if p != r[0] else r[1]
                x0 = otros[p][h][0]
                B = PorBloques(m, R, a, orden_r1(m, R, a, p), modo=forma, limite=500000)
                try:
                    ok = B.resolver() is not None
                except TimeoutError:
                    ok = False
                alguno = alguno or ok
                k = (rk[p], rk[x0])
                t = tab.setdefault(k, [0, 0])
                t[0] += 1
                t[1] += ok
            sin += not alguno
        print(nombre, forma, "instancias sin ningun primero:", sin)
        for rp in range(m):
            print("  primero rango", rp, " ".join("x0=%d:%d/%d" % (rx, tab[(rp, rx)][0] - tab[(rp, rx)][1], tab[(rp, rx)][0])
                                                for rx in range(m) if (rp, rx) in tab), flush=True)


if __name__ == "__main__":
    main()
