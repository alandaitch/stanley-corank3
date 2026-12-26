# prop_q.py
# Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
#
# Comprueba la Proposición Q con la definición literal, caso por caso.
# Recorre todo caso (c, p, q, W_{c-1}, W_c) con a lo sumo dos parejas por
# palabra. No pide el punto 3: la Proposición Q no lo usa.
# Para cada letra genérica z y cada lista ordenada L_S:
#   1. Quita z de L_S y baja los rótulos. Tiene que quedar la lista
#      ordenada del caso menor.
#   2. Busca una cadena L' -> B' -> E' en el caso menor.
#   3. Sube los rótulos. Toma Q_0: los bloques anteriores al lugar de z.
#      Recorre todo servidor Q_1 de Q_0 en B' y todo servidor Q_2 de Q_1
#      en E'. Pone z después de cada uno, como dice el corolario del Lema H.
#   4. Revisa L_S -> B -> E con la definición literal.
# Hace lo mismo con la letra c-3, si no es q y está suelta arriba. La nota
# no cuenta esa letra como genérica.
#
# Uso: python3 -B prop_q.py [cmax]     (por defecto 7)

import sys
import time

from definiciones import (transicion, es_disposicion, lista_ordenada,
                          emparejamientos, prefijos, sirve, buscar_cadena)


def bajar(x, z):
    return x if x < z else x - 1


def subir(x, z):
    return x if x < z else x + 1


def bajar_parejas(w, z):
    return tuple(sorted((bajar(a, z), bajar(b, z)) for a, b in w))


def letras(w):
    return set(x for pr in w for x in pr)


_memo = {}


def cadena_del_caso_menor(c, p, q, S, w1, w2):
    k = (c, p, q, tuple(S), w1, w2)
    if k not in _memo:
        L = lista_ordenada(c, p, q, S)
        _memo[k] = buscar_cadena(L, c - 1, w1, c, w2)
    return _memo[k]


def insertar(D, Q, z):
    """D con el bloque z justo después del prefijo Q."""
    cur = set()
    if cur == set(Q):
        return [(z,)] + list(D)
    for i, b in enumerate(D):
        cur |= set(b)
        if cur == set(Q):
            return list(D[:i + 1]) + [(z,)] + list(D[i + 1:])
    raise ValueError("Q no es un prefijo")


def revisar(c, p, q, w1, w2, z, cuentas, nombre):
    """Una letra z de un caso. Devuelve False si algo no vale."""
    p2, q2 = bajar(p, z), bajar(q, z)
    w1m, w2m = bajar_parejas(w1, z), bajar_parejas(w2, z)
    for Sm in range(1 << p):
        S = [x for x in range(p) if Sm >> x & 1]
        L = lista_ordenada(c, p, q, S)
        # paso 1
        Lq = [tuple(bajar(x, z) for x in b) for b in L if b != (z,)]
        S2 = [bajar(x, z) for x in S if x != z]
        assert Lq == lista_ordenada(c - 1, p2, q2, S2), (c, p, q, S, z)
        cuentas[nombre + ": listas"] += 1
        # paso 2
        r = cadena_del_caso_menor(c - 1, p2, q2, S2, w1m, w2m)
        if r is None:
            cuentas[nombre + ": sin cadena en el caso menor"] += 1
            continue
        B1, E1 = r
        Bs = [tuple(subir(x, z) for x in b) for b in B1]
        Es = [tuple(subir(x, z) for x in b) for b in E1]
        Ls = [b for b in L if b != (z,)]
        # paso 3
        Q0 = set()
        for b in L:
            if b == (z,):
                break
            Q0 |= set(b)
        assert insertar(Ls, Q0, z) == L
        servidores1 = [V for V in prefijos(Bs) if sirve(V, Q0, c - 2)]
        assert servidores1
        for Q1 in servidores1:
            B = insertar(Bs, Q1, z)
            assert es_disposicion(B, c - 1, w1)
            assert transicion(L, B, c - 2), (c, p, q, S, z, w1, w2)
            servidores2 = [V for V in prefijos(Es) if sirve(V, Q1, c - 1)]
            assert servidores2
            for Q2 in servidores2:
                E = insertar(Es, Q2, z)
                assert es_disposicion(E, c, w2)
                assert transicion(B, E, c - 1), (c, p, q, S, z, w1, w2)
                cuentas[nombre + ": cadenas armadas y revisadas"] += 1


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    t0 = time.time()
    for c in range(5, cmax + 1):
        cuentas = {}
        for nombre in ("genérica", "letra c-3"):
            for cola in (": listas", ": sin cadena en el caso menor",
                         ": cadenas armadas y revisadas"):
                cuentas[nombre + cola] = 0
        casos = 0
        con_generica = 0
        E1 = emparejamientos(c - 1, 0, 2)
        E2 = emparejamientos(c, 0, 2)
        for p in range(0, c - 3):
            for q in range(p + 1, c - 2):
                for w1 in E1:
                    l1 = letras(w1)
                    for w2 in E2:
                        casos += 1
                        ocupadas = l1 | letras(w2) | {p, q}
                        gen = [z for z in range(0, c - 3) if z not in ocupadas]
                        if gen:
                            con_generica += 1
                        for z in gen:
                            revisar(c, p, q, w1, w2, z, cuentas, "genérica")
                        if q != c - 3 and (c - 3) not in ocupadas:
                            revisar(c, p, q, w1, w2, c - 3, cuentas, "letra c-3")
        print("c = %d: casos = %d; con letra genérica = %d" % (c, casos, con_generica))
        for k in sorted(cuentas):
            print("  %s = %d" % (k, cuentas[k]))
        print("  seg = %.0f" % (time.time() - t0))
        sys.stdout.flush()
    print("prop_q.py: todo bien.")


if __name__ == "__main__":
    main()
