# ejemplos.py
# Comprueba los ejemplos del informe con las definiciones de nucleo.py.
# Hasta 8 letras en la palabra nueva usa la fuerza bruta de la definicion literal.
# Con mas letras usa la busqueda con poda de nucleo.py y revisa cada
# continuacion hallada con la definicion literal de transicion.
# Uso: python3 -B ejemplos.py

from nucleo import (continuaciones, continuaciones_literal, leer, texto,
                    transicion, viva, viva_literal)

LITERAL_MAX = 8


def conts(D, m, parejas):
    if m <= LITERAL_MAX:
        return continuaciones_literal(D, m, parejas)
    out = continuaciones(D, m, parejas)
    for E in out:
        assert transicion(D, E, m - 1)
    return out


def es_viva(D, m, parejas):
    if m <= LITERAL_MAX:
        return viva_literal(D, m, parejas)
    return viva(D, m, parejas)


def dos_pasos(nombre, C, c, w1, w0):
    """Cuenta las continuaciones de C en W_{c-1} y las vivas en W_c."""
    C = leer(C)
    bs = conts(C, c - 1, w1)
    vivas = [B for B in bs if es_viva(B, c, w0)]
    tipo = "falla de dos pasos" if bs and not vivas else ("sin continuacion" if not bs else "con continuacion viva")
    print("%s: C = %s; W_{c-1} con %s; W_c con %s" % (nombre, texto(C), w1, w0))
    print("   continuaciones: %d; vivas: %d; %s" % (len(bs), len(vivas), tipo))
    for B in bs[:8]:
        print("     B = %s" % texto(B))
    return bs, vivas


def un_paso(nombre, B, m, w0):
    B = leer(B)
    v = es_viva(B, m, w0)
    print("%s: B = %s; W_c con %s: %s" % (nombre, texto(B), w0, "viva" if v else "muerta"))
    return v


def main():
    print("== Ejemplos de la nota ==")
    v = un_paso("limite (a)", "[0 4] 2 3 [1 5]", 7, [(0, 1), (2, 3)]); assert not v
    v = un_paso("limite (a)", "[1 4] 2 3 0 [5 6]", 8, [(0, 1), (2, 3)]); assert not v
    v = un_paso("limite (a)", "[4 5] 0 2 3 1 [6 7]", 9, [(0, 1), (2, 3)]); assert not v
    v = un_paso("limite (b)", "2 [0 1] 4 3", 6, [(2, 3), (4, 5)]); assert not v
    v = un_paso("limite (c)", "0 8 [1 2] [3 4] [5 6] 7", 10, [(0, 7), (8, 9)]); assert not v
    v = un_paso("limite (d)", "0 [1 5] 3 4 [2 6]", 8, [(1, 2), (3, 4)]); assert v
    assert transicion(leer("0 [1 5] 3 4 [2 6]"), leer("5 [1 2] 6 7 [3 4] 0"), 7)
    print("limite (d): 0 [1 5] 3 4 [2 6] -> 5 [1 2] 6 7 [3 4] 0 vale")
    bs, vivas = dos_pasos("letra no borrable, c = 10", "0 2 5 6 3 4 1 7", 10, [(0, 4), (5, 6)], [(0, 1), (2, 3)])
    assert len(bs) == 4 and not vivas
    bs, vivas = dos_pasos("la misma C sin la letra 7, c = 9", "0 2 5 6 3 4 1", 9, [(0, 4), (5, 6)], [(0, 1), (2, 3)])
    assert len(bs) == 0
    bs, vivas = dos_pasos("dato de c = 11", "[0 8] 1 3 5 6 7 2 4", 11, [(2, 5), (6, 7)], [(1, 2), (3, 4)])
    assert len(bs) == 4 and not vivas

    print("== Ejemplos del revisor ==")
    # Objecion 1: una falla con la pareja {u,v} en W_{c-2}, con c = 7.
    bs, vivas = dos_pasos("falla con una pareja en W_5", "[0 1] 2 3 4", 7, [(0, 4), (1, 5)], [(0, 1), (2, 3)])
    assert bs and not vivas
    # Hecho 2 sin "z suelta en W_c".
    v = un_paso("Hecho 2 sin hipotesis", "0 2 1", 4, [(0, 1), (2, 3)]); assert not v
    v = un_paso("Hecho 2 sin hipotesis, sin la letra 0", "1 0", 3, [(1, 2)]); assert v
    # Teorema B con tres parejas en W_c.
    bs, vivas = dos_pasos("tres parejas en W_6", "0 1 2 3", 6, [(3, 4)], [(0, 3), (1, 4), (2, 5)])
    assert bs and not vivas
    bs, vivas = dos_pasos("tres parejas en W_7 y tres en W_6", "2 0 1 3 4", 7, [(0, 1), (2, 4), (3, 5)], [(0, 4), (1, 5), (2, 3)])
    assert bs and not vivas
    # Insertar una letra en una falla.
    bs, vivas = dos_pasos("falla de c = 7", "0 1 2 3 4", 7, [(0, 4), (1, 5)], [(0, 1), (2, 3)])
    assert bs and not vivas
    bs, vivas = dos_pasos("la misma con una letra liviana al principio", "0 1 2 3 4 5", 8, [(1, 5), (2, 6)], [(1, 2), (3, 4)])
    assert vivas
    # Limite (f): partir una pareja de W_{c-1}.
    bs, vivas = dos_pasos("la falla de c = 7 con W_6 sin la pareja {0,4}", "0 1 2 3 4", 7, [(1, 5)], [(0, 1), (2, 3)])
    assert vivas
    # Muertas con pareja liviana y sin letra pesada.
    v = un_paso("pareja liviana, y = c-2", "2 4 [0 1] 5 3", 7, [(2, 3), (4, 5)]); assert not v
    # Limite (a): parejas con otra letra liviana, que no es u ni v.
    v = un_paso("pareja con una letra mas liviana que u", "[0 5] 1 3 4 [2 6]", 8, [(1, 2), (3, 4)]); assert not v
    v = un_paso("pareja con una letra entre u y v", "[0 5] 3 4 2 [1 6]", 8, [(0, 2), (3, 4)]); assert not v
    # Limite (a): de donde salen los dos primeros ejemplos.
    bs, vivas = dos_pasos("falla nueva de c = 10 (Once puntos)", "1 2 5 6 3 4 0 7", 10, [(1, 4), (5, 6)], [(0, 1), (2, 3)])
    assert bs and not vivas
    nucleos = sorted(set(texto([b for b in B if b not in ((7,), (8,))]) for B in bs))
    print("   continuaciones sin las letras 7 y 8: %s" % "; ".join(nucleos))
    assert "[1 4] 2 3 0 [5 6]" in nucleos
    print("todos los ejemplos coinciden")


main()
