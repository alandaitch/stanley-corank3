#!/usr/bin/env python3
"""Control de CRITERIO_DEL_ESQUELETO.md. Ningún humano revisó este programa.

Usa las definiciones literales de control_dos_parejas_medio.py: orden de Gale, servir y transición.

Uso:
  control_criterio_esqueleto.py 1 [cmax]     Parte 1: esqueletos cerrados, c = 7 a cmax (10 por omisión).
  control_criterio_esqueleto.py 2 c0 [v]     Parte 2: tipo T más una letra sobre r. c0 = 8 o 9. v: una sola ventana.
  control_criterio_esqueleto.py 3            Parte 3: tipo F más una letra.
  control_criterio_esqueleto.py 4 [cmax]     Parte 4: lema de rigidez, c = 5 a cmax (8 por omisión).
  control_criterio_esqueleto.py 5 c [res mod]  Parte 5: ventana apretada con una pareja anfitriona. c = 8 a 11.
  control_criterio_esqueleto.py 6            Parte 6: Lema U. W_{c-1} con a lo sumo una pareja. c = 6 a 8.

Una disposición es una lista de bloques. Un bloque es una máscara de bits.
"""
import itertools
import sys
import time
from collections import Counter

import control_dos_parejas_medio as k


def ventanas_esqueleto(c):
    """Ventanas con (K1) y (K2), sin parejas abajo y sin letras comunes: toda letra de 0 a c-3 es especial."""
    for u, v, x, y in itertools.combinations(range(c - 3), 4):
        W0 = ((u, v), (x, y))
        for W1 in k.emparejamientos(range(c - 1), 2):
            if not all(max(pr) > y for pr in W1):
                continue
            especiales = {z for w in (W1, W0) for pr in w for z in pr}
            if all(z in especiales for z in range(c - 2)):
                yield W1, W0


def estado(C, bl1, blE, c, viva):
    """'buena': hay cadena C -> B -> E. 'falla': hay continuación y ninguna es viva. 'sin': no hay continuación."""
    hay = False
    for B in k.continuaciones(list(C), bl1, c - 2):
        hay = True
        clave = tuple(B)
        if clave not in viva:
            viva[clave] = k.continuacion(B, blE, c - 1) is not None
        if viva[clave]:
            return "buena"
    return "falla" if hay else "sin"


def tipo(W1, W0, c):
    """Tipo de la ventana según sus letras especiales: T, L, F o None."""
    n = c - 2
    (u, v), (x, y) = W0
    especiales = {z for w in (W1, W0) for pr in w for z in pr} - {n}
    con_n = [pr for pr in W1 if n in pr]
    if con_n:
        r = min(con_n[0])
        (p, h), = [pr for pr in W1 if n not in pr]
        if r == max(especiales):
            return ("T", r, p, h)
        if {r, p} == {u, v} and especiales == {u, v, x, y, h}:
            return ("F", h)
        return None
    for A, O in (W1, W1[::-1]):
        if min(A) > max(O):
            return ("L", A[0], A[1], O[0], O[1])
    return None


def entre(pos, a, b, z):
    return min(pos[a], pos[b]) < pos[z] < max(pos[a], pos[b])


def patron(tp, W0, pos):
    """Predicción del Teorema del esqueleto: ¿la disposición es cerrada?"""
    if tp is None:
        return False
    if tp[0] == "T":
        _, r, p, h = tp
        return entre(pos, p, h, r)
    if tp[0] == "L":
        _, r1, r2, p, h = tp
        return entre(pos, p, h, r1) and entre(pos, p, h, r2)
    (u, v), (x, y) = W0
    t = tp[1]
    uv = (pos[u], pos[v]); xy = (pos[x], pos[y])
    return (max(uv) < min(xy) and max(xy) < pos[t]) or (min(uv) > max(xy) and min(xy) > pos[t])


def parte_1(cmax):
    print("Parte 1. Esqueletos: ventanas sin parejas abajo y con toda letra especial.")
    errores = 0
    for c in range(7, cmax + 1):
        t0 = time.time(); ct = Counter()
        for W1, W0 in ventanas_esqueleto(c):
            tp = tipo(W1, W0, c)
            nombre = tp[0] if tp else "otro"
            ct[("ventanas", nombre)] += 1
            bl1 = k.bloques(range(c - 1), W1); blE = k.bloques(range(c), W0)
            viva = {}
            for perm in itertools.permutations(range(c - 2)):
                pos = {z: i for i, z in enumerate(perm)}
                e = estado([1 << z for z in perm], bl1, blE, c, viva)
                ct[("disposiciones", nombre)] += 1
                if e != "buena":
                    ct[("cerradas", nombre, e)] += 1
                if (e != "buena") != patron(tp, W0, pos):
                    errores += 1
                    print("   ERROR", c, W1, W0, perm, e)
        print(f"  c={c}: {time.time() - t0:.0f} s")
        for clave in sorted(ct, key=str):
            print("     ", clave, ct[clave])
    print(f"  Errores de la Parte 1: {errores}")
    return errores


def sube(z, rango):
    return z + 1 if z >= rango else z


def sube_pares(W, rango):
    return tuple(tuple(sorted((sube(a, rango), sube(b, rango)))) for a, b in W)


def parte_2(c0, solo=None):
    print(f"Parte 2. Tipo T con una letra g sobre r. Esqueletos de c={c0}; ventana nueva con c={c0 + 1}.")
    c = c0 + 1; g = c - 3
    errores = 0; ct = Counter(); t0 = time.time(); numero = -1
    for W1v, W0v in ventanas_esqueleto(c0):
        tpv = tipo(W1v, W0v, c0)
        if not tpv or tpv[0] != "T":
            continue
        numero += 1
        if solo is not None and numero != solo:
            continue
        W1, W0 = sube_pares(W1v, c0 - 2), sube_pares(W0v, c0 - 2)
        _, r, p, h = tpv                      # r, p y h pesan menos que g: no cambian de rótulo
        assert tuple(sorted((r, c - 2))) in W1 and r == g - 1
        bl1 = k.bloques(range(c - 1), W1); blE = k.bloques(range(c), W0)
        viva = {}
        ct["ventanas"] += 1
        for perm in itertools.permutations(range(c - 2)):
            pos = {z: i for i, z in enumerate(perm)}
            e = estado([1 << z for z in perm], bl1, blE, c, viva)
            ct["disposiciones"] += 1
            if e != "buena":
                ct[("cerradas", e)] += 1
            if (e != "buena") != (entre(pos, p, h, r) and entre(pos, p, h, g)):
                errores += 1
                print("   ERROR", W1, W0, perm, e)
    print(f"  {time.time() - t0:.0f} s; {dict(ct)}")
    print(f"  Errores de la Parte 2 (c0={c0}, ventana {solo}): {errores}")
    return errores


def parte_3():
    print("Parte 3. Tipo F con una letra z no especial, de cada rango. Ventana nueva con c=8.")
    errores = 0
    for W1v, W0v in ventanas_esqueleto(7):
        tpv = tipo(W1v, W0v, 7)
        if not tpv or tpv[0] != "F":
            continue
        for rango in range(6):
            W1, W0 = sube_pares(W1v, rango), sube_pares(W0v, rango)
            bl1 = k.bloques(range(7), W1); blE = k.bloques(range(8), W0)
            viva = {}; ct = Counter()
            for perm in itertools.permutations(range(6)):
                ct[estado([1 << z for z in perm], bl1, blE, 8, viva)] += 1
            fuera = rango in (0, 1, 5)        # z más liviana que v, o más pesada que t
            if fuera and set(ct) != {"buena"}:
                errores += 1
            print(f"  W1={W1} W0={W0} rango de z={rango}: {dict(ct)}" + ("  (z fuera de (v, t): se pide todo 'buena')" if fuera else ""))
    print(f"  Errores de la Parte 3: {errores}")
    return errores


def lugar_de(disp, letra):
    """Lugar (contando letras, desde 1) de la primera letra del bloque que contiene a la letra, y tamaño del bloque."""
    lug = 0
    for b in disp:
        if b >> letra & 1:
            return lug + 1, b.bit_count()
        lug += b.bit_count()


def conjunto(disp, cuantas):
    """Unión de los bloques iniciales que suman 'cuantas' letras. None si 'cuantas' no es tamaño de prefijo."""
    acc = 0; lug = 0
    for b in disp:
        if lug == cuantas:
            return acc
        acc |= b; lug += b.bit_count()
    return acc if lug == cuantas else None


def parte_4(cmax):
    print("Parte 4. Lema de rigidez: W_{c-1} contiene a {m,n}; m es suelta en W_{c-2}.")
    errores = 0
    for c in range(5, cmax + 1):
        m, n = c - 3, c - 2
        ct = Counter(); t0 = time.time()
        for resto1 in k.emparejamientos(range(m)):
            W1 = resto1 + ((m, n),)
            bl1 = k.bloques(range(c - 1), W1)
            for W2 in k.emparejamientos(range(m)):
                bl2 = k.bloques(range(c - 2), W2)
                for C in itertools.permutations(bl2):
                    C = list(C)
                    i, _ = lugar_de(C, m)
                    for B in k.continuaciones(C, bl1, n):
                        j, tam = lugar_de(B, m)
                        assert tam == 2
                        Bj1 = conjunto(B, j - 1)
                        Cj1, Cj = conjunto(C, j - 1), conjunto(C, j)
                        if Cj1 is not None and Cj is not None:
                            ok = (i == j and Bj1 == Cj1); ct["genérico"] += 1
                        elif Cj is None:      # pareja de C en los lugares j y j+1: tipo alfa
                            ok = (i >= j + 2 and conjunto(C, j + 1) is not None and k.leq(Cj1, Bj1)); ct["alfa"] += 1
                        else:                 # pareja de C en los lugares j-1 y j: tipo beta
                            ok = (i <= j - 2 and conjunto(C, j - 2) is not None and k.leq(Bj1, Cj & ~(1 << m))); ct["beta"] += 1
                        if not ok:
                            errores += 1
                            print("   ERROR", c, W2, W1, k.texto(C), k.texto(B))
        print(f"  c={c}: {time.time() - t0:.0f} s; transiciones por tipo {dict(ct)}")
    print(f"  Errores de la Parte 4: {errores}")
    return errores


def ventanas_anfitriona(c):
    """Ventanas apretadas con (K1) y (K2), una sola pareja {a,b} abajo, y toda letra de 0 a c-4 especial o de {a,b}."""
    m, n = c - 3, c - 2
    for u, v, x, y in itertools.combinations(range(c - 3), 4):
        W0 = ((u, v), (x, y))
        for p, h in itertools.combinations(range(m), 2):
            if h <= y:
                continue
            W1 = ((p, h), (m, n))
            for a, b in itertools.combinations(range(m), 2):
                if all(z in (u, v, x, y, p, h, a, b) for z in range(m)):
                    yield ((a, b),), W1, W0


def parte_5(c, res=0, mod=1):
    print(f"Parte 5. Ventana apretada, una pareja anfitriona. c={c}, reparto {res} de {mod}.")
    m, n = c - 3, c - 2
    errores = 0; ct = Counter(); t0 = time.time()
    for numero, (W2, W1, W0) in enumerate(ventanas_anfitriona(c)):
        if numero % mod != res:
            continue
        ct["ventanas"] += 1
        (a, b), = W2; (p, h) = W1[0]
        bl2 = k.bloques(range(c - 2), W2); bl1 = k.bloques(range(c - 1), W1); blE = k.bloques(range(c), W0)
        viva = {}
        for C in itertools.permutations(bl2):
            pos = {z: i for i, blq in enumerate(C) for z in k.letras_de(blq)}
            if not entre(pos, p, h, m):
                continue
            antes = p if pos[p] < pos[m] else h          # e': la de {p,h} anterior a m
            despues = h if antes == p else p             # e: la posterior
            alfa = pos[a] < pos[m] and pos[antes] >= pos[a]      # anfitriona antes de m; e' en ella o entre ella y m
            beta = pos[a] > pos[m] and pos[despues] <= pos[a]    # la forma invertida
            e = estado(list(C), bl1, blE, c, viva)
            if alfa or beta:
                ct[("con el patrón", e)] += 1
                if e != "buena":
                    errores += 1
                    print("   ERROR", W2, W1, W0, k.texto(list(C)), e)
            else:
                ct[("sin el patrón", e)] += 1
    print(f"  {time.time() - t0:.0f} s")
    for clave in sorted(ct, key=str):
        print("     ", clave, ct[clave])
    print(f"  Errores de la Parte 5 (c={c}, reparto {res} de {mod}): {errores}")
    return errores


def parte_6():
    print("Parte 6. Lema U: W_c con dos parejas separadas, W_{c-1} con a lo sumo una pareja. Casos finales.")
    errores = 0; total = Counter()
    for c in (6, 7, 8):
        ct = Counter()
        for u, v, x, y in itertools.combinations(range(c - 2), 4):          # letras de 0 a c-3
            W0 = ((u, v), (x, y))
            for W1 in k.emparejamientos(range(c - 1)):
                if len(W1) > 1:
                    continue
                especiales = {z for w in (W1, W0) for pr in w for z in pr}
                if not all(z in especiales for z in range(c - 2)):
                    continue
                ct["ventanas"] += 1
                bl1 = k.bloques(range(c - 1), W1); blE = k.bloques(range(c), W0)
                viva = {}
                for perm in itertools.permutations(range(c - 2)):
                    e = estado([1 << z for z in perm], bl1, blE, c, viva)
                    ct[e] += 1
                    if e != "buena":
                        errores += 1
                        print("   ERROR", c, W1, W0, perm, e)
        print(f"  c={c}: {dict(ct)}")
        total.update(ct)
    print(f"  total: {dict(total)}")
    print(f"  Errores de la Parte 6: {errores}")
    return errores


def main():
    parte = sys.argv[1] if len(sys.argv) > 1 else "1"
    if parte == "1":
        e = parte_1(int(sys.argv[2]) if len(sys.argv) > 2 else 10)
    elif parte == "2":
        e = parte_2(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif parte == "3":
        e = parte_3()
    elif parte == "4":
        e = parte_4(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    elif parte == "5":
        e = parte_5(int(sys.argv[2]), *(int(z) for z in sys.argv[3:5]))
    else:
        e = parte_6()
    print("TODO BIEN" if e == 0 else "HAY ERRORES")
    sys.exit(1 if e else 0)


if __name__ == "__main__":
    main()
