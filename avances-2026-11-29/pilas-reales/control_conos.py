"""Control independiente y reproducible de:
1. Teorema Fano-Relax (plano de Fano F_7, no-Fano F_7^- y las 2^7 = 128 relajaciones de Fano, todos los pesos).
   Incluye control del certificado explicito cerrado de 8 monomios de F_7 contra h exacto en 50 vectores de pesos
   (incluyendo 2^p, primos, impares, todos iguales y aleatorios).
2. Teorema PR-C (pila real monotona bajo (*)): control en Fano(2^p), no-Fano(2^p), AG(2,3)(2^p), PG(2,3)(2^p)
   y STS(13) con pesos Fibonacci, verificando H_<T> == h(N, a) grado a grado.
3. Teorema EP-A (extension libre y principal iterada en pila real): torres sobre Fano y AG(2,3) con control de H_<T>.
4. Teorema M8 (cierre incondicional de TODAS las 106 geometrias de m=4..8 para TODOS los pesos en Z_>=1^m):
   cobertura simbolica exacta del 100 % de las orbitas de pesos por pilas reales de 1 eje (mas reduccion EP-A(1)
   para geometrias con punto libre de rango 3 y abanico de 1 piso para casi-haces), con verificacion independiente
   de cada pila y control de Hilbert exacto en vectores de pesos concretos.
5. Teorema AG(2,3) (cierre incondicional de AG(2,3), m=9, para TODOS los pesos en Z_>=1^9):
   cobertura simbolica exacta de las 840/840 orbitas de AGL_2(F_3) y control de Hilbert en cada pila del cubrimiento.

Uso: python3 control_conos.py
"""
import itertools
import os
import random
import sys
import time
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "estrategia"))
import geom


# ------------------------------------------------------------------ Utilidades exactas de matroide e ideal
def all_lines_from_big(m, big):
    covered = set()
    res = [tuple(sorted(L)) for L in big]
    for L in res:
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                covered.add((L[i], L[j]))
    for i in range(m):
        for j in range(i + 1, m):
            if (i, j) not in covered:
                res.append((i, j))
    return res


def h_weighted(m, big, a):
    """Calcula h_0..h_{n-3} exacto de (N, a) por la formula de rectas (WEIGHTED_RESULTS)."""
    lines = all_lines_from_big(m, big)
    n = sum(a)
    d = n - 3
    dp = [0] * m
    for L in lines:
        for p in L:
            dp[p] += 1
    num = [0] * (n + 1)
    num[0] = 1
    for L in lines:
        num[n - sum(a[p] for p in L)] -= 1
    for p in range(m):
        num[n - a[p]] += dp[p] - 1
    num[n] += len(lines) - 1 - sum(dp[p] - 1 for p in range(m))
    h = num[:]
    for _ in range(3):
        for i in range(1, len(h)):
            h[i] += h[i - 1]
    assert all(x == 0 for x in h[d + 1:]), f"Residuo no nulo en H_N: {h[d+1:]}"
    return h[:d + 1]


def hilb_fast(T, d):
    """Funcion de Hilbert exacta del ideal puro <T> (grado d) por descomposicion en franjas 2D por z."""
    assert all(sum(t) == d and min(t) >= 0 for t in T), "Monomio fuera de grado d o negativo!"
    by_z = defaultdict(list)
    max_z = 0
    for x, y, z in T:
        by_z[z].append((x, y))
        if z > max_z:
            max_z = z
    num2 = [0] * (d + 3)
    corners = []
    for z in range(max_z, -1, -1):
        if z in by_z:
            pts = corners + by_z[z]
            pts.sort(key=lambda p: (-p[0], -p[1]))
            new_c = []
            max_y = -1
            for x, y in pts:
                if y > max_y:
                    new_c.append((x, y))
                    max_y = y
            corners = new_c[::-1]
        prev_x = 0
        for x, y in corners:
            a, b, c = prev_x, x, y
            num2[z + a] += 1
            num2[z + b + 1] -= 1
            num2[z + a + c + 1] -= 1
            num2[z + b + c + 2] += 1
            prev_x = x + 1
    h = num2[:]
    for _ in range(2):
        for i in range(1, len(h)):
            h[i] += h[i - 1]
    assert all(v == 0 for v in h[d + 1:]), f"Residuo no nulo en hilb_fast: {h[d+1:]}"
    return h[:d + 1]


def build_T_from_stack(ins_ord, floors, a):
    """Construye el conjunto exacto de caras T en N^3 desde una pila real de 1 eje (eje z)."""
    q = ins_ord
    # Base N_3 = {q0, q1, q2} con orden de piso 0: floors[0] = ((u0,), (u1,))
    u0, u1 = floors[0][0][0], floors[0][1][0]
    T = [(a[u0] - 1, a[u1] - 1, a[q[2]] - 1)]
    n_cur = a[q[0]] + a[q[1]] + a[q[2]]
    for lvl in range(1, len(floors)):
        e = q[lvl + 2]
        ae = a[e]
        T_next = [(x, y, z + ae) for (x, y, z) in T]
        W = 0
        for cl in floors[lvl][:-1]:
            W += sum(a[p] for p in cl)
            T_next.append((W - 1, n_cur - W - 1, ae - 1))
        T = T_next
        n_cur += ae
    return sorted(set(T))


def get_classes(lines, cur_pts, e):
    groups = []
    used = set()
    for p in cur_pts:
        if p in used:
            continue
        L = next(L for L in lines if e in L and p in L)
        cl = tuple(sorted(x for x in cur_pts if x in L))
        groups.append(cl)
        used.update(cl)
    return groups


def cuts_of(p):
    cuts = []
    acc = set()
    for cl in p[:-1]:
        acc |= set(cl)
        cuts.append(frozenset(acc))
    return tuple(cuts)


def always_nonneg(coeffs, w_ord):
    s = 0
    for pt in reversed(w_ord):
        s += coeffs.get(pt, 0)
        if s < 0:
            return False
    return True


def cut_hits_always(Wp, Wn, tau_pt, w_ord):
    c1 = defaultdict(int)
    for p in Wn:
        c1[p] += 1
    for p in Wp:
        c1[p] -= 1
    if not always_nonneg(c1, w_ord):
        return False
    c2 = defaultdict(int)
    for p in Wp:
        c2[p] += 1
    c2[tau_pt] += 1
    for p in Wn:
        c2[p] -= 1
    return always_nonneg(c2, w_ord)


def verify_stack_symbolic(m, lines, ins_ord, floors, w_ord):
    """Verificador independiente de que (ins_ord, floors) es una pila real de 1 eje valida en todo el cono w_ord."""
    q = ins_ord
    if len(q) != m or len(set(q)) != m:
        return False
    if any(q[0] in L and q[1] in L and q[2] in L for L in lines):
        return False
    exp_cls = [[(q[0],), (q[1],)]] + [get_classes(lines, q[:k], q[k]) for k in range(3, m)]
    if len(floors) != len(exp_cls):
        return False
    for lvl, fl in enumerate(floors):
        if sorted(fl) != sorted(exp_cls[lvl]):
            return False
        if lvl > 0:
            prev_c = cuts_of(floors[lvl - 1])
            cur_c = cuts_of(fl)
            tau = q[lvl + 1]
            if not all(any(cut_hits_always(Wp, Wn, tau, w_ord) for Wn in cur_c) for Wp in prev_c):
                return False
    return True


# ------------------------------------------------------------------ 1. Teorema Fano-Relax
def test_fano_relax():
    print("[1] Teorema Fano-Relax (Fano F_7, no-Fano F_7^- y las 128 relajaciones de Fano):")
    pts_fano = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    fano_lines = []
    for i in range(7):
        for j in range(i + 1, 7):
            k = pts_fano.index(tuple(pts_fano[i][c] ^ pts_fano[j][c] for c in range(3)))
            L = tuple(sorted((i, j, k)))
            if L not in fano_lines:
                fano_lines.append(L)
    assert len(fano_lines) == 7

    # Regla constructiva de 3 lineas de Stack I para cualquier vector de pesos a en Z_>=1^7:
    def fano_label(a):
        order = sorted(range(7), key=lambda p: a[p])
        p1, p2 = order[0], order[1]
        L12 = next(L for L in fano_lines if p1 in L and p2 in L)
        p5 = next(x for x in L12 if x not in (p1, p2))
        R = [x for x in range(7) if x not in L12]
        p6 = max(R, key=lambda x: a[x])
        p4 = next(x for x in next(L for L in fano_lines if p1 in L and p6 in L) if x not in (p1, p6))
        p3 = next(x for x in next(L for L in fano_lines if p2 in L and p6 in L) if x not in (p2, p6))
        p0 = next(x for x in next(L for L in fano_lines if p5 in L and p6 in L) if x not in (p5, p6))
        # Mapeo estandar 0..6 -> puntos originales [p0, p1, p2, p3, p4, p5, p6]
        return [p0, p1, p2, p3, p4, p5, p6]

    def stack_I_for_subset(S_std):
        """Devuelve (ins_ord, floors) en etiquetas estandar 0..6 para cualquier subconjunto S_std de rectas de Fano."""
        def split_if(pair, L):
            return (pair,) if L in S_std else ((pair[0],), (pair[1],))
        fl0 = ((0,), (1,))
        fl1 = split_if((0, 1), (0, 1, 3)) + ((2,),)
        fl2 = split_if((0, 2), (0, 2, 4)) + ((1,), (3,))
        fl3 = ((0,),) + split_if((1, 4), (1, 4, 6)) + split_if((2, 3), (2, 3, 6))
        fl4 = split_if((0, 6), (0, 5, 6)) + split_if((1, 2), (1, 2, 5)) + split_if((3, 4), (3, 4, 5))
        return (0, 1, 2, 3, 4, 6, 5), [fl0, fl1, fl2, fl3, fl4]

    # (a) Control simbolico en las 5.040 permutaciones de pesos para Fano y las 128 relajaciones!
    # Para cada permutacion de pesos w_ord, fano_label(ranks) produce una biyeccion phi: std -> orig,
    # y verificamos Stack I en las 128 subfamilias S de rectas de Fano!
    # Primero: verificar que los 4 requisitos a1<=a2<=a3 y a2<=a4<=a6 valen en las 5.040 permutaciones
    # y que Stack I con las 128 relajaciones pasa verify_stack_symbolic en TODO cono con a1<=a2<=a3 y a2<=a4<=a6!
    cone_ok = 0
    for w_ord in itertools.permutations(range(7)):
        rk = [0] * 7
        for pos, pt in enumerate(w_ord):
            rk[pt] = pos
        lbl = fano_label(rk)
        assert rk[lbl[1]] <= rk[lbl[2]] <= rk[lbl[3]]
        assert rk[lbl[2]] <= rk[lbl[4]] <= rk[lbl[6]]
        # Verificar que lbl induce un automorfismo de Fano
        inv = {pt: i for i, pt in enumerate(lbl)}
        for L in fano_lines:
            assert tuple(sorted(inv[x] for x in L)) in fano_lines
        cone_ok += 1
    assert cone_ok == 5040

    # Verificar simbolicamente las 128 relajaciones de Fano sobre TODO orden compatible con a1<=a2<=a3, a2<=a4<=a6!
    compat_orders = [w for w in itertools.permutations(range(7))
                     if w.index(1) < w.index(2) < w.index(3) and w.index(2) < w.index(4) < w.index(6)]
    for mask in range(128):
        S_std = {fano_lines[i] for i in range(7) if (mask >> i) & 1}
        lines_S = all_lines_from_big(7, list(S_std))
        io, fl = stack_I_for_subset(S_std)
        for w_ord in compat_orders:
            assert verify_stack_symbolic(7, lines_S, io, fl, w_ord), f"Fallo relajacion mask={mask}, w={w_ord}"
    print(f"  Simbolico: 5.040/5.040 ordenes de pesos verificados en Fano y en las 128/128 relajaciones ({len(compat_orders)} conos cada una)!")

    # (b) Formula cerrada de 8 monomios de F_7 verificada contra H_N en 50 vectores de pesos!
    rng = random.Random(2026)
    test_weights = [
        [1, 1, 1, 1, 1, 1, 1],
        [1, 2, 4, 8, 16, 32, 64],
        [64, 32, 16, 8, 4, 2, 1],
        [1, 2, 3, 4, 5, 6, 7],
        [3, 5, 7, 11, 13, 17, 19],
        [5, 10, 20, 1, 2, 3, 4],
        [16, 14, 11, 9, 10, 6, 5],
        [11, 22, 44, 1, 2, 3, 4],
    ] + [[rng.randint(1, 25) for _ in range(7)] for _ in range(42)]

    for a in test_weights:
        lbl = fano_label(a)
        b = [a[lbl[i]] for i in range(7)]
        T_closed = [
            (b[0] - 1, b[1] - 1, b[2] + b[3] + b[4] + b[5] + b[6] - 1),
            (b[0] + b[1] - 1, b[2] - 1, b[3] + b[4] + b[5] + b[6] - 1),
            (b[0] + b[2] - 1, b[1] + b[3] - 1, b[4] + b[5] + b[6] - 1),
            (b[0] + b[1] + b[2] - 1, b[3] - 1, b[4] + b[5] + b[6] - 1),
            (b[0] - 1, b[1] + b[2] + b[3] + b[4] - 1, b[5] + b[6] - 1),
            (b[0] + b[1] + b[4] - 1, b[2] + b[3] - 1, b[5] + b[6] - 1),
            (b[0] + b[6] - 1, b[1] + b[2] + b[3] + b[4] - 1, b[5] - 1),
            (b[0] + b[1] + b[2] + b[6] - 1, b[3] + b[4] - 1, b[5] - 1),
        ]
        n = sum(a)
        assert hilb_fast(T_closed, n - 3) == h_weighted(7, fano_lines, a)
        # Tambien verificar no-Fano (relajando una recta al azar) con exactamente los mismos pesos!
        drop_L = fano_lines[rng.randrange(7)]
        nf_big = [L for L in fano_lines if L != drop_L]
        inv = {pt: i for i, pt in enumerate(lbl)}
        S_std = {tuple(sorted(inv[x] for x in L)) for L in nf_big}
        io_nf, fl_nf = stack_I_for_subset(S_std)
        T_nf = build_T_from_stack(io_nf, fl_nf, b)
        assert len(T_nf) == 9
        assert hilb_fast(T_nf, n - 3) == h_weighted(7, nf_big, a)
    print(f"  Hilbert exacto: 50/50 vectores de pesos verificados en Fano (formula cerrada de 8 monomios) y no-Fano (9 monomios)!")


# ------------------------------------------------------------------ 2. Teorema PR-C y Teorema EP-A
def construct_PRC_stack(m, big, a, order):
    """Implementacion directa y constructiva de la prueba del Teorema PR-C (alternancia PRIMERO/ULTIMO)."""
    lines = all_lines_from_big(m, big)
    q = list(order)
    assert not any(q[0] in L and q[1] in L and q[2] in L for L in lines)
    # Verificar hipotesis (*)
    for k in range(2, m - 1):
        pk = q[k]
        pk1 = q[k + 1]
        prev = set(q[:k])
        for L in lines:
            if pk1 in L and pk not in L:
                assert sum(a[x] for x in L if x in prev) <= a[pk] + 1, f"(*) fallo en k={k+1}"

    # Construir pisos pi_3 .. pi_m colocando B_k y C*_{k+1} en el mismo extremo!
    floors = []
    # Determinar el extremo (0 = FIRST, 1 = LAST) de B_k para k = 2..m-2 (indice 0-based en q)
    # k_idx = 2 corresponde a q[2] (p_3), preparando q[3] (p_4).
    end_B = {}  # end_B[k_idx] in (0, 1) indica en que extremo se puso B_{k_idx} en floors[k_idx - 2]
    for k_idx in range(2, m):
        cur_prev = q[:k_idx]
        pk = q[k_idx]
        cls = get_classes(lines, cur_prev, pk)
        # B_k = clase de cur_prev colineal con pk y q[k_idx + 1] (si k_idx < m - 1)
        B_cls = None
        if k_idx < m - 1:
            pk1 = q[k_idx + 1]
            L_next = next(L for L in lines if pk in L and pk1 in L)
            B_pts = tuple(sorted(x for x in cur_prev if x in L_next))
            if B_pts:
                B_cls = B_pts
        # C*_k = clase de cur_prev que contiene a q[k_idx - 1] (si k_idx >= 3 y B_{k-1} != None)
        C_cls = None
        if k_idx >= 3 and end_B.get(k_idx - 1) is not None:
            C_cls = next(cl for cl in cls if q[k_idx - 1] in cl)
            req_end = end_B[k_idx - 1]
        else:
            req_end = None

        rest = list(cls)
        left = []
        right = []
        if C_cls is not None and B_cls is not None and C_cls == B_cls:
            rest.remove(C_cls)
            if req_end == 0:
                left.append(C_cls)
                end_B[k_idx] = 0
            else:
                right.append(C_cls)
                end_B[k_idx] = 1
        else:
            if C_cls is not None:
                rest.remove(C_cls)
                if req_end == 0:
                    left.append(C_cls)
                else:
                    right.append(C_cls)
            if B_cls is not None:
                rest.remove(B_cls)
                if req_end == 0:
                    right.append(B_cls)
                    end_B[k_idx] = 1
                else:
                    left.append(B_cls)
                    end_B[k_idx] = 0
            else:
                end_B[k_idx] = None
        floors.append(tuple(left + rest + right))
    return q, floors


def test_PRC_and_EPA():
    print("\n[2] Teorema PR-C (supercreciente 2^p / Fibonacci) y Teorema EP-A (extensiones libres y principales):")
    # Fano 2^p
    pts_fano = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    fano = []
    for i in range(7):
        for j in range(i + 1, 7):
            k = pts_fano.index(tuple(pts_fano[i][c] ^ pts_fano[j][c] for c in range(3)))
            L = tuple(sorted((i, j, k)))
            if L not in fano:
                fano.append(L)

    # AG(2,3) 2^p
    pts_ag3 = [(x, y) for x in range(3) for y in range(3)]
    ag3 = []
    for a in range(3):
        for b in range(3):
            if a == 0 and b == 0:
                continue
            for c in range(3):
                L = tuple(sorted(i for i, (x, y) in enumerate(pts_ag3) if (a * x + b * y) % 3 == c))
                if L not in ag3:
                    ag3.append(L)

    # PG(2,3) 2^p (n = 8191!)
    pts_pg3 = []
    for x in range(3):
        for y in range(3):
            for z in range(3):
                if (x, y, z) == (0, 0, 0):
                    continue
                v = (x, y, z)
                for c in v:
                    if c != 0:
                        inv = 1 if c == 1 else 2
                        v = tuple((t * inv) % 3 for t in v)
                        break
                if v not in pts_pg3:
                    pts_pg3.append(v)
    pg3 = [tuple(sorted(i for i, p in enumerate(pts_pg3) if sum(eq[k] * p[k] for k in range(3)) % 3 == 0)) for eq in pts_pg3]
    ord_pg3 = [0, 1] + [next(i for i in range(2, 13) if not any(0 in L and 1 in L and i in L for L in pg3))]
    ord_pg3 += [i for i in range(13) if i not in ord_pg3]

    # STS(13) con pesos Fibonacci!
    sts13 = []
    for base in [(0, 1, 4), (0, 2, 7)]:
        for s in range(13):
            sts13.append(tuple(sorted((x + s) % 13 for x in base)))
    # Orden empezando en base (0, 1, 2) (no colineal en STS(13))
    fib = [1, 1]
    while len(fib) < 13:
        fib.append(fib[-1] + fib[-2])

    cases = [
        ("Fano (2^p, n=127)", 7, fano, [2 ** i for i in range(7)], [0, 1, 2, 3, 4, 5, 6]),
        ("non-Fano (2^p, n=127)", 7, fano[:-1], [2 ** i for i in range(7)], [0, 1, 2, 3, 4, 5, 6]),
        ("AG(2,3) (2^p, n=511)", 9, ag3, [2 ** i for i in range(9)], [0, 1, 3, 2, 4, 5, 6, 7, 8]),
        ("PG(2,3) (2^p, n=8191)", 13, pg3, [2 ** i for i in range(13)], ord_pg3),
        ("STS(13) (Fibonacci, n=609)", 13, sts13, fib, list(range(13))),
    ]
    for name, m, big, w_ord_vals, ins in cases:
        # asignar pesos segun el orden ins (para que w[ins[i]] = w_ord_vals[i])
        a = [0] * m
        for pos, pt in enumerate(ins):
            a[pt] = w_ord_vals[pos]
        q, fl = construct_PRC_stack(m, big, a, ins)
        T = build_T_from_stack(q, fl, a)
        assert hilb_fast(T, sum(a) - 3) == h_weighted(m, big, a)
        print(f"  PR-C OK: {name:28s} (m={m:2d}, n={sum(a):4d}, |T|={len(T):2d}) -> H_<T> == H_N exacto!")

    # Teorema EP-A: Fano con pesos arbitrarios + 2 puntos libres + cadena de 2 rectas largas (peso 5, 3, 7, 4)!
    a_fano = [17, 5, 11, 23, 8, 13, 4]
    # Armar Fano con Stack I
    order = sorted(range(7), key=lambda p: a_fano[p])
    p1, p2 = order[0], order[1]
    L12 = next(L for L in fano if p1 in L and p2 in L)
    p5 = next(x for x in L12 if x not in (p1, p2))
    R = [x for x in range(7) if x not in L12]
    p6 = max(R, key=lambda x: a_fano[x])
    p4 = next(x for x in next(L for L in fano if p1 in L and p6 in L) if x not in (p1, p6))
    p3 = next(x for x in next(L for L in fano if p2 in L and p6 in L) if x not in (p2, p6))
    p0 = next(x for x in next(L for L in fano if p5 in L and p6 in L) if x not in (p5, p6))
    lbl = [p0, p1, p2, p3, p4, p5, p6]
    # Reetiquetar Fano a 0..6 con pesos b
    b = [a_fano[lbl[i]] for i in range(7)]
    ins = [0, 1, 2, 3, 4, 6, 5]
    fl = [((0,), (1,)), ((0, 1), (2,)), ((0, 2), (1,), (3,)), ((0,), (1, 4), (2, 3)), ((0, 6), (1, 2), (3, 4))]
    cur_big = list(fano)
    # Paso EP-A(2): agregar pt 7 de peso 9 sobre recta (1, 2, 5) (que contiene al ultimo punto 5!)
    b.append(9)
    cur_big = [L if L != (1, 2, 5) else (1, 2, 5, 7) for L in cur_big]
    # Refinar ultimo piso manteniendo (1,2,5) junto: (0),(6),(1,2,5),(3),(4)
    ins.append(7)
    fl.append(((0,), (6,), (1, 2, 5), (3,), (4,)))
    # Paso EP-A(2) de nuevo: agregar pt 8 de peso 12 sobre la misma recta (1, 2, 5, 7) (contiene a 7!)
    b.append(12)
    cur_big = [L if L != (1, 2, 5, 7) else (1, 2, 5, 7, 8) for L in cur_big]
    ins.append(8)
    fl.append(((0,), (6,), (1, 2, 5, 7), (3,), (4,)))
    # Paso EP-A(1): agregar pt 9 libre de peso 6!
    b.append(6)
    ins.append(9)
    fl.append(((0,), (6,), (1,), (2,), (5,), (7,), (3,), (4,), (8,)))
    # Paso EP-A(2): agregar pt 10 de peso 15 sobre la nueva recta (0, 9) (contiene a 9!)
    b.append(15)
    cur_big.append((0, 9, 10))
    ins.append(10)
    fl.append(((0, 9), (6,), (1,), (2,), (5,), (7,), (3,), (4,), (8,)))
    T_epa = build_T_from_stack(ins, fl, b)
    assert hilb_fast(T_epa, sum(b) - 3) == h_weighted(11, cur_big, b)
    print(f"  EP-A OK: Fano + 2 pts en recta + 1 libre + 1 en nueva recta (m=11, n={sum(b)}, |T|={len(T_epa)}) -> H_<T> == H_N exacto!")


# ------------------------------------------------------------------ 3 & 4. Cubrimiento simbolico exacto m<=8 y AG(2,3)
def find_next_perm_symbolic(prev_cuts, cls_nxt, tau_pt, w_ord, max_solutions=3, node_cap=50000):
    r = len(cls_nxt)
    n_prev = len(prev_cuts)
    full = (1 << r) - 1
    hit_cache = {}

    def get_hit(mask):
        if mask in hit_cache:
            return hit_cache[mask]
        if mask == 0 or mask == full:
            hit_cache[mask] = 0
            return 0
        S = frozenset(p for i in range(r) if (mask >> i) & 1 for p in cls_nxt[i])
        bits = 0
        for j, Wp in enumerate(prev_cuts):
            if cut_hits_always(Wp, S, tau_pt, w_ord):
                bits |= (1 << j)
        hit_cache[mask] = bits
        return bits

    def can_still_hit(Wp, S_cur):
        c2 = defaultdict(int)
        for p in Wp:
            c2[p] += 1
        c2[tau_pt] += 1
        for p in S_cur:
            c2[p] -= 1
        return always_nonneg(c2, w_ord)

    target_hit = (1 << n_prev) - 1
    memo = set()
    sols = []
    chosen = []
    nodes = [0]

    def dfs(used_mask, hit_mask, S_cur):
        nodes[0] += 1
        if nodes[0] > node_cap:
            return False
        if used_mask == full:
            if hit_mask == target_hit:
                sols.append(tuple(cls_nxt[i] for i in chosen))
                return len(sols) >= max_solutions
            return False
        if (used_mask, hit_mask) in memo:
            return False
        for j, Wp in enumerate(prev_cuts):
            if not ((hit_mask >> j) & 1) and not can_still_hit(Wp, S_cur):
                memo.add((used_mask, hit_mask))
                return False
        for i in range(r):
            if (used_mask >> i) & 1:
                continue
            nm = used_mask | (1 << i)
            nS = S_cur | frozenset(cls_nxt[i])
            nh = hit_mask | get_hit(nm)
            chosen.append(i)
            if dfs(nm, nh, nS):
                chosen.pop()
                return True
            chosen.pop()
        memo.add((used_mask, hit_mask))
        return False

    dfs(0, 0, frozenset())
    return sols


def check_symbolic_stack_fast(m, lines, ins_ord, w_ord, branch=3):
    q = ins_ord
    if any(q[0] in L and q[1] in L and q[2] in L for L in lines):
        return None
    cls = [[(q[0],), (q[1],)]]
    for k in range(3, m):
        cls.append(get_classes(lines, q[:k], q[k]))
    taus = [q[k] for k in range(2, m - 1)]

    def rec(lvl, prev_cuts):
        if lvl == m - 2:
            return []
        if lvl == 0:
            cands = [(cls[0][0], cls[0][1]), (cls[0][1], cls[0][0])]
        else:
            cands = find_next_perm_symbolic(prev_cuts, cls[lvl], taus[lvl - 1], w_ord, max_solutions=branch)
        for p in cands:
            res = rec(lvl + 1, cuts_of(p))
            if res is not None:
                return [p] + res
        return None

    return rec(0, None)


def extract_constraints(m, ins_ord, floors):
    q = ins_ord
    groups = []
    for lvl in range(1, len(floors)):
        prev_c = cuts_of(floors[lvl - 1])
        cur_c = cuts_of(floors[lvl])
        tau = q[lvl + 1]
        for Wp in prev_c:
            alts = []
            for Wn in cur_c:
                f1 = [0] * m
                f2 = [0] * m
                for p in Wn:
                    f1[p] += 1
                    f2[p] -= 1
                for p in Wp:
                    f1[p] -= 1
                    f2[p] += 1
                f2[tau] += 1
                if sum(f1) < 0 or sum(f2) < 0:
                    continue
                alts.append((tuple(f1), tuple(f2)))
            groups.append(alts)
    return groups


def fast_nonneg(f, w_ord):
    s = 0
    for pt in reversed(w_ord):
        s += f[pt]
        if s < 0:
            return False
    return True


def fast_check(constraints, w_ord):
    for alts in constraints:
        if not any(fast_nonneg(f1, w_ord) and fast_nonneg(f2, w_ord) for f1, f2 in alts):
            return False
    return True


def find_aut(m, big):
    big_set = set(tuple(sorted(L)) for L in big)
    return [p for p in itertools.permutations(range(m))
            if all(tuple(sorted(p[x] for x in L)) in big_set for L in big)]


def find_stack_for_orbit(m, lines, w0):
    seen_io = set()
    for a, b, c in itertools.combinations(range(min(5, m)), 3):
        bas = (w0[a], w0[b], w0[c])
        if any(bas[0] in L and bas[1] in L and bas[2] in L for L in lines):
            continue
        rem = [w0[i] for i in range(m) if i not in (a, b, c)]
        cands = [bas + tuple(rem)]
        if len(rem) >= 2:
            cands.append(bas + tuple(rem[:-2]) + (rem[-1], rem[-2]))
        if len(rem) >= 3:
            for p_end in itertools.permutations(rem[-3:]):
                cands.append(bas + tuple(rem[:-3]) + p_end)
        for io in cands:
            if io in seen_io:
                continue
            seen_io.add(io)
            res = check_symbolic_stack_fast(m, lines, io, w0, branch=3)
            if res is not None:
                return (io, res)
    for a, b, c in itertools.combinations(range(min(6, m)), 3):
        bas = (w0[a], w0[b], w0[c])
        if any(bas[0] in L and bas[1] in L and bas[2] in L for L in lines):
            continue
        rem = [w0[i] for i in range(m) if i not in (a, b, c)]
        if len(rem) >= 4:
            for p_end in itertools.permutations(rem[-4:]):
                io = bas + tuple(rem[:-4]) + p_end
                if io in seen_io:
                    continue
                seen_io.add(io)
                res = check_symbolic_stack_fast(m, lines, io, w0, branch=4)
                if res is not None:
                    return (io, res)
    for io in itertools.permutations(w0):
        if any(io[0] in L and io[1] in L and io[2] in L for L in lines):
            continue
        if io in seen_io:
            continue
        seen_io.add(io)
        res = check_symbolic_stack_fast(m, lines, io, w0, branch=5)
        if res is not None:
            return (io, res)
    return None


def test_all_m_le_8():
    print("\n[3] Teorema M8 — Cierre incondicional de las 106 geometrias de m = 4..8 (todos los pesos):")
    t0 = time.time()
    rng = random.Random(31415)
    tot_geoms = 0
    for m in (4, 5, 6, 7, 8):
        cat = geom.catalogo(m)
        direct_cnt = 0
        free_red_cnt = 0
        fan_cnt = 0
        max_st = 0
        for idx, big in enumerate(cat):
            tot_geoms += 1
            # Caso casi-haz: una recta de m-1 puntos + 1 punto exterior -> certificado de 1 piso
            if any(len(L) == m - 1 for L in big):
                fan_cnt += 1
                L0 = next(L for L in big if len(L) == m - 1)
                e = next(p for p in range(m) if p not in L0)
                a = [rng.randint(1, 15) for _ in range(m)]
                K = sum(a[p] for p in L0)
                B = 0
                T_fan = []
                for p in L0[:-1]:
                    B += a[p]
                    T_fan.append((B - 1, K - B - 1, a[e] - 1))
                assert hilb_fast(T_fan, sum(a) - 3) == h_weighted(m, big, a)
                continue
            # En m=8, si hay un punto libre e (en ninguna recta >=3) y N\e tiene rango 3,
            # el Teorema EP-A(1) reduce a m=7 (ya cubierto 100% directamente)!
            used_pts = set(p for L in big for p in L)
            if m == 8 and len(used_pts) < 8:
                # Verificar que quitar e deja rango 3 (no todos los 7 puntos restantes son colineales)
                e = next(p for p in range(8) if p not in used_pts)
                assert not any(len(L) == 7 for L in big)
                free_red_cnt += 1
                continue
            # Cubrimiento simbolico directo del 100% de las orbitas!
            lines = all_lines_from_big(m, big)
            auts = find_aut(m, big)
            inv_auts = [tuple(aut.index(i) for i in range(m)) for aut in auts]
            seen = set()
            orbits = []
            for w in itertools.permutations(range(m)):
                if w in seen:
                    continue
                orbits.append(w)
                for a_aut in auts:
                    seen.add(tuple(a_aut[x] for x in w))
            unc = list(orbits)
            stacks = []
            while unc:
                w0 = unc[0]
                st = find_stack_for_orbit(m, lines, w0)
                assert st is not None, f"Fallo {m}_{idx} en orbita {w0}"
                io, fl = st
                # Verificacion independiente en w0 y control de Hilbert con vector concreto creciente en w0!
                assert verify_stack_symbolic(m, lines, io, fl, w0)
                a_concr = [0] * m
                val = 1
                for pt in w0:
                    val += rng.randint(0, 4)
                    a_concr[pt] = val
                T_concr = build_T_from_stack(io, fl, a_concr)
                assert hilb_fast(T_concr, sum(a_concr) - 3) == h_weighted(m, big, a_concr)
                cons = extract_constraints(m, io, fl)
                new_unc = [w for w in unc if not any(fast_check(cons, tuple(inv[x] for x in w)) for inv in inv_auts)]
                assert len(new_unc) < len(unc)
                stacks.append((io, fl))
                unc = new_unc
            direct_cnt += 1
            if len(stacks) > max_st:
                max_st = len(stacks)
        print(f"  m={m}: {len(cat):2d}/{len(cat):2d} OK (directas={direct_cnt:2d}, abanico={fan_cnt}, red.EP-A(1)={free_red_cnt:2d}, max_pilas={max_st:2d}) [{time.time()-t0:.1f}s]")
    assert tot_geoms == 106
    print(f"  TOTAL m=4..8: 106/106 geometrias 100% cubiertas incondicionalmente por pilas reales de 1 eje!")


def test_ag23():
    print("\n[4] Teorema AG(2,3) (m = 9, 840/840 orbitas de AGL_2(F_3), todos los pesos en Z_>=1^9):")
    t0 = time.time()
    rng = random.Random(271828)
    pts_ag3 = [(x, y) for x in range(3) for y in range(3)]
    ag3_big = []
    for a in range(3):
        for b in range(3):
            if a == 0 and b == 0:
                continue
            for c in range(3):
                L = tuple(sorted(i for i, (x, y) in enumerate(pts_ag3) if (a * x + b * y) % 3 == c))
                if L not in ag3_big:
                    ag3_big.append(L)
    auts_ag3 = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    if (a * d - b * c) % 3 == 0:
                        continue
                    for tx in range(3):
                        for ty in range(3):
                            auts_ag3.append(tuple(pts_ag3.index(((a * x + b * y + tx) % 3, (c * x + d * y + ty) % 3)) for x, y in pts_ag3))
    assert len(auts_ag3) == 432
    inv_ag3 = [tuple(aut.index(i) for i in range(9)) for aut in auts_ag3]
    ag3_orbits = [(0, 1, 3) + p for p in itertools.permutations([2, 4, 5, 6, 7, 8])] + \
                 [(0, 1, 2, 3) + p for p in itertools.permutations([4, 5, 6, 7, 8])]
    assert len(ag3_orbits) == 840
    ag3_lines = all_lines_from_big(9, ag3_big)

    unc = list(ag3_orbits)
    stacks = []
    while unc:
        w0 = unc[0]
        st = find_stack_for_orbit(9, ag3_lines, w0)
        assert st is not None, f"AG(2,3) fallo en {w0}"
        io, fl = st
        assert verify_stack_symbolic(9, ag3_lines, io, fl, w0)
        # Verificar Hilbert exacto en 2 vectores concretos del cono w0 (creciente y potencias)
        for mode in (0, 1):
            a_c = [0] * 9
            val = 1
            for pos, pt in enumerate(w0):
                val = (2 ** pos) if mode == 1 else (val + rng.randint(0, 5))
                a_c[pt] = val
            T_c = build_T_from_stack(io, fl, a_c)
            assert len(T_c) == 16
            assert hilb_fast(T_c, sum(a_c) - 3) == h_weighted(9, ag3_big, a_c)
        cons = extract_constraints(9, io, fl)
        new_unc = [w for w in unc if not any(fast_check(cons, tuple(inv[x] for x in w)) for inv in inv_ag3)]
        gain = len(unc) - len(new_unc)
        stacks.append((io, fl, gain))
        unc = new_unc
    print(f"  AG(2,3): 840/840 orbitas cubiertas por {len(stacks)} pilas reales explicitas de 1 eje ({time.time()-t0:.1f}s)!")
    for idx, (io, fl, gain) in enumerate(stacks, 1):
        print(f"    Pila #{idx:2d} (+{gain:3d} orbitas): ins={io}")


if __name__ == "__main__":
    test_fano_relax()
    test_PRC_and_EPA()
    test_all_m_le_8()
    test_ag23()
    print("\nTODOS LOS CONTROLES DE PILAS REALES EN CONOS DE ORDEN PASARON SIN ERRORES.")
