"""Lee la forma de un certificado de filas hallado por programacion entera.

Uso: python3 leer_forma.py "3,3,3,4,4" "5*6,4*9,2*1" [tiempo]
Imprime cada fila como composicion, de abajo hacia arriba, con los bordes de rango.
"""
import sys

import base as B
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    orden = tuple(int(x) for x in sys.argv[1].split(","))
    ext = []
    for tok in sys.argv[2].split(","):
        l, c = tok.split("*")
        ext += [int(l)] * int(c)
    tiempo = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    b = B.b_de(ext)
    st, filas = buscar_marcas(orden, b, tiempo=tiempo)
    print("orden", orden, "b", b, "estado", st)
    if st != "si":
        return
    ok, msg = B.filas_ok(orden, filas, b)
    print("control", ok, msg)
    W = sum(orden)
    h = [sum(orden[:j]) for j in range(len(orden))]
    bordes = sorted(W - h[j] - orden[j] for j in range(1, len(orden)))
    for y, ends in enumerate(filas):
        comp, prev, txt = [], 0, ""
        for e in sorted(ends):
            w = e - prev
            txt += ("|" if prev in bordes and prev else " ") + str(w)
            prev = e
        print("%2d" % y, txt)


if __name__ == "__main__":
    main()
