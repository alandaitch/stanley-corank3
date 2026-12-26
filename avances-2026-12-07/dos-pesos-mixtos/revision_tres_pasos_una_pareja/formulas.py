# formulas.py
# Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
#
# Compara la cuenta directa de base.cpp con una fórmula cerrada.
# La fórmula no usa ninguna búsqueda. Sale de contar a mano:
#   f(n) = palabras de n letras con a lo sumo dos parejas
#        = 1 + C(n,2) + C(n,2) C(n-2,2) / 2.
#   Parejas {p,q} con p < q <= c-3: C(c-2,2).
#   Palabras W_{c-1}: f(c-1).
#   Palabras W_c sin la pareja {p,q}: f(c) - 1 - C(c-2,2).
#   Listas de un caso: 2^p.
# Lee directa.log y directa11.log. Suma las corridas repartidas de un mismo c.
#
# Uso: python3 -B formulas.py

import re
import sys
from math import comb


def f(n):
    return 1 + comb(n, 2) + comb(n, 2) * comb(n - 2, 2) // 2


def casos(c):
    return comb(c - 2, 2) * f(c - 1) * (f(c) - 1 - comb(c - 2, 2))


def listas(c):
    por_p = sum((c - 3 - p) * 2 ** p for p in range(c - 3))
    return por_p * f(c - 1) * (f(c) - 1 - comb(c - 2, 2))


def leer(nombre):
    """Suma por c los totales de un registro de base.cpp con modo=todo."""
    tot = {}
    c = None
    try:
        lineas = open(nombre, encoding="utf-8").read().split("\n")
    except FileNotFoundError:
        return tot
    for ln in lineas:
        m = re.match(r"c=(\d+) modo=(\w+) ", ln)
        if m:
            c = int(m.group(1))
            assert m.group(2) == "todo", ln
            assert "excl=0" in ln and "orden=crec" in ln and "compat=0" in ln, ln
            continue
        m = re.match(r"\s+total casos=(\d+) listas=(\d+) sin_cadena=(\d+)", ln)
        if m:
            a = tot.setdefault(c, [0, 0, 0, 0])
            a[0] += int(m.group(1))
            a[1] += int(m.group(2))
            a[2] += int(m.group(3))
            a[3] += 1
    return tot


def main():
    tot = leer("directa.log")
    for c, v in leer("directa11.log").items():
        assert c not in tot
        tot[c] = v
    if not tot:
        print("faltan directa.log y directa11.log")
        return 1
    bien = True
    sc = sl = 0
    for c in sorted(tot):
        a, b, sin, partes = tot[c]
        ok = (a == casos(c) and b == listas(c) and sin == 0)
        bien = bien and ok
        print("c = %2d: casos = %d (fórmula %d); listas = %d (fórmula %d); "
              "sin cadena = %d; corridas = %d; %s"
              % (c, a, casos(c), b, listas(c), sin, partes,
                 "bien" if ok else "DIFIERE"))
        if c <= 10:
            sc += a
            sl += b
    print("suma hasta c = 10: casos = %d; listas = %d" % (sc, sl))
    print("formulas.py: %s" % ("todo bien." if bien else "HAY DIFERENCIAS."))
    return 0 if bien else 1


if __name__ == "__main__":
    sys.exit(main())
