# Control por computo de las clases probadas en prueba_HI_INFORME.md.
# Cada orden omega se arma con la regla explicita de la prueba (no con busqueda) y se controla con control_F,
# que mira (E1) con la definicion.
# Uso: python3 prueba_HI_clases.py
import random, itertools, time
from particulas import control_F, orden_de_lugares, patron_al_azar
from buscar_sigma import buscar

def armar(k, color):
    """color(i, j) -> etiqueta. Devuelve (bloques, indice de etiqueta)."""
    bl = {}
    for i in range(k):
        for j in range(i + 1, k): bl.setdefault(color(i, j), []).append((i, j))
    cols = list(bl); return [bl[c] for c in cols], {c: n for n, c in enumerate(cols)}

def zig(n):
    r = []; a, b = 0, n - 1
    while a <= b:
        r.append(a)
        if a != b: r.append(b)
        a += 1; b -= 1
    return r

# ---- Teorema Z2: Z_2^n, sigma = 0..2^n-1, omega por la clave 0.a_1...a_b 1 ----
def omega_z2(n):
    def clave(c):
        b = c.bit_length() - 1
        return (2 * (c - (1 << b)) + 1) / (1 << (b + 1))
    return sorted(range(1, 1 << n), key=clave)

# ---- Teorema C: Z_n con sumas, sigma en zigzag ----
def omega_ciclico(n):
    m2 = (n + 1) // 2 if n % 4 == 1 else n // 2   # corte: el residuo del medio va como b si n = 1 mod 4
    pos = {}
    for c in range(n):
        if c < m2: j = c + 1; lado = -1 if j % 2 == 0 else 1     # b_j = j - 1: izquierda si j par
        else: j = n - c; lado = -1 if j % 2 == 1 else 1          # t_j = n - j: izquierda si j impar
        pos[c] = lado * j
    return sorted(range(n), key=lambda c: pos[c])

# ---- Teorema S: sumas enteras sobre {0..n-1}, sigma en zigzag ----
def omega_sumas(n):
    L = lambda p: p              # color L_p = p, 1 <= p <= n-1
    U = lambda q: 2 * n - 2 - q  # color U_q, 1 <= q <= n-2
    om = []
    i = 1
    while 2 * i <= n - 1: om += [L(2 * i), U(2 * i - 1)]; i += 1
    der = []
    i = 1
    while 2 * i + 1 <= n - 1: der.append([L(2 * i + 1), U(2 * i)]); i += 1
    for par in reversed(der): om += par
    om.append(L(1))
    return om

def control_familias(log):
    t0 = time.time()
    for n in range(1, 9):
        k = 1 << n; B, I = armar(k, lambda i, j: i ^ j)
        assert control_F(k, B, list(range(k)), [I[c] for c in omega_z2(n)]), n
    log("Teorema Z2: Z_2^n con n = 1..8 (k hasta 256): omega explicito valido en todos (%.0f s)" % (time.time() - t0))
    t0 = time.time()
    for n in range(2, 401):
        B, I = armar(n, lambda i, j: (i + j) % n)
        assert control_F(n, B, zig(n), [I[c] for c in omega_ciclico(n) if c in I]), n
    log("Teorema C: Z_n con sumas, n = 2..400, sigma zigzag: omega explicito valido en todos (%.0f s)" % (time.time() - t0))
    t0 = time.time()
    for n in range(2, 201):
        m = 2 * n - 1; k = 2 * n
        col = lambda i, j: (i + j) % m if j < m else (2 * i) % m
        B, I = armar(k, col)
        sigma = [m] + zig(m)   # el infinito primero
        assert control_F(k, B, sigma, [I[c] for c in omega_ciclico(m)]), n
    log("Corolario GK: GK_2n con n = 2..200 (k hasta 400), infinito primero y zigzag: omega del Teorema C valido (%.0f s)" % (time.time() - t0))
    t0 = time.time()
    for n in range(2, 401):
        B, I = armar(n, lambda i, j: i + j)
        assert control_F(n, B, zig(n), [I[c] for c in omega_sumas(n)]), n
    log("Teorema S: sumas enteras sobre {0..n-1}, n = 2..400, sigma zigzag: omega explicito valido en todos (%.0f s)" % (time.time() - t0))

# ---- Lema J (union) ----
def solucion(k, bloques, rng):
    s, _ = buscar(k, bloques, rng, 10 ** 6); assert s is not None
    return s, orden_de_lugares(k, bloques, s)

def control_union(log, casos, rng):
    t0 = time.time(); tot = 0
    for caso in range(casos):
        m = rng.randint(1, 6); n = rng.randint(m, 7); comparte = (m == n and rng.random() < 0.5)
        PA = patron_al_azar(m, rng, 0.9, 3) if m >= 2 else []
        PB = [list(b) for b in PA] if comparte else (patron_al_azar(n, rng, 0.9, 3) if n >= 2 else [])
        # etiquetas: colores de A = ("A", i); de B = ("A", i) si comparte, si no ("B", i); cruzados = ("X", s)
        colA = {e: ("A", i) for i, b in enumerate(PA) for e in b}
        colB = {e: (("A" if comparte else "B"), i) for i, b in enumerate(PB) for e in b}
        # cuadrado latino n x n al azar (ciclico con filas, columnas y simbolos permutados); A usa m filas
        pf, pc, ps = rng.sample(range(n), n), rng.sample(range(n), n), rng.sample(range(n), n)
        lat = lambda i, j: ps[(pf[i] + pc[j]) % n]
        k = m + n
        def color(x, y):
            if y < m: return colA[(x, y)]
            if x >= m: return colB[(x - m, y - m)]
            return ("X", lat(x, y - m))
        B, I = armar(k, color)
        sA, oA = solucion(m, PA, rng) if m >= 2 else ([0], [])
        if comparte: sB, oB = sA, []
        else: sB, oB = solucion(n, PB, rng) if n >= 2 else ([0], [])
        # omega_0: los colores de A en el orden de oA, despues los de B (si no comparte)
        om0 = [("A", i) for i in oA] + ([] if comparte else [("B", i) for i in oB])
        # T_B(1): colores del primer punto de sigma_B dentro de B
        b1 = sB[0]; TB1 = set()
        for (x, y), c in colB.items():
            if b1 in (x, y): TB1.add(c)
        om = []; cruz = [("X", s) for s in range(n)]; it = iter(cruz)
        om.append(next(it))
        for c in om0:
            om.append(c)
            if c in TB1: om.append(next(it))
        assert len(om) == len(I), (len(om), len(I))
        sigma = list(sA) + [m + v for v in sB]
        assert control_F(k, B, sigma, [I[c] for c in om]), (PA, PB, comparte)
        tot += 1
    log("Lema J: %d uniones al azar (|A| de 1 a 6, |B| de |A| a 7, la mitad con A y B iguales cuando |A| = |B|): omega de la prueba valido en todas (%.0f s)" % (tot, time.time() - t0))

# ---- Lema U ----
def control_U(log, casos, rng):
    t0 = time.time(); tot = 0
    while tot < casos:
        k = rng.randint(3, 8); P = patron_al_azar(k - 1, rng, 0.9, 3)   # patron sobre 0..k-2; v = k-1 se agrega
        s, om = solucion(k - 1, P, rng); x = s[0]
        colsx = [i for i, b in enumerate(P) if any(x in e for e in b)]
        # v toma un color de x en cada lugar de x que no toca... armamos v con todos los colores de x posibles
        bl = [list(b) for b in P]; libres = [t for t in range(k - 1) if t != x]; rng.shuffle(libres)
        # pares (v, t): intentar meterlos en lugares de x que no tocan t; si no, lugar nuevo
        usados = set(); ok = True
        for t in libres:
            cand = [i for i in colsx if i not in usados and all(t not in e for e in bl[i])]
            if cand: i = rng.choice(cand); bl[i].append((t, k - 1)); usados.add(i)
            else: bl.append([(t, k - 1)])
        bl.append([(x, k - 1)])
        cv = set(i for i, b in enumerate(bl) if any(k - 1 in e for e in b))
        if not set(colsx) <= cv: continue      # la hipotesis del Lema U no vale: descartar
        r = orden_de_lugares(k, bl, [k - 1] + list(s))
        assert r is not None and control_F(k, bl, [k - 1] + list(s), r), (bl, s)
        tot += 1
    log("Lema U: %d casos al azar con la hipotesis (k de 3 a 8): poner v primero siempre sirve (%.0f s)" % (tot, time.time() - t0))

if __name__ == "__main__":
    def log(s): print(s, flush=True)
    rng = random.Random(11)
    control_familias(log)
    control_union(log, 2000, rng)
    control_U(log, 2000, rng)
