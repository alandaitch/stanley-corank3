# Uso: ./cadenas ... cadenas | python3 -B verificar.py tmin tmax kmin kmax cmin cmax casos [filtro] [modo] [alcance]
#   Los seis primeros argumentos y «casos» son los mismos que recibió ./cadenas (ver cadenas.cpp).
#   casos    irr o todos
#   filtro   todo (por omisión) o compat
#   modo     conjuntos (por omisión; definición literal con conjuntos) o rapido (máscaras de bits)
#   alcance  completo (por omisión): enumera la familia y exige el mismo conjunto de casos
#            parcial: la entrada es una parte de la familia; solo revisa cadenas y da sumas
#            esperado: no lee la entrada; da las cuentas y sumas de la enumeración propia
# Lee por la entrada estándar las líneas  c;P1;P2;compat;jbits;bbits;j;B;E.
# Hace tres cosas, sin usar nada del programa en C++:
#   1. Enumera por su cuenta los casos de la familia y compara el conjunto con el de la entrada.
#   2. Revisa que B y E sean disposiciones de W_{c-1} y de W_c.
#   3. Revisa U_j -> B y B -> E con la definición de transición.
# La «suma» de cada c es una suma de resúmenes de los casos, módulo 2^64. No depende del orden.
# Sirve para comparar una corrida repartida en partes con la enumeración propia.
# Solo usa la biblioteca estándar.

import sys
import hashlib
from collections import Counter

from definiciones import (emparejamientos, es_disposicion, lista_universal, transicion,
                          transicion_r, irreducible, compatible)

MOD = 1 << 64


def texto_emp(p):
    return ",".join("%d-%d" % par for par in p)


def resumen(c, p1, p2):
    s = "%d;%s;%s" % (c, texto_emp(p1), texto_emp(p2))
    return int.from_bytes(hashlib.blake2b(s.encode(), digest_size=8).digest(), "big")


def familia(c, tmin, tmax, kmin, kmax, casos):
    """Pares (W_{c-1}, W_c) de la familia. Con casos = irr, solo los irreducibles:
    toda letra de 0 a c-4 está en alguna pareja de W_{c-1} o de W_c.
    Para no recorrer todos los pares, agrupa las W_c por las letras bajas que cubren."""
    E1 = emparejamientos(c - 1, tmin, tmax)
    E2 = emparejamientos(c, kmin, kmax)
    if casos != "irr":
        for p1 in E1:
            for p2 in E2:
                yield p1, p2
        return
    bajas = frozenset(range(0, c - 3))
    por_cub = {}
    for p2 in E2:
        cub = frozenset(x for par in p2 for x in par) & bajas
        por_cub.setdefault(cub, []).append(p2)
    for p1 in E1:
        falta = bajas - frozenset(x for par in p1 for x in par)
        for cub, lista in por_cub.items():
            if falta <= cub:
                for p2 in lista:
                    assert irreducible(c, p1, p2)
                    yield p1, p2


def leer_emp(s):
    if not s:
        return ()
    return tuple(tuple(int(x) for x in p.split("-")) for p in s.split(","))


def leer_disp(s):
    if not s:
        return []
    return [tuple(int(x) for x in b.split("-")) for b in s.split(" ")]


def main():
    a = sys.argv[1:]
    tmin, tmax, kmin, kmax, cmin, cmax = (int(x) for x in a[:6])
    casos = a[6]
    filtro = a[7] if len(a) > 7 else "todo"
    modo = a[8] if len(a) > 8 else "conjuntos"
    alcance = a[9] if len(a) > 9 else "completo"
    trans = transicion if modo == "conjuntos" else transicion_r
    print("familia: t en [%d,%d], k en [%d,%d], c en [%d,%d], casos=%s, filtro=%s, modo=%s, alcance=%s"
          % (tmin, tmax, kmin, kmax, cmin, cmax, casos, filtro, modo, alcance))

    # 1. enumeración propia
    por_c_esp = Counter()
    suma_esp = Counter()
    if alcance != "parcial":
        for c in range(max(3, cmin), cmax + 1):
            for p1, p2 in familia(c, tmin, tmax, kmin, kmax, casos):
                if filtro == "compat" and not compatible(c, p1, p2):
                    continue
                por_c_esp[c] += 1
                suma_esp[c] = (suma_esp[c] + resumen(c, p1, p2)) % MOD
        print("enumeración propia: c | casos | suma")
        for c in range(max(3, cmin), cmax + 1):
            print("  %2d | %8d | %016x" % (c, por_c_esp[c], suma_esp[c]))
        print("  total | %d" % sum(por_c_esp.values()))
        if alcance == "esperado":
            return

    vistos = set()
    por_c = Counter()
    suma = Counter()
    con_u0 = Counter()
    con_otra = Counter()
    sin_cadena = Counter()
    sin_u0 = Counter()
    por_tk = Counter()
    revisadas = 0
    ejemplos_sin = []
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
        j = int(campos[6])
        assert tmin <= len(p1) <= tmax and kmin <= len(p2) <= kmax
        assert all(0 <= x < y <= c - 2 for x, y in p1) and all(0 <= x < y <= c - 1 for x, y in p2)
        assert list(p1) == sorted(p1) and list(p2) == sorted(p2)
        if casos == "irr":
            assert irreducible(c, p1, p2)
        clave = (c, p1, p2)
        r = resumen(c, p1, p2)
        assert r * 32 + c not in vistos, "caso repetido: %r" % (clave,)
        vistos.add(r * 32 + c)
        assert comp == compatible(c, p1, p2), "compatibilidad distinta: %r" % (clave,)
        assert len(jbits) == c - 2
        por_c[c] += 1
        suma[c] = (suma[c] + r) % MOD
        por_tk[(c, len(p1), len(p2))] += 1
        if jbits[0] == "0":
            sin_u0[c] += 1
        if j < 0:
            sin_cadena[c] += 1
            if len(ejemplos_sin) < 5:
                ejemplos_sin.append(clave)
            continue
        B = leer_disp(campos[7])
        E = leer_disp(campos[8])
        assert jbits[j] == "1"
        assert 0 <= j <= c - 3
        assert es_disposicion(B, c - 1, p1), "B no es disposición: %s" % linea
        assert es_disposicion(E, c, p2), "E no es disposición: %s" % linea
        U = lista_universal(c, j)
        assert sorted(x for b in U for x in b) == list(range(c - 2))
        assert trans(U, B, c - 2), "falla U_j -> B: %s" % linea
        assert trans(B, E, c - 1), "falla B -> E: %s" % linea
        revisadas += 1
        if j == 0:
            con_u0[c] += 1
        else:
            con_otra[c] += 1

    if alcance == "completo":
        for c in range(max(3, cmin), cmax + 1):
            assert por_c[c] == por_c_esp[c] and suma[c] == suma_esp[c], \
                "el conjunto de casos difiere en c=%d" % c
        print("la enumeración propia coincide con la entrada: %d casos" % sum(por_c_esp.values()))
    print("entrada: c | casos | suma | cadena desde U_0 | cadena solo desde otra U_j | sin cadena hallada | U_0 sin cadena")
    for c in range(max(3, cmin), cmax + 1):
        print("  %2d | %8d | %016x | %8d | %7d | %7d | %7d"
              % (c, por_c[c], suma[c], con_u0[c], con_otra[c], sin_cadena[c], sin_u0[c]))
    print("  total | %d | | %d | %d | %d | %d" % (sum(por_c.values()), sum(con_u0.values()),
                                                 sum(con_otra.values()), sum(sin_cadena.values()),
                                                 sum(sin_u0.values())))
    print("cadenas revisadas con la definición de transición (%s): %d, sin fallas" % (modo, revisadas))
    print("casos por (c, parejas de W_{c-1}, parejas de W_c):")
    for clave in sorted(por_tk):
        print("  c=%d t=%d k=%d: %d" % (clave + (por_tk[clave],)))
    if ejemplos_sin:
        print("ejemplos sin cadena hallada:", ejemplos_sin)


if __name__ == "__main__":
    main()
