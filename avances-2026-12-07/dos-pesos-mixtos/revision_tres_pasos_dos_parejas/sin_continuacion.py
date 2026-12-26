# Uso: python3 -B sin_continuacion.py [cmax] [parejas]
#   Para cada c de 5 a cmax (por omisión 9) y cada palabra W_{c-1} con «parejas» parejas
#   (por omisión 3), cuenta las listas universales U_j con alguna continuación B.
#   Recorre TODAS las disposiciones B de W_{c-1} y usa la definición de transición.
#   Con c <= 8 usa la forma literal con conjuntos; con c mayor, la forma con bits.
#   Da las palabras W_{c-1} en las que ninguna lista universal tiene continuación.
#   En esas palabras ningún caso tiene cadena, con cualquier W_c.
# Programa propio del revisor. Solo usa la biblioteca estándar.

import sys
from collections import Counter

from definiciones import (emparejamientos, disposiciones, lista_universal, transicion,
                          transicion_r)


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    t = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    for c in range(5, cmax + 1):
        if 2 * t > c - 1:
            continue
        tr = transicion if c <= 8 else transicion_r
        Us = [lista_universal(c, j) for j in range(c - 2)]
        malas = []
        total = 0
        por_cantidad = Counter()
        for p1 in emparejamientos(c - 1, t, t):
            total += 1
            con = 0
            Bs = disposiciones(c - 1, p1)
            for U in Us:
                if any(tr(U, B, c - 2) for B in Bs):
                    con += 1
            por_cantidad[con] += 1
            if con == 0:
                malas.append(p1)
        print("c=%d: %d palabras W_%d con %d parejas; en %d ninguna lista universal tiene continuación"
              % (c, total, c - 1, t, len(malas)))
        print("   palabras por cantidad de listas con continuación:", dict(sorted(por_cantidad.items())))
        for p1 in malas[:8]:
            print("   sin continuación:", list(p1))
        if len(malas) > 8:
            print("   ... y %d más" % (len(malas) - 8))


if __name__ == "__main__":
    main()
