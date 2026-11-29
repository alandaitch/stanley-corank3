#!/usr/bin/env python3
"""Ejemplo trabajado de la nota sobre arreglos de rectas tropicales.

Calcula, con aritmética exacta, los datos de un arreglo en posición general:
vértices, tipos estrictos, generadores de I_A, regiones acotadas,
máximos de Gamma_A, función de Hilbert y vector h del dual.
El vector h del dual sale de dos conteos independientes:
conjuntos generadores de N y actividad interna de bases de M.
No importa código del repositorio.
Cualquier comprobación fallida termina el programa con error.
Uso: python3 ejemplo_tropical.py
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import atan2

# ---------------------------------------------------------------------------
# Datos del ejemplo
# ---------------------------------------------------------------------------

# Ápices en coordenadas (q1, q2, q3) con q3 = 0. Rectas 1 a 5.
APICES = {1: (2, 0, 0), 2: (0, 3, 0), 3: (-4, -4, 0), 4: (1, -2, 0), 5: (-2, 2, 0)}
PESOS = {1: 2, 2: 1, 3: 1, 4: 3, 5: 2}


def comprobar(condicion, mensaje):
    """Termina con error si la condición es falsa."""
    if not condicion:
        print("ERROR: " + mensaje)
        sys.exit(1)


def norm(q):
    """Normaliza un punto del plano tropical con q3 = 0."""
    return tuple(Fr(q[i]) - Fr(q[2]) for i in range(3))


def fmt(q):
    """Escribe un punto normalizado como (q1, q2)."""
    def f(x):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    return "(" + ", ".join(f(x) for x in q[:2]) + ")"


# ---------------------------------------------------------------------------
# Geometría
# ---------------------------------------------------------------------------

C = {p: norm(c) for p, c in APICES.items()}
P = sorted(C)
n = sum(PESOS[p] for p in P)


def posicion_general():
    """PG: las tres diferencias c_{p',j} - c_{p,j} son distintas dos a dos."""
    for p, q in combinations(P, 2):
        d = [C[q][j] - C[p][j] for j in range(3)]
        if len(set(d)) < 3:
            return False
    return True


def sector(q, p):
    """Sector abierto de L_p que contiene a q (1, 2 o 3), o 0 si q está en L_p."""
    v = [q[i] - C[p][i] for i in range(3)]
    m = max(v)
    if v.count(m) >= 2:
        return 0
    return v.index(m) + 1


def tipo(q):
    """Tipo estricto s(q)."""
    s = [0, 0, 0]
    for p in P:
        i = sector(q, p)
        if i:
            s[i - 1] += PESOS[p]
    return tuple(s)


def punto_rayo(p, j, t):
    """Punto c_p - t e_j, normalizado."""
    q = list(C[p])
    q[j - 1] -= t
    return norm(q)


def cruce_rayo(p, j, q):
    """Parámetro t > 0 en que el rayo rho_j(c_p) corta L_q, o None (lema de cruce)."""
    otros = [i for i in (1, 2, 3) if i != j]
    const = {i: C[p][i - 1] - C[q][i - 1] for i in otros}
    beta = max(otros, key=lambda i: const[i])
    t = (C[p][j - 1] - C[q][j - 1]) - const[beta]
    return t if t > 0 else None


# ---------------------------------------------------------------------------
# Complejo de celdas acotadas
# ---------------------------------------------------------------------------

def complejo():
    # Cruces: cada par de rectas se corta una vez.
    cruces = {}
    sobre_rayo = {(p, j): [] for p in P for j in (1, 2, 3)}
    for p in P:
        for j in (1, 2, 3):
            for q in P:
                if q == p:
                    continue
                t = cruce_rayo(p, j, q)
                if t is not None:
                    v = punto_rayo(p, j, t)
                    sobre_rayo[(p, j)].append((t, v))
                    cruces.setdefault(v, set()).update({p, q})
    # Control del Hecho 1: cada par de rectas tiene un solo cruce.
    for p, q in combinations(P, 2):
        k = sum(1 for v, B in cruces.items() if p in B and q in B)
        comprobar(k == 1, f"el par {p},{q} tiene {k} cruces")
    vertices = {C[p]: ("apice", p) for p in P}
    for v in cruces:
        comprobar(v not in vertices, "un cruce coincide con un ápice")
        vertices[v] = ("cruce", frozenset(cruces[v]))
    # Aristas acotadas sobre cada rayo.
    aristas = []
    for (p, j), lista in sobre_rayo.items():
        pts = [C[p]] + [v for t, v in sorted(set(lista))]
        for a, b in zip(pts, pts[1:]):
            aristas.append((a, b, p, j))
    return cruces, vertices, aristas


def caras(vertices, aristas):
    """Caras acotadas del grafo plano de aristas acotadas (recorrido por medias aristas)."""
    vec = {}
    for a, b, p, j in aristas:
        vec.setdefault(a, []).append(b)
        vec.setdefault(b, []).append(a)

    def ang(u, w):
        return atan2(float(w[1] - u[1]), float(w[0] - u[0]))

    orden = {u: sorted(ws, key=lambda w: ang(u, w)) for u, ws in vec.items()}
    usadas = set()
    resultado = []
    for a, b, p, j in aristas:
        for u, v in ((a, b), (b, a)):
            if (u, v) in usadas:
                continue
            ciclo = []
            x, y = u, v
            while (x, y) not in usadas:
                usadas.add((x, y))
                ciclo.append(x)
                lst = orden[y]
                k = lst.index(x)
                z = lst[(k - 1) % len(lst)]
                x, y = y, z
            area = sum(ciclo[i][0] * ciclo[(i + 1) % len(ciclo)][1]
                       - ciclo[(i + 1) % len(ciclo)][0] * ciclo[i][1]
                       for i in range(len(ciclo)))
            if area > 0:
                resultado.append(ciclo)
    return resultado


# ---------------------------------------------------------------------------
# Álgebra
# ---------------------------------------------------------------------------

def divide(a, b):
    return all(x <= y for x, y in zip(a, b))


def estandar(generadores):
    """Monomios fuera del ideal, hasta grado n."""
    g = []
    for e in product(range(n + 1), repeat=3):
        if sum(e) <= n and not any(divide(m, e) for m in generadores):
            g.append(e)
    return g


def h_dual():
    """Vector h de M = dual de (N_A, a), por dos conteos independientes."""
    elementos = [(p, k) for p in P for k in range(PESOS[p])]
    E = range(len(elementos))
    bloques = [frozenset(B) for B in BLOQUES]

    def rango_N(S):
        pts = {elementos[e][0] for e in S}
        if len(pts) <= 1:
            return len(pts)
        if any(pts <= B for B in bloques):
            return 2
        return 3

    r = n - 3
    # Conteo 1: conjuntos generadores de N = complementos de independientes de M.
    f = [0] * (r + 1)
    for k in range(3, n + 1):
        for S in combinations(E, k):
            if rango_N(S) == 3:
                f[n - k] += 1
    h1 = [0] * (r + 1)
    for i, fi in enumerate(f):
        # sum_i f_i y^i (1-y)^(r-i)
        from math import comb
        for k in range(r - i + 1):
            h1[i + k] += fi * comb(r - i, k) * (-1) ** k
    # Conteo 2: bases de M con actividad interna. h_i = #{B : ia(B) = r - i}.
    def es_base_M(B):
        comp = [e for e in E if e not in B]
        return rango_N(comp) == 3
    bases = [frozenset(B) for B in combinations(E, r) if es_base_M(B)]
    h2 = [0] * (r + 1)
    for B in bases:
        ia = 0
        for e in B:
            cocirc = [x for x in E if x not in B and es_base_M((B - {e}) | {x})]
            if all(e < x for x in cocirc):
                ia += 1
        h2[r - ia] += 1
    return h1, h2, len(bases)


# ---------------------------------------------------------------------------
# Programa
# ---------------------------------------------------------------------------

print("Arreglo de rectas tropicales (convención max), coordenadas (q1, q2) con q3 = 0.")
comprobar(posicion_general(), "el arreglo no está en posición general")
for p in P:
    print(f"  recta {p}: ápice {fmt(C[p])}, peso a_{p} = {PESOS[p]}")
print(f"Masa n = {n}. Posición general: sí.")

cruces, vertices, aristas = complejo()
BLOQUES = sorted({frozenset(B) for B in cruces.values()}, key=lambda B: (-len(B), sorted(B)))
print()
print("Bloques de N_A (rectas por cada cruce):")
for B in BLOQUES:
    print("  {" + ",".join(map(str, sorted(B))) + "}", f"masa {sum(PESOS[p] for p in B)}")
comprobar(all(len(B) in (2, 3) for B in BLOQUES), "un bloque no tiene 2 o 3 puntos")
d = {p: sum(1 for B in BLOQUES if p in B) for p in P}
print("  d_p: " + ", ".join(f"d_{p} = {d[p]}" for p in P))

print()
print("Vértices de X y tipos estrictos s(v):")
gens = []
for v, (clase, dato) in sorted(vertices.items(), key=lambda it: (it[1][0], sorted(it[1][1]) if it[1][0] == "cruce" else [it[1][1]])):
    s = tipo(v)
    gens.append(s)
    if clase == "apice":
        desc = f"ápice de la recta {dato}"
        comprobar(sum(s) == n - PESOS[dato], "grado de un ápice")
    else:
        desc = "cruce de {" + ",".join(map(str, sorted(dato))) + "}"
        comprobar(sum(s) == n - sum(PESOS[p] for p in dato), "grado de un cruce")
    print(f"  {fmt(v):>10}  {desc:<22} s = {s}  grado {sum(s)}")

print()
print("Aristas acotadas: s(e) = max(s(u), s(u')) en cada una (Paso 2).")
for a, b, p, j in aristas:
    mid = tuple((a[i] + b[i]) / 2 for i in range(3))
    se = tipo(mid)
    comprobar(se == tuple(max(x, y) for x, y in zip(tipo(a), tipo(b))), "Paso 2 falla")
    comprobar(sum(se) == n - PESOS[p], "grado de una arista")
print(f"  {len(aristas)} aristas acotadas; sum_p d_p = {sum(d.values())}.")
comprobar(len(aristas) == sum(d.values()), "cantidad de aristas")

regiones = caras(vertices, aristas)
print()
print("Regiones acotadas F: s(F), coloreo phi_F y máximo x^{s(F)-(1,1,1)}:")
maximos_F = []
for ciclo in regiones:
    vs = list(dict.fromkeys(ciclo))
    cen = tuple(sum(v[i] for v in vs) / len(vs) for i in range(3))
    sF = tipo(cen)
    comprobar(sum(sF) == n, "una región no tiene grado n")
    comprobar(sF == tuple(max(tipo(v)[i] for v in vs) for i in range(3)), "Paso 3 falla")
    phi = "".join(str(sector(cen, p)) for p in P)
    m = tuple(x - 1 for x in sF)
    maximos_F.append(m)
    print(f"  vértices {', '.join(fmt(v) for v in vs)}")
    print(f"     s(F) = {sF}, phi_F = {phi} (rectas {''.join(map(str, P))}), máximo {m}")
beta = len(regiones)
beta_formula = 1 - len(BLOQUES) + sum(d[p] - 1 for p in P)
print(f"  beta = {beta}; fórmula 1 - #cruces + sum (d_p - 1) = {beta_formula}.")
comprobar(beta == beta_formula, "beta no coincide con la fórmula")
comprobar(len(vertices) - len(aristas) + beta == 1, "característica de Euler")

print()
gmin = sorted({g for g in gens if not any(h != g and divide(h, g) for h in gens)})
print("Generadores minimales de I_A: " + ", ".join(str(g) for g in gmin))
G = estandar(gens)
grado_max = max(sum(e) for e in G)
hilb = [sum(1 for e in G if sum(e) == k) for k in range(grado_max + 1)]
print(f"Función de Hilbert de R/I_A: {hilb}")
comprobar(not any(sum(e) == n - 2 for e in G), "hay monomios de grado n-2 fuera de I_A")
maxs = sorted(e for e in G if not any(f != e and divide(e, f) for f in G))
print("Máximos de Gamma_A: " + ", ".join(str(m) for m in maxs))
comprobar(sorted(maximos_F) == maxs, "los máximos no son los x^{s(F)-(1,1,1)}")
comprobar(all(sum(m) == n - 3 for m in maxs), "Gamma_A no es puro")

# Numerador desde el complejo y desde la fórmula del teorema.
num_c = [0] * (n + 1)
num_c[0] += 1
for g in gens:
    num_c[sum(g)] -= 1
for a, b, p, j in aristas:
    num_c[n - PESOS[p]] += 1
num_c[n] -= beta
num_f = [0] * (n + 1)
num_f[0] += 1
for B in BLOQUES:
    num_f[n - sum(PESOS[p] for p in B)] -= 1
for p in P:
    num_f[n - PESOS[p]] += d[p] - 1
num_f[n] -= beta
comprobar(num_c == num_f, "numerador del complejo distinto del del teorema")
# (1-y)^3 Hilb
num_h = [0] * (len(hilb) + 4)
for k, c in enumerate(hilb):
    for i, cc in enumerate((1, -3, 3, -1)):
        num_h[k + i] += cc * c
num_h = num_h[:n + 1] + [0] * max(0, n + 1 - len(num_h))
comprobar(num_h[:n + 1] == num_f, "(1-y)^3 Hilb no es el numerador del teorema")
print("Numerador (1-y)^3 Hilb, coeficientes de y^0 a y^n: " + str(num_f))

h1, h2, nb = h_dual()
print()
print(f"Vector h de M = (N_A, a)^*, por conjuntos generadores de N: {h1}")
print(f"Vector h de M, por actividad interna de sus {nb} bases:       {h2}")
comprobar(h1 == h2, "los dos conteos de h difieren")
comprobar(h1 == hilb, "Hilb(R/I_A) no es el vector h del dual")
print("Conclusión: Hilb(R/I_A) = h(M), y Gamma_A es un ideal de orden puro de grado n - 3.")
print("Todas las comprobaciones pasaron.")
