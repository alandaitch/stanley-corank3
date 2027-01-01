#!/usr/bin/env python3
"""Control de TIPO_T.md. Ningún humano revisó este programa.

Usa las definiciones literales de control_dos_parejas_medio.py: orden de Gale, servir y transición.
No usa la memoria de ramas muertas del programa en C++.

Uso:
  control_tipo_t.py 1 c k        Parte 1: casos finales, como control_tipo_t.cpp con la letra t.
  control_tipo_t.py 2 c parejas  Parte 2: ventanas de tipo T no finales, con 0 a 'parejas' parejas abajo.
  control_tipo_t.py 3            Parte 3: las fallas publicadas no están en una ventana de tipo T.
  control_tipo_t.py 4 c          Parte 4: tipo F, casos finales con una pareja abajo distinta de {u,v}.
  control_tipo_t.py 5 c parejas  Parte 5: tipo F, ventanas no finales con 1 a 'parejas' parejas abajo.

Una disposición es una lista de bloques. Un bloque es una máscara de bits.
Ventana de tipo T: W_c = {u,v},{x,y}; W_{c-1} = {p,h},{r,n}, con n = c-2 y r más pesada que u, v, x, y, p y h.
Ventana de tipo F: W_c = {u,v},{x,y}; W_{c-1} = {u,t},{v,n} o {u,n},{v,t}, con t más pesada que y.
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


def en_regimen(pos, p, h, r):
    """Toda letra >= r está entre p y h."""
    lo, hi = sorted((pos[p], pos[h]))
    return all(lo < pos[z] < hi for z in pos if z >= r)


def rasgos_alfa(C, p, h, r):
    """Rasgos del lado alfa, con la definición del §1. Pide el régimen. Devuelve una máscara: bit i-1 = Fi."""
    pos, pares = lugares_de(C)
    ep, e = (p, h) if pos[p] < pos[r] else (h, p)
    otras = [z for z in pos if z not in (ep, e, r)]
    res = 0
    if any(q < pos[r] and q <= pos[ep] for q in pares):
        res |= 1
    for q in pares:
        if q < pos[r]:
            salto = False
        elif any(z > r and pos[z] >= q for z in otras):
            salto = True
        else:
            continue                                      # la pareja no es apta
        if q > pos[ep]:
            omegas = [w for w in otras if pos[w] >= q and w > ep]
            if len(omegas) >= (2 if salto else 1):
                res |= 2
        if any(pos[ep] < pos[z] < q and z < e for z in otras):
            res |= 4
        if ep < e and any(pos[z] < pos[ep] and ep < z < e for z in otras):
            res |= 8
        if e < ep and any(pos[w] < pos[z] < pos[ep] and e < w < ep and z < e for w in otras for z in otras):
            res |= 16
    return res


def caso_de(C, B, r):
    """Caso de la rigidez: 'alfa' si C tiene una pareja en los lugares j y j+1; 'beta' si en j-1 y j."""
    j = 1
    for blq in B:
        if blq >> r & 1:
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
    return "otro"


def ventanas_t(c):
    """Ventanas de tipo T con (K1) y (K2): (r, (u,v,x,y), (p,h))."""
    for r in range(c - 2):
        for u, v, x, y in itertools.combinations(range(r), 4):
            for p, h in itertools.combinations(range(r), 2):
                if h > y:
                    yield r, (u, v, x, y), (p, h)


# ---------------------------------------------------------------- Parte 1

def parte_1(c, kk):
    print(f"Parte 1. Casos finales del tipo T: una pareja Q abajo, {kk} letras extra, c={c}.")
    n = c - 2
    cuenta = Counter(); errores = 0; ventanas = 0; t0 = time.time()
    for r, (u, v, x, y), (p, h) in ventanas_t(c):
        for a, b in itertools.combinations(range(c - 2), 2):
            if r in (a, b) or (a, b) == (p, h):
                continue
            extra = [z for z in range(c - 2) if z not in (u, v, x, y, p, h, r, a, b)]
            if len(extra) != kk:
                continue
            ventanas += 1
            bl2 = k.bloques(range(c - 2), ((a, b),))
            bl1 = k.bloques(range(c - 1), ((p, h), (r, n)))
            blE = k.bloques(range(c), ((u, v), (x, y)))
            viva = {}
            for C in itertools.permutations(bl2):
                C = list(C)
                pos, _ = lugares_de(C)
                if not en_regimen(pos, p, h, r):
                    continue
                ra, rb = rasgos_alfa(C, p, h, r), rasgos_alfa(C[::-1], p, h, r)
                cual = (1 if ra else 0) | (2 if rb else 0)
                est = estado(C, bl1, blE, c, viva)
                cuenta[(cual, est)] += 1
                if (cual != 0) != (est == 0) or est == 1:
                    errores += 1
                    print("   ERROR", (a, b), (p, h), r, (u, v), (x, y), k.texto(C), ra, rb, NOMBRES[est])
    print(f"  ventanas: {ventanas}; disposiciones evaluadas: {sum(cuenta.values())}; {time.time() - t0:.0f} s")
    cuales = ("sin rasgo", "rasgo del lado alfa", "rasgo del lado beta", "rasgo de los dos lados")
    for cual in range(4):
        for est in range(3):
            if cuenta[(cual, est)]:
                print(f"    {cuales[cual]}: {NOMBRES[est]} {cuenta[(cual, est)]}")
    print(f"  Errores de la Parte 1 (c={c}, k={kk}): {errores}")
    return errores


# ---------------------------------------------------------------- Parte 2

def parte_2(c, kmax):
    print(f"Parte 2. Ventanas de tipo T con (K1) y (K2), con r suelta abajo y 0 a {kmax} parejas abajo, c={c}.")
    n = c - 2
    ct = Counter(); errores = 0; t0 = time.time()
    for r, (u, v, x, y), (p, h) in ventanas_t(c):
        blE = k.bloques(range(c), ((u, v), (x, y)))
        bl1 = k.bloques(range(c - 1), ((p, h), (r, n)))
        viva = {}
        tipo = "apretada" if r == c - 3 else "no apretada"
        for W2 in k.emparejamientos(range(c - 2)):
            if len(W2) > kmax or any(r in pr for pr in W2):
                continue
            ct[("ventanas", tipo)] += 1
            bl2 = k.bloques(range(c - 2), W2)
            for C in itertools.permutations(bl2):
                C = list(C)
                pos, _ = lugares_de(C)
                est = estado(C, bl1, blE, c, viva)
                if not en_regimen(pos, p, h, r):
                    ct[(tipo, "fuera del régimen", NOMBRES[est])] += 1
                    if est != 0:
                        errores += 1
                        print("   ERROR: fuera del régimen y sin cadena", W2, (p, h), r, (u, v), (x, y), k.texto(C))
                    continue
                ra, rb = rasgos_alfa(C, p, h, r), rasgos_alfa(C[::-1], p, h, r)
                casos = {caso_de(C, B, r) for B in k.continuaciones(C, bl1, n)}
                mal = []
                if "otro" in casos:
                    mal.append("continuación fuera de los casos alfa y beta")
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
                ct[(tipo, "en el régimen", "con rasgo" if ra or rb else "sin rasgo", NOMBRES[est])] += 1
                if mal:
                    errores += 1
                    print("   ERROR", mal, W2, (p, h), r, (u, v), (x, y), k.texto(C))
    print(f"  {time.time() - t0:.0f} s")
    for clave in sorted(ct, key=str):
        print("     ", clave, ct[clave])
    print(f"  Errores de la Parte 2 (c={c}): {errores}")
    return errores


# ---------------------------------------------------------------- Parte 3

def parte_3(archivos=("dos_pasos_fallas.txt", "dos_pasos_fallas_c10.txt")):
    print("Parte 3. Las fallas publicadas y el tipo T.")
    errores = 0; total = 0; tipos = Counter()
    for nombre in archivos:
        for linea in open(nombre):
            if "m2:" not in linea:
                continue
            total += 1
            c = int(linea.split("c=")[1].split()[0])
            n = c - 2
            m2 = [tuple(int(d) for d in par) for par in linea.split("|")[1].split()[1:]]
            m3 = [tuple(int(d) for d in par) for par in linea.split("|")[2].split()[1:]]
            especiales = {z for par in m2 + m3 for z in par} - {n}
            con_n = [par for par in m2 if n in par]
            if con_n:
                r = min(con_n[0])
                if r == max(especiales):
                    errores += 1
                    print("   ERROR: falla en una ventana de tipo T:", linea.strip())
                tipos["n emparejada en W_{c-1}, con una letra que no es la especial más pesada"] += 1
            else:
                tipos["n suelta en W_{c-1}"] += 1
    print(f"  fallas leídas: {total}; en una ventana de tipo T: {errores}")
    for clave in sorted(tipos):
        print(f"    {clave}: {tipos[clave]}")
    print(f"  Errores de la Parte 3: {errores}")
    return errores


# ---------------------------------------------------------------- Partes 4 y 5: el tipo F

def ventanas_f(c):
    """Ventanas de tipo F con (K1) y (K2): (parejas de W_{c-1}, (u,v,x,y), t)."""
    n = c - 2
    for u, v, x, y in itertools.combinations(range(c - 3), 4):
        for t in range(y + 1, c - 2):
            yield ((u, t), (v, n)), (u, v, x, y), t
            yield ((u, n), (v, t)), (u, v, x, y), t


def parte_4(c):
    print(f"Parte 4. Tipo F, casos finales: una pareja Q abajo y toda letra especial o de Q, c={c}.")
    cuenta = Counter(); errores = 0; ventanas = 0; t0 = time.time()
    for W1, (u, v, x, y), t in ventanas_f(c):
        for a, b in itertools.combinations(range(c - 2), 2):
            if set(range(c - 2)) - {u, v, x, y, t, a, b}:
                continue
            ventanas += 1
            cual = "Q = {u,v}" if (a, b) == (u, v) else "Q distinta de {u,v}"
            bl2 = k.bloques(range(c - 2), ((a, b),))
            bl1 = k.bloques(range(c - 1), W1)
            blE = k.bloques(range(c), ((u, v), (x, y)))
            viva = {}
            for C in itertools.permutations(bl2):
                est = estado(list(C), bl1, blE, c, viva)
                cuenta[(cual, est)] += 1
                if est != 0 and (a, b) != (u, v):
                    errores += 1
                    print("   ERROR", (a, b), W1, (u, v), (x, y), k.texto(list(C)), NOMBRES[est])
    print(f"  ventanas: {ventanas}; disposiciones: {sum(cuenta.values())}; {time.time() - t0:.0f} s")
    for clave in sorted(cuenta):
        print(f"    {clave[0]}: {NOMBRES[clave[1]]} {cuenta[clave]}")
    print(f"  Errores de la Parte 4 (c={c}): {errores}")
    return errores


def parte_5(c, kmax):
    print(f"Parte 5. Tipo F, toda W_{{c-2}} con 1 a {kmax} parejas y alguna distinta de {{u,v}}, c={c}.")
    cuenta = Counter(); errores = 0; t0 = time.time()
    for W1, (u, v, x, y), t in ventanas_f(c):
        bl1 = k.bloques(range(c - 1), W1)
        blE = k.bloques(range(c), ((u, v), (x, y)))
        viva = {}
        for W2 in k.emparejamientos(range(c - 2)):
            if not 1 <= len(W2) <= kmax or all(tuple(sorted(par)) == (u, v) for par in W2):
                continue
            cuenta["ventanas"] += 1
            bl2 = k.bloques(range(c - 2), W2)
            for C in itertools.permutations(bl2):
                est = estado(list(C), bl1, blE, c, viva)
                cuenta[NOMBRES[est]] += 1
                if est != 0:
                    errores += 1
                    print("   ERROR", W2, W1, (u, v), (x, y), k.texto(list(C)), NOMBRES[est])
    print(f"  {time.time() - t0:.0f} s")
    for clave in sorted(cuenta):
        print(f"    {clave}: {cuenta[clave]}")
    print(f"  Errores de la Parte 5 (c={c}): {errores}")
    return errores


def main():
    parte = sys.argv[1] if len(sys.argv) > 1 else "3"
    if parte == "1":
        e = parte_1(int(sys.argv[2]), int(sys.argv[3]))
    elif parte == "2":
        e = parte_2(int(sys.argv[2]), int(sys.argv[3]))
    elif parte == "4":
        e = parte_4(int(sys.argv[2]))
    elif parte == "5":
        e = parte_5(int(sys.argv[2]), int(sys.argv[3]))
    else:
        e = parte_3()
    print("TODO BIEN" if e == 0 else "HAY ERRORES")
    sys.exit(1 if e else 0)


if __name__ == "__main__":
    main()
