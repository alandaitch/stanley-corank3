# Uso: python3 -B nucleos.py [cmax]
#   Familia del Teorema T′: W_{c-1} con a lo sumo una pareja y W_c con exactamente tres.
#   Parte 1: busca en Python los casos de c = 6 sin cadena desde U_0. Los llama núcleos.
#   Parte 2: para cada c de 7 a cmax (por omisión 9) arma los casos que se reducen a un núcleo.
#            Un caso así es un núcleo con c-6 letras genéricas agregadas.
#            Decide en Python, lista por lista, si hay cadena U_j -> B -> E.
#   Todo caso de la familia sin cadena desde U_0 se reduce a un núcleo (Proposición R).
#   Entonces la parte 2 da la cuenta de casos sin cadena desde U_0. Se compara con el programa en C++.
#   La búsqueda es la del módulo definiciones. Recorre todas las B con U_j -> B. No usa el programa en C++.
# Programa propio del revisor. Solo usa la biblioteca estándar.

import sys
from itertools import combinations

from definiciones import (emparejamientos, lista_universal, iter_continuaciones, continuaciones,
                          compatible, irreducible, transicion)


def tiene_cadena(c, p1, p2, j):
    """Devuelve una cadena (B, E) desde U_j, o None. Recorre todas las B con U_j -> B."""
    U = lista_universal(c, j)
    for B in iter_continuaciones(U, c - 1, p1):
        E = continuaciones(B, c, p2)
        if E is not None:
            assert transicion(U, B, c - 2) and transicion(B, E, c - 1)
            return (B, E)
    return None


def agregar_genericas(nucleo, c, G):
    """Núcleo de c = 6 con las letras genéricas G (letras bajas del caso nuevo) agregadas."""
    p1, p2 = nucleo
    bajas = [x for x in range(0, c - 3) if x not in G]       # lugares de las letras 0, 1, 2
    assert len(bajas) == 3
    nombre = {0: bajas[0], 1: bajas[1], 2: bajas[2], 3: c - 3, 4: c - 2, 5: c - 1}
    q1 = tuple(sorted(tuple(sorted(nombre[x] for x in p)) for p in p1))
    q2 = tuple(sorted(tuple(sorted(nombre[x] for x in p)) for p in p2))
    return q1, q2


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    print("== Parte 1: casos de c = 6 sin cadena desde U_0 ==")
    nucleos = []
    total = 0
    for p1 in emparejamientos(5, 0, 1):
        for p2 in emparejamientos(6, 3, 3):
            total += 1
            assert irreducible(6, p1, p2)
            if tiene_cadena(6, p1, p2, 0) is None:
                nucleos.append((p1, p2))
    print("casos con c = 6: %d; sin cadena desde U_0: %d" % (total, len(nucleos)))
    for (p1, p2) in nucleos:
        listas = "".join("1" if tiene_cadena(6, p1, p2, j) else "0" for j in range(4))
        print("   W_5=%s W_6=%s compatible=%s listas con cadena=%s" % (list(p1), list(p2), compatible(6, p1, p2), listas))
    print("== Parte 2: núcleos con letras genéricas agregadas ==")
    print("c | casos que se reducen a un núcleo | sin cadena desde U_0 | compatibles entre esos | sin cadena desde ninguna lista | primera lista con cadena: casos")
    for c in range(7, cmax + 1):
        casos = 0
        sin_u0 = 0
        sin_u0_comp = 0
        sin_ninguna = 0
        primera = {}
        vistos = set()
        for nucleo in nucleos:
            for G in combinations(range(0, c - 3), c - 6):
                q1, q2 = agregar_genericas(nucleo, c, set(G))
                assert (q1, q2) not in vistos
                vistos.add((q1, q2))
                casos += 1
                j0 = None
                for j in range(0, c - 2):
                    if tiene_cadena(c, q1, q2, j) is not None:
                        j0 = j
                        break
                if j0 is None:
                    sin_ninguna += 1
                else:
                    primera[j0] = primera.get(j0, 0) + 1
                if j0 != 0:
                    sin_u0 += 1
                    sin_u0_comp += compatible(c, q1, q2)
        print("%2d | %4d | %4d | %4d | %d | %s" % (c, casos, sin_u0, sin_u0_comp, sin_ninguna, dict(sorted(primera.items()))))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
