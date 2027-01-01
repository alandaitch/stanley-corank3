#!/usr/bin/env python3
"""Control de PAREJAS_TIPO_L.md, en Python. Ningún humano revisó este programa.

Repite en casos chicos las cuentas de control_tipo_l.cpp, con otro código.
Usa la búsqueda de control_dos_parejas_medio.py y la definición literal de servir.

Uso: python3 -B control_tipo_l.py c np [t]
  np = 1:  evalúa toda disposición del régimen, de los dos lados. Pide: toda cerrada cumple la forma (a) o la (b).
  np = 2:  evalúa cada disposición del régimen cuyas dos parejas cumplen la forma, cada una en su reducción.
           La reducción se construye de verdad: parte la otra pareja y quita sus letras no especiales.
           Pide: toda cerrada tiene dos parejas de forma (a), en lados opuestos, y cumple (c).
           (c): entre p y la más lejana de r y s no hay otra letra especial.
  t:       con np = 2, evalúa toda disposición del régimen. Pide además: toda cerrada pasa el filtro.
"""
import itertools
import sys

import control_dos_parejas_medio as K


def tamano(b):
    return bin(b).count("1")


def lugares(C):
    """Número de bloque de cada letra."""
    pos = {}
    for i, b in enumerate(C):
        for z in K.letras_de(b):
            pos[z] = i
    return pos


def forma(C, Q, p, h, r, s):
    """Forma de la pareja Q en la disposición C, que tiene esa sola pareja. Devuelve (letra, lado) o None."""
    pos = lugares(C)
    a, b = K.letras_de(Q)
    q = pos[a]
    if b < p:
        lo, hi = sorted((pos[r], pos[s]))
        return ("b", "") if lo < q < hi else None
    if b <= s or r <= a <= s:
        return None
    izq = any(pos[z] < q for z in (p, h, r, s))
    der = any(pos[z] > q for z in (p, h, r, s))
    if izq and der:
        return None
    antes, despues = q, len(C) - 1 - q
    if antes == 0 or despues == 0 or (a > s and (antes == 1 or despues == 1)):
        return ("a", "D" if izq else "I")
    return None


def reduccion(C, Q, esp):
    """Parte toda pareja distinta de Q y quita sus letras no especiales. No renumera: el orden de pesos queda igual."""
    out = []
    for b in C:
        if b == Q or tamano(b) == 1:
            out.append(b)
        else:
            out.extend(1 << z for z in K.letras_de(b) if esp >> z & 1)
    return out


def main():
    c = int(sys.argv[1])
    np_ = int(sys.argv[2])
    todo = "t" in sys.argv[3:] or np_ == 1
    N = c - 2
    n, g = N, N + 1
    errores = 0
    ct = {"cadena": 0, "falla": 0, "sin": 0}
    regimen = filtro = ventanas = 0
    clases = {}
    for u, v, x, y in itertools.combinations(range(N - 1), 4):
        for p in range(N):
            for h in range(max(p, y) + 1, N):
                for r, s in itertools.combinations(range(h + 1, N), 2):
                    esp = sum(1 << z for z in {u, v, x, y, p, h, r, s})
                    blB = [(1 << p) | (1 << h), (1 << r) | (1 << s)] + [1 << z for z in range(N + 1) if z not in (p, h, r, s)]
                    blE = [(1 << u) | (1 << v), (1 << x) | (1 << y)] + [1 << z for z in range(N + 2) if z not in (u, v, x, y)]
                    viva = {}
                    for pares in K.emparejamientos(list(range(N)), np_):
                        pm = [(1 << a) | (1 << b) for a, b in pares]
                        en = sum(pm)
                        if ((1 << N) - 1) & ~esp & ~en:
                            continue          # caso final: no quedan letras genéricas
                        ventanas += 1
                        bl = pm + [1 << z for z in range(N) if not en >> z & 1]
                        for perm in itertools.permutations(bl):
                            C = list(perm)
                            pos = lugares(C)
                            lo, hi = sorted((pos[p], pos[h]))
                            if not (lo < pos[r] < hi and lo < pos[s] < hi):
                                continue
                            regimen += 1
                            fs = [forma(reduccion(C, Q, esp), Q, p, h, r, s) for Q in pm]
                            pasa = all(fs)
                            filtro += pasa
                            if not todo and not pasa:
                                continue
                            hay = buena = False
                            for B in K.continuaciones(C, blB, n):
                                hay = True
                                kB = tuple(B)
                                if kB not in viva:
                                    viva[kB] = K.continuacion(list(B), blE, g) is not None
                                if viva[kB]:
                                    buena = True
                                    break
                            est = "cadena" if buena else ("falla" if hay else "sin")
                            ct[est] += 1
                            if est == "cadena":
                                continue
                            if not pasa:
                                errores += 1
                                print("ERROR: cerrada sin la forma", K.texto(C))
                                continue
                            if np_ == 2:
                                if fs[0][0] != "a" or fs[1][0] != "a":
                                    errores += 1
                                    print("ERROR: cerrada con una pareja de forma (b)", K.texto(C))
                                elif fs[0][1] == fs[1][1]:
                                    errores += 1
                                    print("ERROR: cerrada con dos parejas del mismo lado", K.texto(C))
                                else:
                                    if pos[p] < pos[h]:
                                        lo, hi = pos[p], max(pos[r], pos[s])
                                    else:
                                        lo, hi = min(pos[r], pos[s]), pos[p]
                                    otras = esp & ~((1 << r) | (1 << s))
                                    if any(C[t] & otras for t in range(lo + 1, hi)):
                                        errores += 1
                                        print("ERROR: cerrada con una letra especial entre p y r, s", K.texto(C))
                            clave = "+".join(f[0] + f[1] for f in fs)
                            clases.setdefault(clave, {"falla": 0, "sin": 0})[est] += 1
    print("c=%d parejas=%d %s dos-lados: ventanas %d; del regimen %d; con la forma %d; evaluadas %d"
          % (c, np_, "todo" if todo else "filtro", ventanas, regimen, filtro, sum(ct.values())))
    print("    con cadena %d; fallas %d; sin continuacion %d" % (ct["cadena"], ct["falla"], ct["sin"]))
    for k in sorted(clases):
        print("    formas %s: fallas %d; sin continuacion %d" % (k, clases[k]["falla"], clases[k]["sin"]))
    print("HAY %d ERRORES" % errores if errores else "TODO BIEN")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
