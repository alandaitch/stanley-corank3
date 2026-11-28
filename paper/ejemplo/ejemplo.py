#!/usr/bin/env python3
"""Ejemplo trabajado del algoritmo D' y del ideal Gamma.

El programa sigue las secciones 1 a 4 del artículo.
No importa código del repositorio.
Cada ejemplo imprime datos, rondas, cadenas, pisos, maximales y h-vector.
Cualquier comprobación fallida termina el programa con error.
Uso: python3 ejemplo.py
"""
import sys
from itertools import combinations
from math import comb


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

def comprobar(condicion, mensaje):
    """Termina con error si la condición es falsa."""
    if not condicion:
        print("ERROR: " + mensaje)
        sys.exit(1)


def titulo(texto, nivel=1):
    marca = "=" if nivel == 1 else "-"
    print()
    print(marca * 72)
    print(texto)
    print(marca * 72)


# ---------------------------------------------------------------------------
# Espacios lineales
# ---------------------------------------------------------------------------

def plano_afin(q):
    """Plano afín sobre F_q, con q primo. Devuelve (n, rectas)."""
    puntos = [(x, y) for x in range(q) for y in range(q)]
    indice = {p: i for i, p in enumerate(puntos)}
    rectas = set()
    for (x0, y0) in puntos:
        for (dx, dy) in puntos:
            if (dx, dy) == (0, 0):
                continue
            recta = frozenset(indice[((x0 + t * dx) % q, (y0 + t * dy) % q)]
                              for t in range(q))
            rectas.add(recta)
    return len(puntos), sorted(rectas, key=sorted)


def plano_proyectivo(q):
    """Plano proyectivo sobre F_q, con q primo. Devuelve (n, rectas)."""
    puntos = []
    for v in [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]:
        if v == (0, 0, 0):
            continue
        primero = next(x for x in v if x != 0)
        if primero == 1:
            puntos.append(v)
    rectas = []
    for a in puntos:
        rectas.append(frozenset(i for i, p in enumerate(puntos)
                                if sum(x * y for x, y in zip(a, p)) % q == 0))
    return len(puntos), sorted(set(rectas), key=sorted)


def borrar_punto(n, rectas, punto):
    """Borra un punto. Renumera los puntos restantes. Conserva rectas de 2 puntos o más."""
    nuevo = {p: (p if p < punto else p - 1) for p in range(n) if p != punto}
    salida = []
    for recta in rectas:
        resto = frozenset(nuevo[p] for p in recta if p != punto)
        if len(resto) >= 2:
            salida.append(resto)
    return n - 1, sorted(set(salida), key=sorted)


def validar_espacio(n, rectas):
    """Comprueba que cada par de puntos está en una única recta y que no hay colinealidad total."""
    for a, b in combinations(range(n), 2):
        cuenta = sum(1 for r in rectas if a in r and b in r)
        comprobar(cuenta == 1, "el par %d,%d está en %d rectas" % (a, b, cuenta))
    comprobar(max(len(r) for r in rectas) < n, "todos los puntos son colineales")


# ---------------------------------------------------------------------------
# Datos de la sección 1
# ---------------------------------------------------------------------------

def datos(n, rectas):
    """Calcula L0, K, k, m_L, J, beta_j, R_j y comprueba el lema 1."""
    ordenadas = sorted(rectas, key=lambda r: (-len(r), sorted(r)))
    L0 = ordenadas[0]
    sec = ordenadas[1:]
    K = len(L0)
    k = n - K
    ms = [len(L) - 1 for L in sec]
    J = max(ms) - 1
    beta = {j: sum(1 for m in ms if m >= j + 1) for j in range(0, J + 2)}
    R = {j: sum(max(m - j, 0) for m in ms) for j in range(1, J + 2)}
    b = beta[0]
    comprobar(b == len(sec), "b distinto de la cantidad de rectas secundarias")
    d = {"n": n, "K": K, "k": k, "L0": sorted(L0), "sec": sec, "ms": ms,
         "J": J, "beta": beta, "R": R, "b": b}
    return d


def mostrar_datos(d):
    n, K, k, J, b = d["n"], d["K"], d["k"], d["J"], d["b"]
    tamanos = {}
    for r in [d["L0"]] + d["sec"]:
        tamanos[len(r)] = tamanos.get(len(r), 0) + 1
    print("n = %d, K = %d, k = n - K = %d" % (n, K, k))
    print("Recta máxima L0 = %s" % (d["L0"],))
    print("Tamaños de rectas (tamaño: cantidad): %s"
          % ", ".join("%d: %d" % (t, tamanos[t]) for t in sorted(tamanos, reverse=True)))
    print("Rectas secundarias: %d. Valores m_L = |L|-1: %s"
          % (len(d["sec"]), ", ".join("%d x%d" % (m, d["ms"].count(m))
                                      for m in sorted(set(d["ms"]), reverse=True))))
    print("J = max m_L - 1 = %d" % J)
    print("beta_j = #{L: m_L >= j+1}: %s"
          % ", ".join("beta_%d = %d" % (j, d["beta"][j]) for j in range(0, J + 1)))
    print("b = beta_0 = %d" % b)
    print("R_j = sum (m_L - j)^+: %s"
          % ", ".join("R_%d = %d" % (j, d["R"][j]) for j in range(1, J + 2)))
    for j in range(1, J + 1):
        comprobar(d["R"][j] - d["R"][j + 1] == d["beta"][j], "R_j - R_{j+1} distinto de beta_j")
    print("Comprobación R_j - R_{j+1} = beta_j para 1 <= j <= J: correcta")


def lema1(d):
    """Comprueba las desigualdades e identidades del lema 1."""
    n, K, k, J, b, R, beta = d["n"], d["K"], d["k"], d["J"], d["b"], d["R"], d["beta"]
    if J < 1:
        print("J = 0: el lema 1 no se aplica. Las cadenas son vacías.")
        return
    A = K * k + comb(k, 2)
    suma = 2 * R[1] + sum(R[j] for j in range(2, J + 1)) + b
    comprobar(J <= min(K - 2, k - 1), "falla J <= min(K-2, k-1)")
    comprobar(A == suma, "falla la identidad del área")
    print("Lema 1: J = %d <= min(K-2, k-1) = %d" % (J, min(K - 2, k - 1)))
    print("Lema 1: A = Kk + C(k,2) = %d = 2R_1 + R_2 + ... + R_J + b = %d" % (A, suma))
    for i in range(1, J + 1):
        B = beta[i]
        izq, der = R[i] - k, comb(B, 2) - i * B
        comprobar(izq <= der, "falla (1) en i = %d" % i)
        print("Lema 1, (1), i = %d: R_i - k = %d <= C(B,2) - iB = %d (B = %d)" % (i, izq, der, B))
    cota = k // 2 + comb(J, 2) + J
    comprobar(b >= cota, "falla (2)")
    print("Lema 1, (2): b = %d >= floor(k/2) + C(J,2) + J = %d" % (b, cota))


# ---------------------------------------------------------------------------
# Algoritmo D' (sección 2)
# ---------------------------------------------------------------------------

def algoritmo_dprima(d):
    """Ejecuta D' paso a paso. Devuelve las cadenas y las filas que ocupa cada etiqueta."""
    K, k, J, R = d["K"], d["k"], d["J"], d["R"]
    nu = [0] + [R[j] for j in range(1, J + 1)]
    # Cada fila es (largo, identidad). Las filas largas tienen identidades distintas.
    filas = [(k, i) for i in range(K)] + [(l, K + l) for l in range(k - 1, 0, -1)]
    libres = sorted(filas, key=lambda r: (-r[0], r[1]))
    comprobar(len(libres) == K + k - 1, "tablero de tamaño incorrecto")
    cadenas = []
    ocupacion = []   # por cadena: lista de (nivel, etiqueta, [largos de filas])
    usadas = set()
    p = J
    ronda = 0
    print("Tablero: %d filas de largo %d y una fila de cada largo %d..1"
          % (K, k, k - 1))
    while p >= 1:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            print("Todas las necesidades activas son 0. D' termina.")
            break
        ronda += 1
        comprobar(len(libres) >= p + 1, "falta la fila f_p")
        f = [r[0] for r in libres]
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        for i in range(p + 1):
            comprobar(u[i] <= f[i], "oferta mayor que la fila f_i")
        for i in range(p):
            comprobar(u[i] - u[i + 1] in (0, 1), "diferencia de ofertas fuera de {0,1}")
            comprobar(u[i] != u[i + 1] or u[i] == k, "ofertas iguales distintas de k")
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        print()
        print("Ronda %d: niveles activos p = %d" % (ronda, p))
        print("  Filas libres (largos, decreciente): %s" % f)
        print("  f_p = f_%d = %d" % (p, fp))
        print("  Ofertas u_0..u_%d = %s" % (p, u))
        print("  Necesidades nu_1..nu_%d = %s" % (p, nu[1:p + 1]))
        print("  Prefijo regular q = %d" % q)
        pagos = {}    # nivel -> (etiqueta, tipo, largos de filas)
        retiradas = []
        for i in range(1, q + 1):
            etiqueta = u[i]
            usadas_ahora = [libres[0], libres[1]] if i == 1 else [libres[i]]
            for r in usadas_ahora:
                comprobar(r[0] >= etiqueta, "fila insuficiente en pago regular")
            pagos[i] = (etiqueta, "regular", [r[0] for r in usadas_ahora])
            retiradas.extend(usadas_ahora)
        for i in range(1, q + 1):
            nu[i] -= pagos[i][0]
            print("  Pago regular, nivel %d: etiqueta %d, ocupa filas de largo %s, nu_%d queda en %d"
                  % (i, pagos[i][0], pagos[i][2], i, nu[i]))
        comprobar(len(retiradas) == (q + 1 if q > 0 else 0), "cantidad de filas regulares incorrecta")
        for r in retiradas:
            libres.remove(r)
        previo = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            comprobar(previo is None or rho < previo or rho == previo == 0,
                      "restos de salida no decrecen estrictamente (lema 3)")
            previo = rho
            if rho == 0:
                print("  Salida, nivel %d: resto 0, sin etiqueta" % i)
                continue
            if i - 1 in pagos:
                comprobar(pagos[i - 1][0] > rho or (pagos[i - 1][0] == k and rho == k),
                          "etiqueta de salida no menor que la anterior")
            tomadas = []
            for _ in range(2 if i == 1 else 1):
                candidatas = [r for r in libres if r[0] >= rho]
                comprobar(len(candidatas) > 0, "no hay fila suficiente para la salida")
                fila = min(candidatas, key=lambda r: (r[0], r[1]))
                libres.remove(fila)
                tomadas.append(fila)
            pagos[i] = (rho, "salida", [r[0] for r in tomadas])
            retiradas.extend(tomadas)
            nu[i] = 0
            print("  Salida, nivel %d: etiqueta %d, retira filas (reservas) de largo %s"
                  % (i, rho, pagos[i][2]))
        niveles = sorted(pagos)
        comprobar(niveles == list(range(1, len(niveles) + 1)),
                  "los pagos positivos no ocupan niveles consecutivos desde 1")
        cadena = [pagos[i][0] for i in niveles]
        for r in retiradas:
            comprobar(r[1] not in usadas, "fila usada dos veces")
            usadas.add(r[1])
        if cadena:
            cadenas.append(cadena)
            ocupacion.append([(i, pagos[i][0], pagos[i][2], pagos[i][1]) for i in niveles])
        print("  Cadena de la ronda: %s" % (cadena,))
        print("  Necesidades al final: nu_1..nu_%d = %s" % (p, nu[1:p + 1]))
        p = q
    comprobar(all(x == 0 for x in nu[1:]), "quedan necesidades sin pagar")
    print()
    print("Filas libres al terminar (largos): %s" % [r[0] for r in libres])
    return cadenas, ocupacion


def validar_cadenas(d, cadenas):
    """Comprueba (C1) y (C2). La condición (C3) se comprueba dentro de D'."""
    J, R = d["J"], d["R"]
    for c in cadenas:
        comprobar(1 <= len(c) <= J, "cadena de largo inválido")
        for j in range(len(c) - 1):
            comprobar(c[j] > c[j + 1] or (c[j] == c[j + 1] == d["k"]), "falla (C1)")
        for t in c:
            comprobar(1 <= t <= d["k"], "etiqueta fuera de [1,k]")
    for i in range(1, J + 1):
        suma = sum(c[i - 1] for c in cadenas if len(c) >= i)
        comprobar(suma == R[i], "falla (C2) en el nivel %d" % i)
        print("(C2) nivel %d: suma de etiquetas = %d = R_%d" % (i, suma, i))
    print("(C1) y (C3): correctas")


# ---------------------------------------------------------------------------
# Pisos, escaleras e ideal (sección 4)
# ---------------------------------------------------------------------------

def ladrillo(cadena, s):
    """Tamaño del ladrillo de una cadena en el piso s: 1 + etiquetas >= s."""
    return 1 + sum(1 for t in cadena if t >= s)


def construir_pisos(d, cadenas):
    """Construye la composición de cada piso con la regla de anidamiento."""
    n, k = d["n"], d["k"]
    pisos = {}
    # Piso 1: ladrillos de todas las cadenas y unidades sueltas.
    partes = [(c, ladrillo(cadenas[c], 1)) for c in range(len(cadenas))]
    ancho = n - 1
    sueltas = ancho - sum(w for _, w in partes)
    comprobar(sueltas >= 0, "los ladrillos no caben en el piso 1")
    partes += [(None, 1)] * sueltas
    for s in range(1, k + 1):
        W = n - s
        # Comprobaciones del piso s.
        comprobar(sum(w for _, w in partes) == W, "suma del piso %d incorrecta" % s)
        comprobar(len(partes) >= 2, "piso %d con una sola parte" % s)
        esperados = {c: ladrillo(cadenas[c], s) for c in range(len(cadenas))
                     if cadenas[c][0] >= s}
        reales = {tag: w for tag, w in partes if tag is not None}
        comprobar(esperados == reales, "ladrillos del piso %d distintos de la fórmula" % s)
        pisos[s] = list(partes)
        if s == k:
            break
        # Paso de s a s+1.
        afectados = [i for i, (tag, w) in enumerate(partes)
                     if tag is not None and s in cadenas[tag]]
        for i in afectados:
            comprobar(sum(1 for t in cadenas[partes[i][0]] if t == s) == 1,
                      "un ladrillo pierde más de una unidad")
        nuevas = []
        if afectados:
            ultimo = afectados[-1]
            for i, (tag, w) in enumerate(partes):
                if i in afectados:
                    nuevas.append((tag, w - 1))
                    if i != ultimo:
                        nuevas.append((None, 1))
                else:
                    nuevas.append((tag, w))
        else:
            posiciones = [i for i, (tag, w) in enumerate(partes) if tag is None]
            comprobar(len(posiciones) > 0, "no hay unidad suelta para quitar")
            quitar = posiciones[-1]
            nuevas = [x for i, x in enumerate(partes) if i != quitar]
        partes = [((None, 1) if (tag is not None and w == 1) else (tag, w))
                  for tag, w in nuevas]
    return pisos


def cortes(partes):
    acum, salida = 0, []
    for _, w in partes[:-1]:
        acum += w
        salida.append(acum)
    return salida


def escalera(W, cs):
    celdas = set()
    for l in cs:
        for x in range(W - l):
            for y in range(l):
                celdas.add((x, y))
    return celdas


def ideal(d, pisos):
    """Arma Gamma, comprueba cierre, pureza y anidamiento. Devuelve (celdas, maximales)."""
    n, k = d["n"], d["k"]
    escaleras = {}
    celdas = set()
    for s in range(1, k + 1):
        W = n - s
        cs = cortes(pisos[s])
        escaleras[s] = escalera(W, cs)
        for (x, y) in escaleras[s]:
            celdas.add((x, y, s - 1))
    for s in range(1, k):
        comprobar(escaleras[s + 1] <= escaleras[s], "escaleras no anidadas en el piso %d" % s)
        viejos = set(cortes(pisos[s]))
        for l in cortes(pisos[s + 1]):
            comprobar(l in viejos or (l + 1) in viejos, "corte nuevo no es l ni l-1")
    for (x, y, z) in celdas:
        for pred in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(pred) >= 0:
                comprobar(pred in celdas, "Gamma no es cerrado por divisores")
    maximales = sorted(m for m in celdas
                       if (m[0] + 1, m[1], m[2]) not in celdas
                       and (m[0], m[1] + 1, m[2]) not in celdas
                       and (m[0], m[1], m[2] + 1) not in celdas)
    for m in maximales:
        comprobar(sum(m) == n - 3, "maximal %s de grado %d, no n-3" % (m, sum(m)))
    esperados = sorted((n - s - l - 1, l - 1, s - 1)
                       for s in range(1, k + 1) for l in cortes(pisos[s]))
    comprobar(esperados == maximales, "maximales distintos de (W-l-1, l-1, s-1)")
    return celdas, maximales


def hilbert(celdas, n):
    h = [0] * (n - 2)
    for c in celdas:
        comprobar(sum(c) <= n - 3, "monomio de grado mayor que n-3")
        h[sum(c)] += 1
    return h


# ---------------------------------------------------------------------------
# h-vector por caminos independientes del ideal
# ---------------------------------------------------------------------------

def h_desde_bases_del_dual(n, rectas):
    """Camino A: cuenta independientes de M con las bases de N = M*.

    Una base de N es un triple no colineal.
    I es independiente en M si su complemento contiene una base de N.
    """
    masks_rectas = [sum(1 << p for p in r) for r in rectas]
    bases = []
    for t in combinations(range(n), 3):
        m = sum(1 << p for p in t)
        if not any(m & mr == m for mr in masks_rectas):
            bases.append(m)
    todos = (1 << n) - 1
    r = n - 3
    f = [0] * (r + 1)
    for I in range(1 << n):
        comp = todos & ~I
        if any(b & comp == b for b in bases):
            f[bin(I).count("1")] += 1
    # sum_i f_i t^i (1-t)^(r-i) = sum_j h_j t^j
    h = [sum(f[i] * (-1) ** (j - i) * comb(r - i, j - i) for i in range(j + 1))
         for j in range(r + 1)]
    return f, h, len(bases)


def h_desde_numerador(n, rectas):
    """Camino B: fórmula del numerador. (1-y)^3 H = 1 - sum_L y^(n-|L|) + términos de grado n-1, n."""
    num = [0] * (n + 1)
    num[0] = 1
    for L in rectas:
        num[n - len(L)] -= 1
    cur = num[:]
    for _ in range(3):
        acc, salida = 0, []
        for v in cur:
            acc += v
            salida.append(acc)
        cur = salida
    return cur[:n - 2]


# ---------------------------------------------------------------------------
# Ejemplo completo
# ---------------------------------------------------------------------------

def ejemplo(nombre, n, rectas):
    titulo("EJEMPLO: " + nombre)
    validar_espacio(n, rectas)
    print("Espacio lineal válido: %d puntos, %d rectas." % (n, len(rectas)))

    titulo("1. Datos", 2)
    d = datos(n, rectas)
    mostrar_datos(d)
    lema1(d)

    titulo("2. Algoritmo D'", 2)
    if d["J"] >= 1:
        cadenas, ocupacion = algoritmo_dprima(d)
    else:
        cadenas, ocupacion = [], []
        print("J = 0: no hay rondas.")

    titulo("3. Cadenas", 2)
    for i, (c, oc) in enumerate(zip(cadenas, ocupacion), 1):
        print("Cadena %d: %s" % (i, c))
        for (nivel, etiqueta, largos, tipo) in oc:
            print("    nivel %d, etiqueta %d (%s), filas de largo %s"
                  % (nivel, etiqueta, tipo, largos))
    validar_cadenas(d, cadenas)

    titulo("4. Pisos", 2)
    pisos = construir_pisos(d, cadenas)
    for s in range(1, d["k"] + 1):
        partes = pisos[s]
        W = d["n"] - s
        texto = ", ".join(("%d" % w) if tag is None else ("%d[c%d]" % (w, tag + 1))
                          for tag, w in partes)
        print("Piso %d (W = %d): (%s)  cortes %s" % (s, W, texto, cortes(partes)))
    # Conteo de partes por tamaño (sección 4).
    print()
    t = {}
    for s in range(1, d["k"] + 1):
        for _, w in pisos[s]:
            t[w] = t.get(w, 0) + 1
    for c in sorted(t):
        formula = sum(1 for m in d["ms"] if m + 1 >= c + 1)
        comprobar(t[c] == formula, "t_%d distinto de #{L: |L| >= %d}" % (c, c + 1))
        print("t_%d = %d = #{L != L0: |L| >= %d}" % (c, t[c], c + 1))
    A = d["K"] * d["k"] + comb(d["k"], 2)
    comprobar(sum(c * t[c] for c in t) == A, "sum c t_c distinto de A")
    print("sum c t_c = %d = A" % A)

    titulo("5. Ideal Gamma", 2)
    celdas, maximales = ideal(d, pisos)
    print("Monomios de Gamma: %d" % len(celdas))
    print("Cierre por divisores, anidamiento de escaleras y maximales (W-l-1, l-1, s-1): correctos")
    print("Monomios maximales (x, y, z) con grado n-3 = %d: %d en total" % (n - 3, len(maximales)))
    for s in range(1, d["k"] + 1):
        ms_ = [m for m in maximales if m[2] == s - 1]
        print("  piso %d: %s" % (s, ms_))
    print("Pureza: todos los maximales tienen grado %d" % (n - 3))

    titulo("6. h-vector y función de Hilbert", 2)
    f, hA, nb = h_desde_bases_del_dual(n, rectas)
    hB = h_desde_numerador(n, rectas)
    hG = hilbert(celdas, n)
    print("Bases del dual N (triples no colineales): %d" % nb)
    print("f-vector de M (independientes por tamaño 0..%d): %s" % (n - 3, f))
    print("h-vector, camino A (bases del dual y f-vector): %s" % hA)
    print("h-vector, camino B (fórmula del numerador):     %s" % hB)
    print("Función de Hilbert de Gamma:                    %s" % hG)
    comprobar(hA == hB, "los caminos A y B dan h-vectores distintos")
    comprobar(hA == hG, "la función de Hilbert de Gamma difiere del h-vector")
    print("Igualdad h = Hilbert(Gamma): correcta")
    return d


def main():
    ejemplos = []
    n, r = plano_proyectivo(3)
    ejemplos.append(("PG(2,3)", n, r))
    n, r = plano_afin(3)
    ejemplos.append(("AG(2,3)", n, r))
    n2, r2 = borrar_punto(*plano_proyectivo(3), 0)
    ejemplos.append(("PG(2,3) menos un punto (rectas de tamaños 4 y 3)", n2, r2))
    for nombre, n, r in ejemplos:
        ejemplo(nombre, n, r)
    titulo("RESULTADO")
    print("Todas las comprobaciones pasaron en %d ejemplos." % len(ejemplos))


if __name__ == "__main__":
    main()
