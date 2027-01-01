# Uso: python3 -B consecuencias.py
#   Parte 1: Proposición U de la nota anterior, que usan las Consecuencias 8, 9 y 10.
#            Toda disposición C_0 de W_{c-3} cumple C_0 -> U_j, con todo emparejamiento de W_{c-3}.
#   Parte 2: Consecuencia 8 armada entera en casos chicos: C_0 -> U_0 -> B -> E.
#   Parte 3: los ejemplos del texto (§6 y §7), por fuerza bruta con la definición literal.
#   Parte 4: el marco abstracto. «Con a lo sumo una pareja en W_c, toda B continúa»,
#            también con palabras no compatibles.
# Programa propio del revisor. Solo usa la biblioteca estándar.

from definiciones import (emparejamientos, disposiciones, lista_universal, transicion, viva,
                          iter_continuaciones, continuaciones, compatible, es_disposicion)


def cadenas_bruta(c, p1, p2, j):
    """Todas las cadenas U_j -> B -> E por fuerza bruta literal."""
    U = lista_universal(c, j)
    out = []
    for B in disposiciones(c - 1, p1):
        if not transicion(U, B, c - 2):
            continue
        for E in disposiciones(c, p2):
            if transicion(B, E, c - 1):
                out.append((B, E))
    return out


def parte1():
    print("== Parte 1: Proposición U ==")
    for c in range(4, 10):
        n = 0
        for mu in emparejamientos(c - 3):
            for C0 in disposiciones(c - 3, mu):
                for j in range(0, c - 2):
                    assert transicion(C0, lista_universal(c, j), c - 3)
                    n += 1
        print("c=%d: %d pares (C_0, U_j), todos con transición" % (c, n))


def parte2():
    print("== Parte 2: Consecuencia 8 armada entera ==")
    for c in range(4, 7):
        casos = 0
        cadenas = 0
        C0s = [C0 for mu in emparejamientos(c - 3) for C0 in disposiciones(c - 3, mu)]
        for p1 in emparejamientos(c - 1, 0, 2):
            for p2 in emparejamientos(c, 0, 2):
                U0 = lista_universal(c, 0)
                hallada = None
                for B in iter_continuaciones(U0, c - 1, p1):
                    E = continuaciones(B, c, p2)
                    if E is not None:
                        hallada = (B, E)
                        break
                assert hallada is not None, "caso sin cadena desde U_0"
                B, E = hallada
                assert es_disposicion(B, c - 1, p1) and es_disposicion(E, c, p2)
                assert transicion(U0, B, c - 2) and transicion(B, E, c - 1)
                for C0 in C0s:
                    assert transicion(C0, U0, c - 3)
                    cadenas += 1
                casos += 1
        print("c=%d: %d casos, %d disposiciones C_0, %d cadenas C_0 -> U_0 -> B -> E revisadas"
              % (c, casos, len(C0s), cadenas))


def parte3():
    print("== Parte 3: ejemplos del texto, por fuerza bruta ==")
    # §6: c=6, W_5 con {3,4}, W_6 con {0,3},{1,4},{2,5}
    c, p1, p2 = 6, ((3, 4),), ((0, 3), (1, 4), (2, 5))
    por_j = [len(cadenas_bruta(c, p1, p2, j)) for j in range(c - 2)]
    print("§6, c=6, W_5={3,4}, W_6={0,3},{1,4},{2,5}: cadenas desde U_0..U_3:", por_j)
    assert por_j[0] == 0 and por_j[1] > 0
    B = [(0,), (3, 4), (1,), (2,)]
    E = [(0, 3), (1, 4), (2, 5)]
    assert transicion(lista_universal(6, 1), B, 4) and transicion(B, E, 5)
    print("   la cadena del texto U_1 -> 0,[3 4],1,2 -> [0 3],[1 4],[2 5] es correcta")
    # Dato del revisor: el ejemplo del §6 con la letra genérica 0 agregada. Es un caso con c=7.
    c, p1, p2 = 7, ((4, 5),), ((1, 4), (2, 5), (3, 6))
    assert compatible(c, p1, p2)
    por_j = [len(cadenas_bruta(c, p1, p2, j)) for j in range(c - 2)]
    print("§6 con una letra genérica, c=7, W_6={4,5}, W_7={1,4},{2,5},{3,6}: cadenas desde U_0..U_4:", por_j,
          "; el par es compatible")
    assert por_j[0] == 0 and sum(por_j) > 0
    # Dato del revisor: quitar la letra genérica 3 de este caso da un caso sin cadena desde U_0.
    c, p1, p2 = 7, ((2, 5),), ((0, 5), (1, 6), (2, 4))
    por_j = [len(cadenas_bruta(c, p1, p2, j)) for j in range(c - 2)]
    sin3 = [len(cadenas_bruta(6, ((2, 4),), ((0, 4), (1, 5), (2, 3)), j)) for j in range(4)]
    print("c=7, W_6={2,5}, W_7={0,5},{1,6},{2,4}: cadenas desde U_0..U_4:", por_j,
          "; sin la letra genérica 3 (c=6): cadenas desde U_0..U_3:", sin3)
    assert por_j[0] > 0 and sin3[0] == 0
    # §7 (a): c=8, W_7 con {0,3},{1,4},{2,5}, W_8 con {4,5},{6,7}
    c, p1, p2 = 8, ((0, 3), (1, 4), (2, 5)), ((4, 5), (6, 7))
    assert compatible(c, p1, p2)
    conts = [sum(1 for B in disposiciones(c - 1, p1) if transicion(lista_universal(c, j), B, c - 2))
             for j in range(c - 2)]
    print("§7 (a), c=8, W_7={0,3},{1,4},{2,5}: continuaciones B de U_0..U_5:", conts, "; el par es compatible")
    assert sum(conts) == 0
    # §7 (b): c=6, W_5 con {0,2},{3,4}, W_6 con {0,3},{1,5},{2,4}
    c, p1, p2 = 6, ((0, 2), (3, 4)), ((0, 3), (1, 5), (2, 4))
    assert compatible(c, p1, p2)
    por_j = [len(cadenas_bruta(c, p1, p2, j)) for j in range(c - 2)]
    conts = [sum(1 for B in disposiciones(c - 1, p1) if transicion(lista_universal(c, j), B, c - 2))
             for j in range(c - 2)]
    print("§7 (b), c=6, W_5={0,2},{3,4}, W_6={0,3},{1,5},{2,4}: cadenas desde U_0..U_3:", por_j,
          "; continuaciones B:", conts, "; el par es compatible")
    assert sum(por_j) == 0


def parte4():
    print("== Parte 4: a lo sumo una pareja en la palabra nueva, marco abstracto ==")
    for m in range(1, 7):
        n = 0
        nc = 0
        for mu in emparejamientos(m):
            for nu in emparejamientos(m + 1, 0, 1):
                comp = compatible(m + 1, mu, nu)
                for B in disposiciones(m, mu):
                    assert viva(B, m + 1, nu), ("sin continuación", B, nu)
                    n += 1
                    nc += comp
        print("m=%d letras viejas: %d pares (B, palabra nueva); %d compatibles; todas las B continúan" % (m, n, nc))


if __name__ == "__main__":
    parte1()
    parte2()
    parte3()
    parte4()
