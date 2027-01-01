# ejemplos.py
# Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
#
# Revisa los ejemplos de la nota con la definición literal de
# definiciones.py. Revisa también los ejemplos nuevos del informe.
# Cada «sin cadena» y cada «sin continuación» sale de un recorrido completo.
#
# Uso: python3 -B ejemplos.py

import time

from definiciones import (transicion, es_disposicion, lista_ordenada, S_de,
                          emparejamientos, disposiciones,
                          buscar_continuaciones, tiene_continuacion,
                          buscar_cadena, ternas_de, es_sistema, txt)


def leer(s):
    """'[0 8] 1 2' -> [(0, 8), (1,), (2,)]"""
    r = []
    i = 0
    partes = s.replace("[", " [ ").replace("]", " ] ").split()
    while i < len(partes):
        if partes[i] == "[":
            j = partes.index("]", i)
            r.append(tuple(int(x) for x in partes[i + 1:j]))
            i = j + 1
        else:
            r.append((int(partes[i]),))
            i += 1
    return r


def todas_las_cadenas_fuerza_bruta(L, n1, par1, n2, par2):
    """Cuenta las cadenas L -> B -> E probando todo par (B, E)."""
    n = 0
    for B in disposiciones(n1, par1):
        if not transicion(L, B, n1 - 1):
            continue
        for E in disposiciones(n2, par2):
            if transicion(B, E, n2 - 1):
                n += 1
    return n


def parte_1():
    print("Parte 1. Ejemplo del §1 y cadenas del §7 (c = 11).")
    assert txt(lista_ordenada(11, 1, 8, [])) == "[1 8] 0 2 3 4 5 6 7"
    assert txt(lista_ordenada(11, 1, 8, [0])) == "0 [1 8] 2 3 4 5 6 7"
    print("  listas del §1: bien")
    cima = ((1, 2), (3, 4))
    casos = [
        (0, 8, [], ((1, 5), (6, 7)),
         "[0 8] 1 2 3 4 5 6 7", "[1 5] 0 2 3 4 8 [6 7] 9",
         "[1 2] 0 5 [3 4] 6 7 8 9 10"),
        (0, 8, [], ((2, 5), (6, 7)),
         "[0 8] 1 2 3 4 5 6 7", "[2 5] 0 1 3 4 8 [6 7] 9",
         "[1 2] 0 5 [3 4] 6 7 8 9 10"),
        (1, 8, [], ((1, 5), (6, 7)),
         "[1 8] 0 2 3 4 5 6 7", "[1 5] 0 2 3 4 8 [6 7] 9",
         "[1 2] 0 5 [3 4] 6 7 8 9 10"),
        (1, 8, [0], ((1, 5), (6, 7)),
         "0 [1 8] 2 3 4 5 6 7", "0 [1 5] 2 3 4 8 [6 7] 9",
         "0 [1 2] 5 [3 4] 6 7 8 9 10"),
    ]
    for p, q, S, w10, sL, sB, sE in casos:
        L, B, E = leer(sL), leer(sB), leer(sE)
        assert L == lista_ordenada(11, p, q, S)
        assert es_disposicion(L, 9, ((p, q),))
        assert es_disposicion(B, 10, w10)
        assert es_disposicion(E, 11, cima)
        assert transicion(L, B, 9)
        assert transicion(B, E, 10)
        assert (p, q) not in cima
        sist = es_sistema([ternas_de(((p, q),), 9), ternas_de(w10, 10),
                           ternas_de(cima, 11)])
        print("  W9={%d,%d} W10=%s S=%s: cadena bien; palabras compatibles: %s"
              % (p, q, w10, S, sist))
    # con p = 0 hay una sola lista; con p = 1 hay dos
    print("  listas de cada caso: 1, 1 y 2")


def parte_2():
    print("Parte 2. Límite (a): los dos casos excluidos de c = 7.")
    w5 = ((0, 1),)
    w7 = ((0, 1), (2, 3))
    L = leer("[0 1] 2 3 4")
    assert L == lista_ordenada(7, 0, 1, [])
    for w6 in (((0, 4), (1, 5)), ((0, 5), (1, 4))):
        n = todas_las_cadenas_fuerza_bruta(L, 6, w6, 7, w7)
        conts = list(buscar_continuaciones(L, 6, w6, 5))
        print("  W6=%s: cadenas desde [0 1] 2 3 4 = %d; continuaciones de la lista = %d"
              % (w6, n, len(conts)))
        assert n == 0
        sist = es_sistema([ternas_de(w5, 5), ternas_de(w6, 6), ternas_de(w7, 7)])
        assert not sist
        # toda disposición de W_4 llega en tres pasos
        total = 0
        sin = 0
        for par4 in emparejamientos(4):
            for D in disposiciones(4, par4):
                total += 1
                hay = False
                for C in buscar_continuaciones(D, 5, w5, 4):
                    if buscar_cadena(C, 6, w6, 7, w7) is not None:
                        hay = True
                        break
                if not hay:
                    sin += 1
        print("    disposiciones de W_4: %d; sin cadena de tres pasos: %d" % (total, sin))
        assert sin == 0


def parte_3():
    print("Parte 3. Límite (b): S sin ordenar, c = 8.")
    w6 = ((4, 5),)
    w7 = ((0, 1), (2, 3))
    w8 = ()
    mala = leer("0 2 3 1 [4 5]")
    assert es_disposicion(mala, 6, w6)
    D = leer("0 2 3 1 4")
    assert S_de(D, 4) == [0, 2, 3, 1]
    assert mala == lista_ordenada(8, 4, 5, [0, 1, 2, 3], orden_S=[0, 2, 3, 1])
    assert transicion(D, mala, 5)
    print("  D = 0 2 3 1 4 continúa en 0 2 3 1 [4 5]: bien")
    conts = list(buscar_continuaciones(mala, 7, w7, 6))
    vivas = [B for B in conts if tiene_continuacion(B, 8, w8, 7)]
    print("  0 2 3 1 [4 5]: continuaciones en W_7 = %d; con continuación en W_8 = %d"
          % (len(conts), len(vivas)))
    assert len(vivas) == 0
    buena = lista_ordenada(8, 4, 5, [0, 1, 2, 3])
    assert txt(buena) == "0 1 2 3 [4 5]"
    assert transicion(D, buena, 5)
    B = leer("[0 1] [2 3] 4 5 6")
    assert es_disposicion(B, 7, w7)
    assert transicion(buena, B, 6)
    E = None
    for E in buscar_continuaciones(B, 8, w8, 7):
        break
    assert E is not None and transicion(B, E, 7)
    print("  0 1 2 3 [4 5] -> [0 1] [2 3] 4 5 6 -> %s: bien" % txt(E))
    sist = es_sistema([ternas_de(w6, 6), ternas_de(w7, 7), ternas_de(w8, 8)])
    print("  palabras compatibles: %s" % sist)


def parte_4():
    print("Parte 4. Límite (c): dos parejas en W_{c-2}.")
    assert not tiene_continuacion(leer("0 2 1"), 4, ((0, 1), (2, 3)), 3)
    print("  c = 6, W_4 = {0,1},{2,3}, D = 0 2 1: sin continuación")
    for c in (6, 7, 8):
        pares = 0
        sin = 0
        for w in emparejamientos(c - 2, 2, 2):
            for par in emparejamientos(c - 3):
                for D in disposiciones(c - 3, par):
                    pares += 1
                    if not tiene_continuacion(D, c - 2, w, c - 3):
                        sin += 1
        print("  c = %d: pares = %d; sin continuación = %d" % (c, pares, sin))
        assert (pares, sin) == {6: (36, 2), 7: (990, 34), 8: (20250, 428)}[c]


def parte_5():
    print("Parte 5. Ejemplos nuevos del informe.")
    # (i) tres parejas en W_{c-1}, palabras compatibles, c = 7
    w5, w6, w7 = ((0, 1),), ((0, 3), (1, 4), (2, 5)), ()
    L = lista_ordenada(7, 0, 1, [])
    assert es_sistema([ternas_de(w5, 5), ternas_de(w6, 6), ternas_de(w7, 7)])
    conts = list(buscar_continuaciones(L, 6, w6, 5))
    n = todas_las_cadenas_fuerza_bruta(L, 6, w6, 7, w7)
    print("  (i) W5={0,1} W6={0,3},{1,4},{2,5} W7 sin parejas, lista %s: "
          "continuaciones = %d, cadenas = %d" % (txt(L), len(conts), n))
    assert n == 0
    # (ii) tres parejas en W_c, palabras compatibles, c = 6
    w4, w5, w6 = ((0, 1),), ((0, 2), (3, 4)), ((0, 3), (1, 5), (2, 4))
    L = lista_ordenada(6, 0, 1, [])
    assert es_sistema([ternas_de(w4, 4), ternas_de(w5, 5), ternas_de(w6, 6)])
    conts = list(buscar_continuaciones(L, 5, w5, 4))
    n = todas_las_cadenas_fuerza_bruta(L, 5, w5, 6, w6)
    print("  (ii) W4={0,1} W5={0,2},{3,4} W6={0,3},{1,5},{2,4}, lista %s: "
          "continuaciones = %d, cadenas = %d" % (txt(L), len(conts), n))
    assert n == 0
    # (iii) dos parejas en W_{c-2}: D con continuación y sin tres pasos, c = 8
    w6, w7 = ((0, 4), (1, 5)), ((0, 1), (2, 3))
    D = leer("0 1 2 3 4")
    assert es_sistema([ternas_de(w6, 6), ternas_de(w7, 7)])
    conts = list(buscar_continuaciones(D, 6, w6, 5))
    siguen = [C for C in conts if tiene_continuacion(C, 7, w7, 6)]
    print("  (iii) W5 sin parejas, D = 0 1 2 3 4, W6={0,4},{1,5}, W7={0,1},{2,3}: "
          "continuaciones de D = %d; con continuación en W_7 = %d"
          % (len(conts), len(siguen)))
    for C in conts:
        print("        C = %s" % txt(C))
    assert len(conts) > 0 and len(siguen) == 0
    # fuerza bruta de lo mismo
    n = 0
    for C in disposiciones(6, w6):
        if transicion(D, C, 5):
            for B in disposiciones(7, w7):
                if transicion(C, B, 6):
                    n += 1
    assert n == 0
    print("        fuerza bruta: cadenas D -> C -> B = %d" % n)
    # (iv) tres parejas en W_c: falla de dos pasos en un sistema, con dos
    # parejas en W_{c-2}. c = 8.
    w6, w7, w8 = ((0, 2), (1, 3)), ((0, 1), (2, 4), (3, 5)), ((0, 4), (1, 5), (2, 3))
    C = leer("[0 2] 4 5 [1 3]")
    assert es_disposicion(C, 6, w6)
    assert es_sistema([ternas_de(w6, 6), ternas_de(w7, 7), ternas_de(w8, 8)])
    conts = [B for B in disposiciones(7, w7) if transicion(C, B, 6)]
    vivas = [B for B in conts
             if any(transicion(B, E, 7) for E in disposiciones(8, w8))]
    print("  (iv) C = [0 2] 4 5 [1 3], W7={0,1},{2,4},{3,5}, W8={0,4},{1,5},{2,3}: "
          "continuaciones de C = %d; vivas = %d" % (len(conts), len(vivas)))
    assert len(conts) > 0 and len(vivas) == 0
    # (v) tres parejas en W_c: D sin cadena de tres pasos, en un sistema. c = 6.
    w4, w5, w6 = ((1, 2),), ((0, 1), (3, 4)), ((0, 4), (1, 3), (2, 5))
    D = leer("1 0 2")
    assert es_sistema([ternas_de(w4, 4), ternas_de(w5, 5), ternas_de(w6, 6)])
    n2 = 0
    n3 = 0
    for C in disposiciones(4, w4):
        if not transicion(D, C, 3):
            continue
        for B in disposiciones(5, w5):
            if not transicion(C, B, 4):
                continue
            n2 += 1
            for E in disposiciones(6, w6):
                if transicion(B, E, 5):
                    n3 += 1
    print("  (v) D = 1 0 2, W4={1,2}, W5={0,1},{3,4}, W6={0,4},{1,3},{2,5}: "
          "cadenas D -> C -> B = %d; cadenas de tres pasos = %d" % (n2, n3))
    assert n2 > 0 and n3 == 0
    # (vi) tres parejas en W_{c-1}: D sin cadena de dos pasos, en un sistema. c = 7.
    w5, w6 = ((3, 4),), ((0, 3), (1, 4), (2, 5))
    D = leer("0 1 2 3")
    assert es_sistema([ternas_de(w5, 5), ternas_de(w6, 6)])
    conts = [C for C in disposiciones(5, w5) if transicion(D, C, 4)]
    siguen = [C for C in conts
              if any(transicion(C, B, 5) for B in disposiciones(6, w6))]
    print("  (vi) D = 0 1 2 3, W5={3,4}, W6={0,3},{1,4},{2,5}: "
          "continuaciones de D = %d; con continuación en W_6 = %d"
          % (len(conts), len(siguen)))
    assert len(conts) > 0 and len(siguen) == 0
    # (vii) quitar una letra: D pierde la continuación. c = 7.
    w5 = ((0, 1), (2, 4))
    D = leer("0 2 1 3")
    assert tiene_continuacion(D, 5, w5, 4)
    assert not tiene_continuacion(leer("0 2 1"), 4, ((0, 1), (2, 3)), 3)
    print("  (vii) D = 0 2 1 3 continúa en W5={0,1},{2,4}; sin la letra 3 no continúa")


def parte_6():
    print("Parte 6. Proposición U' con la definición literal, en Python.")
    for c in range(4, 10):
        ternas = 0
        for par in emparejamientos(c - 3):
            for D in disposiciones(c - 3, par):
                for p in range(0, c - 3):
                    S = S_de(D, p)
                    for q in range(p + 1, c - 2):
                        ternas += 1
                        L = lista_ordenada(c, p, q, S)
                        assert es_disposicion(L, c - 2, ((p, q),))
                        assert transicion(D, L, c - 3), (c, p, q, D)
                        L2 = lista_ordenada(c, p, q, S, orden_S=S)
                        assert transicion(D, L2, c - 3), (c, p, q, D)
        print("  c = %d: ternas = %d; todas con D -> L_S" % (c, ternas))


if __name__ == "__main__":
    t0 = time.time()
    parte_1()
    parte_2()
    parte_3()
    parte_4()
    parte_5()
    parte_6()
    print("ejemplos.py: todo bien. seg=%.0f" % (time.time() - t0))
