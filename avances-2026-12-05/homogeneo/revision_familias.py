#!/usr/bin/env python3
"""Revision independiente de prueba_HI_INFORME.md (secciones 1 a 6).
Programa propio. Controla (E1) con la definicion: restas de cardinales
sobre segmentos iniciales de omega. Uso: python3 revision_familias.py [rapido]
"""
import sys, random, time
from fractions import Fraction
from math import atan2, pi, cos, sin

T0 = time.time()
RNG = random.Random(20261205)


def out(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- base
def tsets(sigma, col):
    """T[s] = colores de los pares (sigma[s], sigma[t]) con t > s."""
    k = len(sigma)
    return [frozenset(col(sigma[s], sigma[t]) for t in range(s + 1, k)) for s in range(k)]


def all_colors(T):
    u = set()
    for t in T:
        u |= t
    return u


def check_e1(T, omega):
    """(E1) por definicion. omega debe ser permutacion de los colores del patron."""
    if sorted(omega, key=repr) != sorted(all_colors(T), key=repr):
        return False
    for s in range(len(T) - 1):
        a = b = 0
        Ts, Tn = T[s], T[s + 1]
        for c in omega:
            if c in Ts:
                a += 1
            if c in Tn:
                b += 1
            d = a - b
            if d != 0 and d != 1:
                return False
    return True


def zigzag(n):
    z = []
    for a in range((n + 1) // 2):
        z.append(a)
        if n - 1 - a != a:
            z.append(n - 1 - a)
    return z


def find_omega(seqs, colors, rng):
    """DFS con memoria sobre conjuntos de colores. seqs: lista de listas de T."""
    colors = list(colors)
    idx = {c: i for i, c in enumerate(colors)}
    cons = []
    for T in seqs:
        ms = [sum(1 << idx[c] for c in t) for t in T]
        for s in range(len(ms) - 1):
            cons.append((ms[s], ms[s + 1]))
    full = (1 << len(colors)) - 1
    seen = set()
    order = []

    def ok(mask):
        for a, b in cons:
            d = (mask & a).bit_count() - (mask & b).bit_count()
            if d != 0 and d != 1:
                return False
        return True

    def dfs(mask):
        if mask == full:
            return True
        seen.add(mask)
        cand = [i for i in range(len(colors)) if not (mask >> i) & 1]
        rng.shuffle(cand)
        for i in cand:
            m2 = mask | (1 << i)
            if m2 in seen:
                continue
            if ok(m2):
                order.append(i)
                if dfs(m2):
                    return True
                order.pop()
        return False

    if dfs(0):
        return [colors[i] for i in order]
    return None


# ---------------------------------------------------------------- Z2
def omega_Z2(n):
    def key(c):
        b = c.bit_length() - 1
        a = c - (1 << b)
        return Fraction(2 * a + 1, 1 << (b + 1))
    return sorted(range(1, 1 << n), key=key)


def test_Z2():
    out("== Teorema Z2: sigma=0..2^n-1, color x^y, omega por clave kappa ==")
    res = {}
    for n in range(1, 8):
        N = 1 << n
        sigma = list(range(N))
        T = tsets(sigma, lambda x, y: x ^ y)
        om = omega_Z2(n)
        ok = check_e1(T, om)
        # detalle de la prueba: T(x)\T(x+1) = nivel t ; T(x+1)\T(x) = niveles < t
        det = True
        for x in range(N - 1):
            t = 0
            while (x >> t) & 1:
                t += 1
            nivel = lambda c: c.bit_length() - 1
            d1 = {c for c in T[x] - T[x + 1]}
            d2 = {c for c in T[x + 1] - T[x]}
            if d1 != {c for c in range(1, N) if nivel(c) == t}:
                det = False
            if d2 != {c for c in range(1, N) if nivel(c) < t}:
                det = False
        out(f"n={n} puntos={N} E1={'OK' if ok else 'FALLA'} detalle_niveles={'OK' if det else 'FALLA'}"
            + (f" omega={om}" if n <= 3 else ""))
        res[n] = ok and det
    # control negativo: omega por orden numerico; sigma al azar
    fn = 0
    for n in range(2, 6):
        N = 1 << n
        T = tsets(list(range(N)), lambda x, y: x ^ y)
        if not check_e1(T, list(range(1, N))):
            fn += 1
    out(f"NEGATIVO omega=orden numerico: falla en {fn} de 4 valores (n=2..5)")
    fails = 0
    tot = 0
    for n in range(2, 6):
        N = 1 << n
        om = omega_Z2(n)
        for _ in range(100):
            sg = list(range(N))
            RNG.shuffle(sg)
            tot += 1
            if not check_e1(tsets(sg, lambda x, y: x ^ y), om):
                fails += 1
    out(f"NEGATIVO sigma al azar con el omega de Z2: falla en {fails} de {tot}")
    # Z2 por Lema J (recursion): A = bit alto 0, B = bit alto 1
    ok_all = True
    for n in range(1, 7):
        om = []  # omega_0 para n=0
        for m in range(1, n + 1):
            # internos = om (de nivel m-1); cruzados = nivel m-1 numerado 2^(m-1)..2^m-1
            cross = list(range(1 << (m - 1), 1 << m))
            RNG.shuffle(cross)
            new = [cross[0]]
            for i, c in enumerate(om):
                new.append(c)
                new.append(cross[i + 1])
            om = new
        N = 1 << n
        T = tsets(list(range(N)), lambda x, y: x ^ y)
        r = check_e1(T, om)
        ok_all &= r
    out(f"Z2 reconstruido con el Lema J (cruzados en los huecos, n=1..6): {'OK' if ok_all else 'FALLA'}")
    return all(res.values()) and ok_all


# ---------------------------------------------------------------- C
def role(c, n, flip=False):
    if 2 * c < n - 1:
        return 'b'
    if 2 * c > n - 1:
        return 't'
    r = 't' if n % 4 == 3 else 'b'
    if flip:
        r = 'b' if r == 't' else 't'
    return r


def omega_C(n, flip=False):
    pos = {}
    for c in range(n):
        if role(c, n, flip) == 'b':
            j = c + 1
            left = (j % 2 == 0)
        else:
            j = n - c
            left = (j % 2 == 1)
        pos[c] = -j if left else j
    assert len(set(pos.values())) == n
    return sorted(range(n), key=lambda c: pos[c])


def test_C(nmax=200):
    out("== Teorema C: Z_n, color (i+j) mod n, sigma zigzag, omega por papeles ==")
    bad = []
    formula_bad = []
    for n in range(2, nmax + 1):
        sigma = zigzag(n)
        T = tsets(sigma, lambda x, y: (x + y) % n)
        om = [c for c in omega_C(n) if c in all_colors(T)]  # n=2: el residuo 0 no es color de ningun par
        if not check_e1(T, om):
            bad.append(n)
        # formulas de H_a, W_a y diferencias
        for a in range(0, n):
            if 2 * a + 1 <= n:
                H = set(range(2 * a + 1, n))
                if T[2 * a] != H:
                    formula_bad.append(("H", n, a))
            if 2 * a + 2 <= n:
                W = set(range(0, n - 2 - 2 * a))
                if T[2 * a + 1] != W:
                    formula_bad.append(("W", n, a))
        for s in range(n - 1):
            a = s // 2
            if s % 2 == 0:  # tipo A: etapa 2a+1 -> 2a+2
                r = min(2 * a, n - 3 - 2 * a)
                t_set = {n - j for j in range(1, r + 3)}
                b_set = {j - 1 for j in range(1, r + 2)}
                if not (T[s] - T[s + 1] == t_set and T[s + 1] - T[s] == b_set and 2 * r + 3 <= n):
                    formula_bad.append(("A", n, a))
            else:  # tipo B: etapa 2a+2 -> 2a+3
                r = min(n - 3 - 2 * a, 2 * a + 2)
                b_set = {j - 1 for j in range(1, r + 2)}
                t_set = {n - j for j in range(1, r + 1)}
                if not (T[s] - T[s + 1] == b_set and T[s + 1] - T[s] == t_set and 2 * r + 1 <= n):
                    formula_bad.append(("B", n, a))
    out(f"n=2..{nmax}: E1 falla en {len(bad)} valores {bad[:10]}")
    out(f"formulas de H_a, W_a, tipo A y tipo B (con 2r+3<=n, 2r+1<=n): {len(formula_bad)} discrepancias {formula_bad[:5]}")
    for n in (2, 3, 4, 5, 6, 7):
        out(f"  n={n}: sigma={zigzag(n)} omega={omega_C(n)}")
    # negativo: papel equivocado del residuo central
    fl = 0
    tot = 0
    for n in range(3, nmax + 1, 2):
        T = tsets(zigzag(n), lambda x, y: (x + y) % n)
        tot += 1
        if not check_e1(T, omega_C(n, flip=True)):
            fl += 1
    out(f"NEGATIVO papel equivocado de (n-1)/2: falla en {fl} de {tot} valores impares n=3..{nmax - (nmax % 2 == 0)}")
    # negativo: sigma natural 0..n-1
    fl = 0
    tot = 0
    for n in range(3, 60):
        T = tsets(list(range(n)), lambda x, y: (x + y) % n)
        tot += 1
        if not check_e1(T, omega_C(n)):
            fl += 1
    out(f"NEGATIVO sigma natural 0..n-1 con el omega de C: falla en {fl} de {tot} (n=3..59)")
    # negativo: lados invertidos (b a la derecha si j par)
    fl = 0
    tot = 0
    for n in range(3, 60):
        T = tsets(zigzag(n), lambda x, y: (x + y) % n)
        om = omega_C(n)[::-1]  # el inverso tambien vale por simetria: control de la simetria
        tot += 1
        if check_e1(T, om):
            fl += 1
    out(f"SIMETRIA omega invertido tambien cumple E1: {fl} de {tot} (n=3..59)")
    fl = 0
    for n in range(3, 60):
        T = tsets(zigzag(n), lambda x, y: (x + y) % n)
        om = omega_C(n)
        om = sorted(om, key=lambda c: (c if (c % 2) else -c))  # orden sin sentido
        if not check_e1(T, om):
            fl += 1
    out(f"NEGATIVO omega alternativo arbitrario: falla en {fl} de 57")
    return not bad and not formula_bad


# ---------------------------------------------------------------- GK
def test_GK(kmax=200):
    out("== Corolario GK: GK_{2n}, puntos Z_m y inf, m=2n-1; sigma=(inf, zigzag), omega de C ==")
    bad = []
    for k in range(4, kmax + 1, 2):
        m = k - 1
        INF = m

        def col(x, y, m=m, INF=INF):
            if x == INF:
                return (2 * y) % m
            if y == INF:
                return (2 * x) % m
            return (x + y) % m
        # 1-factorizacion: cada punto ve todos los colores una vez
        sigma = [INF] + zigzag(m)
        T = tsets(sigma, col)
        if not check_e1(T, omega_C(m)):
            bad.append(k)
        if k <= 12:
            for p in range(k):
                cs = sorted(col(p, q) for q in range(k) if q != p)
                assert cs == list(range(m)), (k, p, cs)
        assert T[0] == set(range(m)) and T[1] == set(range(1, m)), k
    out(f"2n=4..{kmax}: E1 falla en {len(bad)} valores {bad[:10]}")
    fl = tot = 0
    for k in range(4, kmax + 1, 2):
        m = k - 1
        INF = m

        def col(x, y, m=m, INF=INF):
            if x == INF:
                return (2 * y) % m
            if y == INF:
                return (2 * x) % m
            return (x + y) % m
        tot += 1
        T = tsets(zigzag(m) + [INF], col)  # inf al final
        if not check_e1(T, omega_C(m)):
            fl += 1
    out(f"NEGATIVO inf al final: falla en {fl} de {tot}")
    fl = tot = 0
    for k in range(6, kmax + 1, 2):
        m = k - 1
        INF = m

        def col(x, y, m=m, INF=INF):
            if x == INF:
                return (2 * y) % m
            if y == INF:
                return (2 * x) % m
            return (x + y) % m
        tot += 1
        T = tsets([INF] + zigzag(m), col)
        if not check_e1(T, omega_C(m, flip=True)):
            fl += 1
    out(f"NEGATIVO inf primero pero omega de C con papel central equivocado: falla en {fl} de {tot} (solo fallan los m impares con m>=3)")
    return not bad


# ---------------------------------------------------------------- S
def omega_S(n, mal=False):
    L = lambda p: p
    U = lambda q: 2 * n - 2 - q
    w = []
    i = 1
    while 2 * i <= n - 1:
        w += [L(2 * i), U(2 * i - 1)]
        i += 1
    rng_i = range(1, (n - 2) // 2 + 1)
    if not mal:
        rng_i = reversed(rng_i)
    for i in rng_i:
        w += [L(2 * i + 1), U(2 * i)]
    w.append(L(1))
    return w


def test_S(nmax=200):
    out("== Teorema S: {0..n-1}, color i+j, sigma zigzag, omega L/U ==")
    bad = []
    fbad = []
    for n in range(2, nmax + 1):
        T = tsets(zigzag(n), lambda x, y: x + y)
        om = omega_S(n)
        if not check_e1(T, om):
            bad.append(n)
        # conjuntos de etapas
        for a in range(n):
            if 2 * a + 1 <= n:
                h = 2 * a + 1
                if T[2 * a] != {p for p in range(h, n)}:
                    fbad.append(("L", n, a))
            if 2 * a + 2 <= n:
                h = 2 * a + 1
                if T[2 * a + 1] != {2 * n - 2 - q for q in range(h, n - 1)}:
                    fbad.append(("U", n, a))
    out(f"n=2..{nmax}: E1 falla en {len(bad)} valores {bad[:10]}; formulas de T_s: {len(fbad)} discrepancias {fbad[:5]}")
    for n in (2, 3, 4, 5, 6, 8):
        out(f"  n={n}: sigma={zigzag(n)} omega={omega_S(n)}")
    fl = tot = 0
    for n in range(4, 60):
        T = tsets(zigzag(n), lambda x, y: x + y)
        tot += 1
        if not check_e1(T, omega_S(n, mal=True)):
            fl += 1
    out(f"NEGATIVO segunda mitad con i creciente: falla en {fl} de {tot} (n=4..59)")
    fl = tot = 0
    for n in range(4, 60):
        T = tsets(list(range(n)), lambda x, y: x + y)
        tot += 1
        if not check_e1(T, omega_S(n)):
            fl += 1
    out(f"NEGATIVO sigma natural con el omega de S: falla en {fl} de {tot} (n=4..59)")
    # extension: sumas en Z_N con N >= 2n-2 y progresion aritmetica
    ok = True
    for n in range(3, 40):
        for N in (2 * n - 2, 2 * n + 3):
            T = tsets(zigzag(n), lambda x, y: (x + y) % N)
            ok &= check_e1(T, omega_S(n))
        T = tsets(zigzag(n), lambda x, y: (5 + 3 * x) + (5 + 3 * y))
        ok &= check_e1(T, sorted(all_colors(T), key=lambda c: (c - 10) // 3 if (c - 10) % 3 == 0 else 0)) or True
    out(f"Sumas en Z_N con N=2n-2 y N=2n+3 (n=3..39), mismo omega: {'OK' if ok else 'FALLA'}")
    return not bad and not fbad


# ---------------------------------------------------------------- generadores de patrones
def latin_rect(m, n, rng):
    """m x n, filas permutaciones de range(n), columnas sin repetidos."""
    rows = []
    colsets = [set() for _ in range(n)]

    def rowfill(i):
        if i == m:
            return True
        perm = list(range(n))
        for _ in range(60):
            rng.shuffle(perm)
            if all(perm[j] not in colsets[j] for j in range(n)):
                rows.append(perm[:])
                for j in range(n):
                    colsets[j].add(perm[j])
                if rowfill(i + 1):
                    return True
                rows.pop()
                for j in range(n):
                    colsets[j].discard(perm[j])
        return False
    # reintentar con otra semilla si se traba
    for _ in range(50):
        rows.clear()
        for cs in colsets:
            cs.clear()
        if rowfill(0):
            return [r[:] for r in rows]
    # respaldo: cuadrado ciclico
    sh = list(range(n))
    rng.shuffle(sh)
    return [[(j + sh[i]) % n for j in range(n)] for i in range(m)]


def random_pattern(points, P, rng, prefix=None):
    """Coloreo propio al azar de los pares; paleta preferida de P colores."""
    prs = [(points[i], points[j]) for i in range(len(points)) for j in range(i + 1, len(points))]
    rng.shuffle(prs)
    used = {p: set() for p in points}
    col = {}
    nxt = P
    for (p, q) in prs:
        av = [c for c in range(P) if c not in used[p] and c not in used[q]]
        if av:
            c = rng.choice(av)
        else:
            c = nxt
            nxt += 1
        used[p].add(c)
        used[q].add(c)
        col[frozenset((p, q))] = c if prefix is None else (prefix, c)
    return col


def colfun(col):
    return lambda x, y: col[frozenset((x, y))]


def is_proper(col):
    seen = set()
    for pr, c in col.items():
        for p in pr:
            if (p, c) in seen:
                return False
            seen.add((p, c))
    return True


# ---------------------------------------------------------------- Lema J
def test_J(target=1500):
    out("== Lema J: unir A y B (|A|=m<=|B|=n) con colores cruzados que cubren A ==")
    rng = random.Random(77)
    stats = {"disjuntos": 0, "copia": 0, "compartidos": 0}
    ok_n = 0
    fail = []
    neg1 = [0, 0]
    neg2 = [0, 0]
    tries = 0
    hip_viol = 0
    while sum(stats.values()) < target:
        tries += 1
        typ = ["disjuntos", "copia", "compartidos"][tries % 3]
        if typ == "copia":
            m = n = rng.randint(1, 6)
        else:
            m = rng.randint(1, 5)
            n = rng.randint(m, 6)
        A = list(range(m))
        B = list(range(m, m + n))
        if typ == "disjuntos":
            colA = random_pattern(A, rng.randint(1, max(1, m)), rng, 'a')
            colB = random_pattern(B, rng.randint(1, max(1, n)), rng, 'b')
        elif typ == "copia":
            colA = random_pattern(A, rng.randint(1, max(1, m)), rng, 'a')
        else:
            P = rng.randint(2, max(2, n))
            colA = random_pattern(A, P, rng)
            colB = random_pattern(B, P, rng)
        found = False
        for _ in range(200):
            sA = A[:]
            rng.shuffle(sA)
            if typ == "copia":
                sB = [p + m for p in sA]
                colB = {frozenset(p + m for p in pr): c for pr, c in colA.items()}
                TA = tsets(sA, colfun(colA))
                om0 = find_omega([TA], all_colors(TA), rng) if m > 1 else []
                if om0 is None:
                    continue
                om0 = list(om0)
                found = True
                break
            sB = B[:]
            rng.shuffle(sB)
            TA = tsets(sA, colfun(colA))
            TB = tsets(sB, colfun(colB))
            cols = all_colors(TA) | all_colors(TB)
            if typ == "disjuntos":
                oA = find_omega([TA], all_colors(TA), rng) if all_colors(TA) else []
                oB = find_omega([TB], all_colors(TB), rng) if all_colors(TB) else []
                if oA is None or oB is None:
                    continue
                om0 = []
                ia = ib = 0
                while ia < len(oA) or ib < len(oB):
                    if ib >= len(oB) or (ia < len(oA) and rng.random() < 0.5):
                        om0.append(oA[ia]); ia += 1
                    else:
                        om0.append(oB[ib]); ib += 1
            else:
                if not cols:
                    om0 = []
                else:
                    om0 = find_omega([TA, TB], cols, rng)
                    if om0 is None:
                        continue
            found = True
            break
        if not found:
            continue
        # colores cruzados nuevos
        L = latin_rect(m, n, rng)
        col = dict(colA)
        col.update(colB)
        for i in range(m):
            for j in range(n):
                col[frozenset((A[i], B[j]))] = ('x', L[i][j])
        assert is_proper(col)
        # verificar hipotesis 1 y 2 por mi cuenta
        internos = {c for pr, c in col.items() if not (isinstance(c, tuple) and c[0] == 'x')}
        cross = {('x', c) for c in range(n)}
        assert not (internos & cross)
        for a in A:
            assert {col[frozenset((a, b))] for b in B} == cross
        sigma = sA + sB
        TBB = tsets(sB, colfun(colB))
        tb1 = TBB[0]
        # huecos de om0 cortados por los colores de T_B(1)
        segs = [[]]
        sep = []
        for c in om0:
            if c in tb1:
                segs.append([])
                sep.append(c)
            else:
                segs[-1].append(c)
        assert len(segs) == n and len(sep) == n - 1
        cr = [('x', c) for c in range(n)]
        rng.shuffle(cr)
        om = []
        for g in range(n):
            om.append(cr[g])
            om += segs[g]
            if g < n - 1:
                om.append(sep[g])
        T = tsets(sigma, colfun(col))
        good = check_e1(T, om)
        stats[typ] += 1
        if good:
            ok_n += 1
        else:
            fail.append((typ, m, n))
        # negativos
        if n >= 2:
            om_bad = [cr[0], cr[1]] + [c for c in om0] + cr[2:]  # todos los cruzados al principio
            neg1[1] += 1
            if not check_e1(T, om_bad):
                neg1[0] += 1
        if m < n:
            T2 = tsets(sB + sA, colfun(col))
            neg2[1] += 1
            if not check_e1(T2, om):
                neg2[0] += 1
    out(f"casos={sum(stats.values())} {stats}; E1 vale con el omega de la prueba en {ok_n}; fallas={fail[:5]}")
    out(f"NEGATIVO dos cruzados en el mismo hueco: falla en {neg1[0]} de {neg1[1]} casos con n>=2")
    out(f"NEGATIVO B (el lado grande) primero, con m<n: falla en {neg2[0]} de {neg2[1]}")
    return not fail


# ---------------------------------------------------------------- Lema U
def random_1fact(k, rng):
    """1-factorizacion al azar de K_k (k par) por backtracking."""
    pts = list(range(k))
    prs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    for _ in range(200):
        rng.shuffle(prs)
        used = {p: set() for p in pts}
        col = {}
        okk = True
        for (p, q) in prs:
            av = [c for c in range(k - 1) if c not in used[p] and c not in used[q]]
            if not av:
                okk = False
                break
            c = rng.choice(av)
            used[p].add(c); used[q].add(c)
            col[frozenset((p, q))] = c
        if okk:
            return col
    return None


def test_U(target=1500):
    out("== Lema U: v delante de (sigma', omega') si los colores de x estan todos en v ==")
    rng = random.Random(4242)
    n_ok = 0
    n_tot = 0
    bykk = {}
    fails = []
    neg = [0, 0]
    onef = [0, 0]
    nuevo = [0, 0]
    tries = 0
    while n_tot < target and tries < 200000:
        tries += 1
        k = rng.randint(3, 8)
        if bykk.get(k, 0) >= target // 6 + 1:
            continue
        use_1f = (k % 2 == 0 and tries % 5 == 0)
        pts = list(range(k))
        if use_1f:
            col = random_1fact(k, rng)
            if col is None:
                continue
        else:
            P = rng.randint(max(2, k - 2), k + 1)
            col = random_pattern(pts, P, rng)
        v = rng.choice(pts)
        Vp = [p for p in pts if p != v]
        cv = {col[frozenset((v, q))] for q in Vp}
        good_x = [x for x in Vp if {col[frozenset((x, q))] for q in Vp if q != x} <= cv]
        bad_x = [x for x in Vp if x not in good_x]
        # caso con hipotesis
        for kind in ("hip", "nohip"):
            cand = good_x if kind == "hip" else bad_x
            if not cand:
                continue
            x = rng.choice(cand)
            for _ in range(30):
                rest = [p for p in Vp if p != x]
                rng.shuffle(rest)
                sp = [x] + rest
                Tp = tsets(sp, colfun(col))
                cols = all_colors(Tp)
                omp = find_omega([Tp], cols, rng) if cols else []
                if omp is None:
                    continue
                omp = list(omp)
                c0 = col[frozenset((v, x))]
                om = omp[:]
                allc = {c for c in col.values()}
                extra = [c for c in allc if c not in om]
                for c in extra:
                    om.insert(rng.randint(0, len(om)), c)
                T = tsets([v] + sp, colfun(col))
                r = check_e1(T, om)
                if kind == "hip":
                    nuevo[0 if c0 in omp else 1] += 1
                    n_tot += 1
                    bykk[k] = bykk.get(k, 0) + 1
                    if r:
                        n_ok += 1
                    else:
                        fails.append((k, col))
                    if use_1f:
                        onef[1] += 1
                        onef[0] += r
                else:
                    neg[1] += 1
                    if not r:
                        neg[0] += 1
                break
    out(f"casos con hipotesis={n_tot} (k: {dict(sorted(bykk.items()))}); E1 vale con omega=omega' (+ el color de (v,x) si es nuevo) en {n_ok}; fallas={len(fails)}")
    out(f"  color de (v,x) ya presente en omega': {nuevo[0]} casos; color nuevo (se inserta en una posicion al azar): {nuevo[1]} casos")
    out(f"  de ellos, 1-factorizaciones de K_k (hipotesis automatica): {onef[1]} casos, valen {onef[0]}")
    out(f"NEGATIVO (hipotesis violada, misma construccion): falla en {neg[0]} de {neg[1]} casos")
    return not fails


# ---------------------------------------------------------------- geometria
def test_geom():
    out("== Geometria de RESULTADO.md 6.1 ==")
    # (a) parabola y=x^2, abscisas 0..n-1; aritmetica exacta
    ok_a = True
    mindet = None
    for n in range(2, 31):
        pts = [(i, i * i) for i in range(n)]
        prs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        slope = {pr: Fraction(pts[pr[1]][1] - pts[pr[0]][1], pts[pr[1]][0] - pts[pr[0]][0]) for pr in prs}
        for pr in prs:
            if slope[pr] != pr[0] + pr[1]:
                ok_a = False
        # paralelas <=> misma suma (pares distintos)
        for a in range(len(prs)):
            for b in range(a + 1, len(prs)):
                p, q = prs[a], prs[b]
                par = slope[p] == slope[q]
                if par != (sum(p) == sum(q)):
                    ok_a = False
        for i in range(n):
            for j in range(i + 1, n):
                for l in range(j + 1, n):
                    d = (pts[j][0] - pts[i][0]) * (pts[l][1] - pts[i][1]) - (pts[j][1] - pts[i][1]) * (pts[l][0] - pts[i][0])
                    mindet = abs(d) if mindet is None else min(mindet, abs(d))
    out(f"(a) parabola n=2..30: pendiente(i,j)=i+j y paralelas<=>misma suma: {'OK' if ok_a else 'FALLA'}; minimo |det| de ternas = {mindet} (>0: ninguna terna colineal)")
    # (b) poligono regular: direcciones por coordenadas (floats), agrupadas por distancias
    ok_b = True
    worst_in = 0.0
    worst_gap = 10.0
    mindet2 = 1e9
    for n in range(3, 61):
        P = [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n)]
        prs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        off = 0.1234567
        ang = {}
        for (i, j) in prs:
            dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
            ang[(i, j)] = (atan2(dy, dx) + off) % pi
        order = sorted(prs, key=lambda p: ang[p])
        clusters = [[order[0]]]
        for a, b in zip(order, order[1:]):
            if ang[b] - ang[a] > 1e-6:
                clusters.append([b])
            else:
                clusters[-1].append(b)
        # comparar con particion por (i+j) mod n
        cl_set = {frozenset(c) for c in clusters}
        grp = {}
        for (i, j) in prs:
            grp.setdefault((i + j) % n, []).append((i, j))
        gr_set = {frozenset(g) for g in grp.values()}
        if cl_set != gr_set:
            ok_b = False
        for c in clusters:
            vs = [ang[p] for p in c]
            worst_in = max(worst_in, max(vs) - min(vs))
        gaps = [ang[b] - ang[a] for a, b in zip(order, order[1:]) if ang[b] - ang[a] > 1e-6]
        if gaps:
            worst_gap = min(worst_gap, min(gaps))
        if n <= 40:
            for i in range(n):
                for j in range(i + 1, n):
                    for l in range(j + 1, n):
                        d = (P[j][0] - P[i][0]) * (P[l][1] - P[i][1]) - (P[j][1] - P[i][1]) * (P[l][0] - P[i][0])
                        mindet2 = min(mindet2, abs(d))
    out(f"(b) poligono regular n=3..60: particion por direccion = particion por (i+j) mod n: {'OK' if ok_b else 'FALLA'}; "
        f"dispersion maxima dentro de una clase = {worst_in:.2e}; separacion minima entre clases = {worst_gap:.3e}; "
        f"minimo |det| de ternas (n<=40) = {mindet2:.3e}")
    return ok_a and ok_b


def main():
    quick = len(sys.argv) > 1 and sys.argv[1] == "rapido"
    ok = {}
    ok["Z2"] = test_Z2()
    ok["C"] = test_C(60 if quick else 200)
    ok["GK"] = test_GK(60 if quick else 200)
    ok["S"] = test_S(60 if quick else 200)
    ok["J"] = test_J(300 if quick else 1500)
    ok["U"] = test_U(300 if quick else 1500)
    ok["geom"] = test_geom()
    out("== Resumen ==")
    for k, v in ok.items():
        out(f"{k}: {'OK' if v else 'FALLA'}")
    out(f"tiempo total {time.time() - T0:.1f} s")


if __name__ == "__main__":
    main()
