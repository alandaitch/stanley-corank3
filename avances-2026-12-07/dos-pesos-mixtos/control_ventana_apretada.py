#!/usr/bin/env python3
"""Control de VENTANA_APRETADA.md. Ningún humano revisó este programa.

Usa las definiciones literales de control_dos_parejas_medio.py: orden de Gale, servir y transición.
No usa la memoria de ramas muertas del programa en C++.

Uso:
  control_ventana_apretada.py 1 c k        Parte 1: casos finales, como control_ventana_apretada.cpp.
  control_ventana_apretada.py 2 c parejas  Parte 2: ventanas apretadas no finales, con 0 a 'parejas' parejas abajo.
  control_ventana_apretada.py 3            Parte 3: las fallas publicadas no están en una ventana apretada.

Una disposición es una lista de bloques. Un bloque es una máscara de bits.
"""
import itertools
import sys
import time
from collections import Counter

import control_dos_parejas_medio as k

NOMBRES = ("con cadena", "falla de dos pasos", "sin continuación")


def estado(C, bl1, blE, c, viva):
    """0: hay cadena C -> B -> E. 1: hay continuación y ninguna es viva. 2: no hay continuación."""
    hay = False
    for B in k.continuaciones(list(C), bl1, c - 2):
        hay = True
        clave = tuple(B)
        if clave not in viva:
            viva[clave] = k.continuacion(B, blE, c - 1) is not None
        if viva[clave]:
            return 0
    return 1 if hay else 2


def lugares_de(C):
    """Bloque de cada letra y lista de bloques que son parejas."""
    pos, pares = {}, []
    for i, blq in enumerate(C):
        ls = k.letras_de(blq)
        if len(ls) == 2:
            pares.append(i)
        for z in ls:
            pos[z] = i
    return pos, pares


def rasgos_alfa(C, p, h, m):
    """Rasgos del lado alfa, con la definición del §1. Pide m entre p y h. Devuelve una máscara: bit i-1 = Fi."""
    pos, pares = lugares_de(C)
    ep, e = (p, h) if pos[p] < pos[m] else (h, p)
    antes_de_m = [i for i in pares if i < pos[m]]
    otras = [z for z in pos if z not in (ep, e)]
    r = 0
    if any(i <= pos[ep] for i in antes_de_m):
        r |= 1
    for q in antes_de_m:
        if pos[ep] < q and any(pos[w] >= q and w > ep and w != m for w in otras):
            r |= 2
        if any(pos[ep] < pos[z] < q and z < e for z in otras):
            r |= 4
    if antes_de_m:
        if ep < e and any(pos[z] < pos[ep] and ep < z < e for z in otras):
            r |= 8
        if e < ep and any(pos[w] < pos[z] < pos[ep] and e < w < ep and z < e for w in otras for z in otras):
            r |= 16
    return r


def nombre_de(r):
    return " ninguno" if r == 0 else "".join(f" F{i + 1}" for i in range(5) if r >> i & 1)


# ---------------------------------------------------------------- Parte 1

def extensiones(bloques, antes):
    """Órdenes de los bloques que respetan las precedencias: antes[j] = bloques que van antes que j."""
    nb = len(bloques)
    orden = []

    def rec(hechos):
        if len(orden) == nb:
            yield list(orden)
            return
        for j in range(nb):
            if hechos >> j & 1 or antes[j] & ~hechos:
                continue
            orden.append(j)
            yield from rec(hechos | 1 << j)
            orden.pop()

    yield from rec(0)


def parte_1(c, kk):
    print(f"Parte 1. Casos finales: una pareja Q abajo, {kk} letras extra, c={c}.")
    m, n = c - 3, c - 2
    cuenta = Counter(); errores = 0; ventanas = 0; t0 = time.time()
    for u, v, x, y in itertools.combinations(range(m), 4):
        for p, h in itertools.combinations(range(m), 2):
            if h <= y:
                continue
            for a, b in itertools.combinations(range(m), 2):
                extra = [z for z in range(m) if z not in (u, v, x, y, p, h, a, b)]
                if len(extra) != kk or (a, b) == (p, h):
                    continue
                ventanas += 1
                bl2 = k.bloques(range(c - 2), ((a, b),))
                bl1 = k.bloques(range(c - 1), ((p, h), (m, n)))
                blE = k.bloques(range(c), ((u, v), (x, y)))
                de = {z: j for j, blq in enumerate(bl2) for z in k.letras_de(blq)}
                viva = {}
                for ep, e in ((p, h), (h, p)):
                    if de[e] == de[a]:
                        continue                                  # e en Q: Q antes de m y e después. No hay.
                    if kk < 2:
                        cadenas = [[(ep, m), (m, e), (a, m)]]
                    else:
                        if not e < ep:
                            continue
                        cadenas = [[(w, z), (z, ep), (ep, a), (a, m), (m, e)]
                                   for w, z in (extra, extra[::-1]) if e < w < ep and z < e]
                    for precedencias in cadenas:
                        antes = [0] * len(bl2)
                        for z1, z2 in precedencias:
                            if de[z1] != de[z2]:
                                antes[de[z2]] |= 1 << de[z1]
                        for orden in extensiones(bl2, antes):
                            C = [bl2[j] for j in orden]
                            r = rasgos_alfa(C, p, h, m)
                            if kk == 2:
                                assert r & 16
                                r = 16
                            est = estado(C, bl1, blE, c, viva)
                            cuenta[(r, est)] += 1
                            if (r != 0) != (est == 0) or est == 1:
                                errores += 1
                                print("   ERROR", (a, b), (p, h), (u, v), (x, y), k.texto(C), nombre_de(r), NOMBRES[est])
    print(f"  ventanas: {ventanas}; disposiciones evaluadas: {sum(cuenta.values())}; {time.time() - t0:.0f} s")
    for r in range(32):
        for est in range(3):
            if cuenta[(r, est)]:
                print(f"    rasgos{nombre_de(r)}: {NOMBRES[est]} {cuenta[(r, est)]}")
    print(f"  Errores de la Parte 1 (c={c}, k={kk}): {errores}")
    return errores


# ---------------------------------------------------------------- Parte 2

def entre(pos, a, b, z):
    return min(pos[a], pos[b]) < pos[z] < max(pos[a], pos[b])


def caso_de(C, B, m):
    """Caso del Lema de rigidez: 'alfa' si C tiene una pareja en los lugares j y j+1; 'beta' si en j-1 y j."""
    j = 1
    for blq in B:
        if blq >> m & 1:
            break
        j += blq.bit_count()
    lugar = 1
    for blq in C:
        if blq.bit_count() == 2:
            if lugar == j:
                return "alfa"
            if lugar == j - 1:
                return "beta"
        lugar += blq.bit_count()
    return "g"


def parte_2(c, kmax):
    print(f"Parte 2. Ventanas apretadas con (K1) y (K2), con 0 a {kmax} parejas abajo, c={c}.")
    m, n = c - 3, c - 2
    ct = Counter(); errores = 0; t0 = time.time()
    for u, v, x, y in itertools.combinations(range(m), 4):
        blE = k.bloques(range(c), ((u, v), (x, y)))
        for p, h in itertools.combinations(range(m), 2):
            if h <= y:
                continue
            bl1 = k.bloques(range(c - 1), ((p, h), (m, n)))
            viva = {}
            for W2 in k.emparejamientos(range(m)):
                if len(W2) > kmax:
                    continue
                ct["ventanas"] += 1
                bl2 = k.bloques(range(c - 2), W2)
                for C in itertools.permutations(bl2):
                    C = list(C)
                    pos, _ = lugares_de(C)
                    est = estado(C, bl1, blE, c, viva)
                    if not entre(pos, p, h, m):
                        ct[("m fuera", NOMBRES[est])] += 1
                        if est != 0:
                            errores += 1
                            print("   ERROR: m fuera y sin cadena", W2, (p, h), (u, v), (x, y), k.texto(C))
                        continue
                    ra, rb = rasgos_alfa(C, p, h, m), rasgos_alfa(C[::-1], p, h, m)
                    casos = {caso_de(C, B, m) for B in k.continuaciones(C, bl1, n)}
                    mal = []
                    if "g" in casos:
                        mal.append("continuación del caso (g)")
                    if "alfa" in casos and not ra:
                        mal.append("caso alfa sin rasgo del lado alfa")
                    if "beta" in casos and not rb:
                        mal.append("caso beta sin rasgo del lado beta")
                    if bool(ra or rb) != (est == 0):
                        mal.append("rasgo y cadena no coinciden")
                    if est == 1:
                        mal.append("falla de dos pasos")
                    if bool(casos) != (est != 2):
                        mal.append("estado incoherente")
                    ct[("m entre", "con rasgo" if ra or rb else "sin rasgo", NOMBRES[est])] += 1
                    if mal:
                        errores += 1
                        print("   ERROR", mal, W2, (p, h), (u, v), (x, y), k.texto(C))
    print(f"  {time.time() - t0:.0f} s")
    for clave in sorted(ct, key=str):
        print("     ", clave, ct[clave])
    print(f"  Errores de la Parte 2 (c={c}): {errores}")
    return errores


# ---------------------------------------------------------------- Parte 3

def parte_3(archivos=("dos_pasos_fallas.txt", "dos_pasos_fallas_c10.txt")):
    print("Parte 3. Las fallas publicadas y la ventana apretada.")
    errores = 0; total = 0
    for nombre in archivos:
        for linea in open(nombre):
            if "m2:" not in linea:
                continue
            total += 1
            c = int(linea.split("c=")[1].split()[0])
            m2 = linea.split("|")[1].split()[1:]
            if f"{c - 3}{c - 2}" in m2:
                errores += 1
                print("   ERROR: falla en una ventana apretada:", linea.strip())
    print(f"  fallas leídas: {total}; en una ventana apretada: {errores}")
    print(f"  Errores de la Parte 3: {errores}")
    return errores


def main():
    parte = sys.argv[1] if len(sys.argv) > 1 else "3"
    if parte == "1":
        e = parte_1(int(sys.argv[2]), int(sys.argv[3]))
    elif parte == "2":
        e = parte_2(int(sys.argv[2]), int(sys.argv[3]))
    else:
        e = parte_3()
    print("TODO BIEN" if e == 0 else "HAY ERRORES")
    sys.exit(1 if e else 0)


if __name__ == "__main__":
    main()
