#!/usr/bin/env python3
"""Control de TRES_PASOS_TIPO_L.md, en Python. Ningún humano revisó este programa.

Repite con otro código las cuentas de control_tres_pasos_marcas.cpp y corre la prueba paso a paso.
Usa la búsqueda y la definición literal de servir de control_dos_parejas_medio.py.

Uso: python3 -B control_tres_pasos_marcas.py parte [argumentos]
  1 [kmax]      instancias sin letras de más, con k <= kmax (por omisión 8). Escribe una línea por instancia,
                con el formato de «detalle» del programa en C++. Con k <= 8 compara además la búsqueda
                con la definición literal, sobre todo orden de los bloques del destino.
  2             parejas no separadas con una letra especial libre, en las instancias con D atrapada.
  3 [kmax]      parejas separadas con una letra z entre las dos letras de la pareja pesada (por omisión 8).
  5 n semilla [cmin cmax]
                corre la prueba en n ventanas al azar, con letras genéricas y parejas en D.
                Reduce D a las letras marcadas, busca una continuación con salida y la sube con el Lema H.
                Comprueba cada paso con la definición literal. Comprueba que el resultado tiene cadena.
                Con parejas separadas y D en la excepción no hay prueba: decide el caso por búsqueda y lo cuenta.
                Con c > 14 no lo decide: solo lo cuenta.
"""
import itertools
import random
import sys

import control_dos_parejas_medio as K


def lugares(C):
    """Número de bloque de cada letra."""
    pos = {}
    for i, b in enumerate(C):
        for x in K.letras_de(b):
            pos[x] = i
    return pos


def salida(C, p, h, r, s, Q, libres):
    """Primera condición que falla en C: R, S, M, A o C. None si no falla ninguna.

    libres: letras especiales distintas de p, h, r y s.
    """
    pos = lugares(C)
    lo, hi = sorted((pos[p], pos[h]))
    if not (lo < pos[r] < hi and lo < pos[s] < hi):
        return "R"
    lado = []
    for a, b in Q:
        q = pos[a]
        fuera = [x for x in (p, h, r, s) if x not in (a, b)]
        antes = any(pos[x] < q for x in fuera)
        despues = any(pos[x] > q for x in fuera)
        if antes and despues:
            return "S"
        lado.append("I" if despues else "D")
    if lado[0] == lado[1]:
        return "M"
    for i, (a, b) in enumerate(Q):
        q = pos[a]
        afuera = sum(1 for x in libres if x not in (a, b) and (pos[x] < q if lado[i] == "I" else pos[x] > q))
        if afuera >= (1 if a < r else 2):
            return "A"
    rho = r if abs(pos[r] - pos[p]) > abs(pos[s] - pos[p]) else s
    l2, h2 = sorted((pos[p], pos[rho]))
    if any(l2 < pos[x] < h2 for x in libres):
        return "C"
    return None


def instancias(kmin=6, kmax=9):
    """Instancias sin letras de más: (k, p, h, r, s, Q, separadas)."""
    for k in range(kmin, kmax + 1):
        for p, h, r, s in itertools.combinations(range(k - 1), 4):
            for b1 in range(s + 1, k):
                for b2 in range(b1 + 1, k):
                    for a1 in range(b1):
                        for a2 in range(b2):
                            if a1 == a2 or a1 == b2 or a2 == b1:
                                continue
                            if r <= a1 <= s or r <= a2 <= s:
                                continue
                            papeles = {p, h, r, s, a1, b1, a2, b2}
                            if not set(range(k - 1)) <= papeles:
                                continue
                            yield k, p, h, r, s, ((a1, b1), (a2, b2)), b1 < a2


def con_letra(inst, w):
    """Agrega una letra de peso w. Devuelve la instancia con los rangos corridos."""
    k, p, h, r, s, Q, sep = inst
    sube = lambda x: x + 1 if x >= w else x
    Q2 = tuple((sube(a), sube(b)) for a, b in Q)
    return k + 1, sube(p), sube(h), sube(r), sube(s), Q2, sep


def clasifica(D, inst, libres):
    """0 muerta, 1 con salida, 2 atrapada."""
    k, p, h, r, s, Q, _ = inst
    bl = K.bloques(range(k), Q)
    hay = False
    for C in K.continuaciones([1 << x for x in D], bl, k - 1):
        hay = True
        if salida(C, p, h, r, s, Q, libres):
            return 1
    return 2 if hay else 0


def en_excepcion(D, Q):
    pos = {x: i for i, x in enumerate(D)}
    lo, hi = sorted((pos[Q[0][0]], pos[Q[0][1]]))
    return all(lo < pos[x] < hi for x in D if Q[1][0] <= x <= Q[1][1])


def texto_inst(inst, sigma=None, z=None):
    k, p, h, r, s, Q, _ = inst
    t = "k=%d; p h r s = %d %d %d %d; parejas {%d,%d} {%d,%d}" % (k, p, h, r, s, Q[0][0], Q[0][1], Q[1][0], Q[1][1])
    if sigma is not None:
        t += "; especial libre %d" % sigma
    if z is not None:
        t += "; z = %d" % z
    return t


def recorre(inst, libres, literal=False):
    k, p, h, r, s, Q, sep = inst
    n = [0, 0, 0]
    exc = 0
    bl = K.bloques(range(k), Q)
    for D in itertools.permutations(range(k - 1)):
        cl = clasifica(D, inst, libres)
        n[cl] += 1
        if sep and en_excepcion(D, Q):
            exc += 1
        if literal:
            Dm = [1 << x for x in D]
            lit = 0
            for C in itertools.permutations(bl):
                if K.transicion(Dm, list(C), k - 1):
                    if salida(list(C), p, h, r, s, Q, libres):
                        lit = 1
                        break
                    lit = 2
            assert lit == cl, ("la búsqueda y la definición literal difieren", inst, D)
    return n, exc


def linea(inst, n, exc, sigma=None, z=None):
    print("inst %s | D %d muertas %d atrapadas %d excepcion %d" % (texto_inst(inst, sigma, z), sum(n), n[0], n[2], exc))


def parte_1(kmax):
    for inst in instancias(6, kmax):
        n, exc = recorre(inst, [], literal=inst[0] <= 8)
        linea(inst, n, exc)


def parte_2():
    for inst in instancias():
        if inst[6]:
            continue
        n0, _ = recorre(inst, [])
        if not n0[2]:
            continue
        for w in range(inst[2] + 1):
            J = con_letra(inst, w)
            n, exc = recorre(J, [w])
            linea(J, n, exc, sigma=w)
            assert n[0] == 0 and n[2] == 0, "hay D muerta o atrapada"


def parte_3(kmax):
    for inst in instancias(6, kmax):
        if not inst[6]:
            continue
        Q = inst[5]
        for w in range(Q[1][0] + 1, Q[1][1] + 1):
            J = con_letra(inst, w)
            n, exc = recorre(J, [])
            linea(J, n, exc, z=w)
            assert n[2] == 0 and n[0] == exc, "hay D atrapada, o la excepción no es exacta"


# ---------------------------------------------------------------- la prueba, paso a paso

def ventana_al_azar(rng, c):
    """Ventana de tipo L con (K1), (K2), dos parejas en W_{c-2} con los pesos de (a) y r' <= c-5."""
    while True:
        h = rng.randint(4, c - 7)
        r, s = sorted(rng.sample(range(h + 1, c - 4), 2))
        cima = sorted(rng.sample(range(h), 4))
        p = rng.randrange(h)
        azar = rng.random()
        if azar < 0.4:
            # Estas ventanas ponen p en una pareja y h en la otra: ahí están las D atrapadas sin letra especial.
            b1, b2 = rng.sample(range(s + 1, c - 2), 2)
            Q = [(p, b1), (h, b2)]
        elif azar < 0.7 and c - 2 - (s + 1) >= 3:
            # Estas ventanas tienen las parejas separadas.
            bL, aH, bH = sorted(rng.sample(range(s + 1, c - 2), 3))
            aL = rng.choice([x for x in range(bL) if not r <= x <= s])
            Q = [(aL, bL), (aH, bH)]
        else:
            letras = rng.sample(range(c - 2), 4)
            Q = [tuple(sorted(letras[:2])), tuple(sorted(letras[2:]))]
        if all(b > s and not r <= a <= s for a, b in Q):
            Q.sort(key=lambda q: q[1])
            return p, h, r, s, cima, tuple(Q)


def disposicion_al_azar(rng, letras):
    letras = list(letras)
    rng.shuffle(letras)
    np = rng.choice((0, 0, 1, 1, 2, 3))
    bl = []
    while np and len(letras) >= 2:
        bl.append((1 << letras.pop()) | (1 << letras.pop()))
        np -= 1
    bl += [1 << x for x in letras]
    rng.shuffle(bl)
    return bl


def corre_prueba(rng, c, cuenta):
    p, h, r, s, cima, Q = ventana_al_azar(rng, c)
    g = c - 3                                     # letra nueva de D -> C
    D = disposicion_al_azar(rng, range(c - 3))
    sep = Q[0][1] < Q[1][0]
    posD = lugares(D)
    z = None
    if sep:
        (aL, bL), (aH, bH) = Q
        lo, hi = sorted((posD[aL], posD[bL]))
        fuera = [x for x in range(aH, min(bH, c - 4) + 1) if not lo < posD[x] < hi]
        if not fuera:
            # La nota no prueba este caso. Lo decidimos por búsqueda directa, como dato.
            # Con c > 14 la búsqueda es lenta: ahí solo contamos el caso.
            if c > 14:
                cuenta["separadas, D en la excepción: sin decidir"] += 1
                return
            bl2 = K.bloques(range(c - 2), Q)
            bl1 = K.bloques(range(c - 1), [(p, h), (r, s)])
            blE = K.bloques(range(c), [(cima[0], cima[1]), (cima[2], cima[3])])
            hay = con_cadena = False
            for C in K.continuaciones(D, bl2, g):
                hay = True
                if any(K.continuacion(B, blE, c - 1) is not None for B in K.continuaciones(C, bl1, c - 2)):
                    con_cadena = True
                    break
            if not hay:
                cuenta["separadas, D en la excepción: sin continuación"] += 1
            elif con_cadena:
                cuenta["separadas, D en la excepción: con cadena"] += 1
            else:
                cuenta["separadas, D en la excepción: CON CONTINUACIÓN Y SIN CADENA"] += 1
                print("  ejemplo sin cadena:", p, h, r, s, cima, Q, K.texto(D))
            return
        z = fuera[0]
    # Partimos las parejas de D. Con parejas separadas, z queda fuera del tramo entre a_L y b_L.
    Dp = []
    for b in D:
        ls = K.letras_de(b)
        if len(ls) == 2 and z in ls:
            otra = ls[0] if ls[1] == z else ls[1]
            if otra in (aL, bL):
                resto = bL if otra == aL else aL
                ls = [z, otra] if posD[resto] > posD[otra] else [otra, z]
        Dp += ls
    libres_todas = [x for x in cima if x != p]
    marcadas = {p, h, r, s} | {x for q in Q for x in q}
    if z is not None:
        marcadas.add(z)
    sigma = None
    while True:
        M = sorted((marcadas | ({sigma} if sigma is not None else set())) - {g}) + [g]
        rango = {x: i for i, x in enumerate(M)}
        Dr = [rango[x] for x in Dp if x in rango]
        Qr = tuple((rango[a], rango[b]) for a, b in Q)
        lib = [rango[sigma]] if sigma is not None else []
        bl = K.bloques(range(len(M)), Qr)
        Cr = None
        for C in K.continuaciones([1 << x for x in Dr], bl, len(M) - 1):
            if salida(C, rango[p], rango[h], rango[r], rango[s], Qr, lib):
                Cr = C
                break
        if Cr is not None:
            break
        assert not sep, ("parejas separadas: D reducida sin salida", p, h, r, s, cima, Q, K.texto(D))
        assert sigma is None, ("no separadas: D reducida sin salida con la letra especial", p, h, r, s, cima, Q, K.texto(D))
        sigma = next(x for x in cima if x != p and x not in marcadas)
        cuenta["usa la letra especial libre"] += 1
    # Volvemos a las letras de la ventana y subimos con el Lema H.
    Ccur = [sum(1 << M[x] for x in K.letras_de(b)) for b in Cr]
    Dcur = [x for x in Dp if x in rango]
    for x in Dp:
        if x in rango:
            continue
        antes = [y for y in Dcur if Dp.index(y) < Dp.index(x)]
        Qm = sum(1 << y for y in antes)
        if not antes:
            lugar = 0
        elif len(antes) == len(Dcur):
            lugar = len(Ccur)
        else:
            acc, lugar = 0, None
            for i, b in enumerate(Ccur[:-1]):
                acc |= b
                if K.sirve(Qm, acc, g):
                    lugar = i + 1
                    break
            assert lugar is not None, "el prefijo no tiene servidor"
        Ccur.insert(lugar, 1 << x)
        Dcur.insert(len(antes), x)
        assert K.transicion([1 << y for y in Dcur], Ccur, g), "el Lema H falla"
    assert Dcur == Dp
    assert K.transicion(D, Ccur, g), "D no llega a la continuación subida"
    falla = salida(Ccur, p, h, r, s, Q, libres_todas)
    assert falla, "la continuación subida no tiene salida"
    cuenta["salida " + falla] += 1
    bl1 = K.bloques(range(c - 1), [(p, h), (r, s)])
    blE = K.bloques(range(c), [(cima[0], cima[1]), (cima[2], cima[3])])
    cadena = any(K.continuacion(B, blE, c - 1) is not None for B in K.continuaciones(Ccur, bl1, c - 2))
    assert cadena, ("la continuación subida no tiene cadena", p, h, r, s, cima, Q, K.texto(D), K.texto(Ccur))
    cuenta["separadas, con cadena" if sep else "no separadas, con cadena"] += 1


def parte_5(n, semilla, cmin, cmax):
    rng = random.Random(semilla)
    cuenta = {}

    class Cuenta(dict):
        def __missing__(self, k):
            return 0
    cuenta = Cuenta()
    for _ in range(n):
        corre_prueba(rng, rng.randint(cmin, cmax), cuenta)
    for k in sorted(cuenta):
        print("  %s: %d" % (k, cuenta[k]))


def main():
    parte = int(sys.argv[1])
    if parte == 1:
        parte_1(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    elif parte == 2:
        parte_2()
    elif parte == 3:
        parte_3(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    elif parte == 5:
        n, semilla = int(sys.argv[2]), int(sys.argv[3])
        cmin = int(sys.argv[4]) if len(sys.argv) > 4 else 11
        cmax = int(sys.argv[5]) if len(sys.argv) > 5 else 13
        parte_5(n, semilla, cmin, cmax)
    else:
        print("parte desconocida")
        sys.exit(2)
    print("TODO BIEN")


if __name__ == "__main__":
    main()
