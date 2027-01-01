# Uso: ./cadenas tmin tmax kmin kmax cmin cmax casos todas tabla [filtro] | python3 -B cruce.py [ejemplos]
#   Cruza el buscador en C++ con una búsqueda en Python que usa la definición literal.
#   Lee líneas  c;P1;P2;compat;jbits;bbits  (salida «tabla» con listas = todas).
#   Para cada caso y cada lista U_j recalcula dos datos:
#     bbits: ¿U_j tiene alguna continuación B?  Recorre TODAS las disposiciones B de W_{c-1}.
#     jbits: ¿hay cadena U_j -> B -> E?
#   Un sí se respalda con una cadena revisada con la definición literal.
#   Un no se confirma por fuerza bruta: todas las B y todas las E, con la definición literal.
#   Con el argumento «ejemplos» lista los casos sin cadena desde ninguna lista.
# Sirve para familias chicas (c <= 8 con pocas disposiciones). Solo usa la biblioteca estándar.

import sys
from collections import Counter

from definiciones import (disposiciones, lista_universal, transicion, viva, continuaciones,
                          compatible)


def leer_emp(s):
    if not s:
        return ()
    return tuple(tuple(int(x) for x in p.split("-")) for p in s.split(","))


def main():
    listar = len(sys.argv) > 1 and sys.argv[1] == "ejemplos"
    cache_B = {}      # (c, p1, j) -> lista de B con U_j -> B (fuerza bruta literal)
    cache_viva = {}   # (c, B, p2) -> bool
    casos = Counter()
    compat = Counter()
    sin_u0 = Counter()
    sin_u0_c = Counter()
    sin_ninguna = Counter()
    sin_ninguna_c = Counter()
    sin_b = Counter()
    sin_b_c = Counter()
    positivos = 0
    negativos = 0
    brutas = 0
    ejemplos = []
    for linea in sys.stdin:
        linea = linea.rstrip("\n")
        if not linea or linea.startswith("#"):
            continue
        campos = linea.split(";")
        c = int(campos[0])
        p1 = leer_emp(campos[1])
        p2 = leer_emp(campos[2])
        comp = campos[3] == "1"
        jbits = campos[4]
        bbits = campos[5]
        assert comp == compatible(c, p1, p2)
        mis_j = ""
        mis_b = ""
        for j in range(c - 2):
            U = lista_universal(c, j)
            clave = (c, p1, j)
            if clave not in cache_B:
                cache_B[clave] = [B for B in disposiciones(c - 1, p1) if transicion(U, B, c - 2)]
            Bs = cache_B[clave]
            mis_b += "1" if Bs else "0"
            hallada = False
            for B in Bs:
                cv = (c, tuple(B), p2)
                if cv not in cache_viva:
                    E = continuaciones(B, c, p2)
                    if E is not None:
                        assert transicion(B, E, c - 1)      # definición literal
                        cache_viva[cv] = True
                    else:
                        # confirmación por fuerza bruta: ninguna E sirve
                        assert not any(transicion(B, E2, c - 1) for E2 in disposiciones(c, p2))
                        brutas += 1
                        cache_viva[cv] = False
                if cache_viva[cv]:
                    hallada = True
                    break
            mis_j += "1" if hallada else "0"
            if hallada:
                positivos += 1
            else:
                negativos += 1
        assert mis_j == jbits, "jbits distinto en %s: propio %s" % (linea, mis_j)
        assert mis_b == bbits, "bbits distinto en %s: propio %s" % (linea, mis_b)
        casos[c] += 1
        if comp:
            compat[c] += 1
        if mis_j[0] == "0":
            sin_u0[c] += 1
            if comp:
                sin_u0_c[c] += 1
        if "1" not in mis_j:
            sin_ninguna[c] += 1
            if comp:
                sin_ninguna_c[c] += 1
            ejemplos.append((c, p1, p2, comp, mis_b))
        if "1" not in mis_b:
            sin_b[c] += 1
            if comp:
                sin_b_c[c] += 1
    print("cruce con la definición literal: %d respuestas sí y %d respuestas no; todas coinciden con el programa en C++"
          % (positivos, negativos))
    print("pares (B, palabra W_c) sin continuación confirmados por fuerza bruta: %d" % brutas)
    print("c | casos | compatibles | sin cadena desde U_0 (compat.) | sin cadena desde ninguna (compat.) | ninguna lista con continuación B (compat.)")
    for c in sorted(casos):
        print("%2d | %6d | %6d | %5d (%d) | %5d (%d) | %5d (%d)"
              % (c, casos[c], compat[c], sin_u0[c], sin_u0_c[c], sin_ninguna[c], sin_ninguna_c[c],
                 sin_b[c], sin_b_c[c]))
    if ejemplos:
        por_w = Counter()
        por_w_c = Counter()
        for (c, p1, p2, comp, mb) in ejemplos:
            por_w[(c, p1)] += 1
            if comp:
                por_w_c[(c, p1)] += 1
        print("palabras W_{c-1} entre los casos sin cadena desde ninguna lista: %d distintas" % len(por_w))
        for clave in sorted(por_w):
            print("   c=%d W_{c-1}=%s: %d casos, %d compatibles" % (clave[0], list(clave[1]), por_w[clave], por_w_c[clave]))
    if listar:
        print("casos sin cadena desde ninguna lista universal (c, W_{c-1}, W_c, compatible, bbits):")
        for e in ejemplos:
            print("  ", e)


if __name__ == "__main__":
    main()
