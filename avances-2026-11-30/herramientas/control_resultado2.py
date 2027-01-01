#!/usr/bin/env python3
r"""
Control independiente de herramientas/RESULTADO_2.md:
  - Bloque 1: Teoremas E1 (posicion general) y E2 (punto libre sobre L, (P1) y (P2))
              + ideales 3D puros explicitos.
  - Bloque 2: Teoremas E3 (|N \ L| <= 3) y E4 (L1 U L2 y L1 U L2 U {z}, a(z) <= min)
              + ideales 3D puros explicitos.
  - Bloque 3: Teorema L4 (|N \ L| = 4) en los 56 tipos combinatorios x 1.000 vectores
              aleatorios y adversarios = 56.000 certificados verificados independientemente.
  - Bloque 4: Ideales de orden 3D puros explicitos para TODAS las 7 ramas del Teorema L4
              (K1-R, K1-W2, Quad-R-H0, Quad-R-H1free, Quad-R-H1, Quad-R-H2opp, Quad-W2),
              comprobando cierre por decremento, pureza de grado a(N)-3 e igualdad exacta
              H_Gamma(y) == H_N(y) calculado directamente por actividad externa (H1).
"""

import itertools
import random
from collections import Counter


# ---------------------------------------------------------------------------
# Utilidades independientes de matroides ponderadas de rango 3 y ideales 3D
# ---------------------------------------------------------------------------

def lines_masks_from_lists(lines_list):
    return [sum(1 << i for i in L) for L in lines_list if len(L) >= 3]


def is_collinear_mask(lines_masks, mask):
    if mask.bit_count() <= 2:
        return True
    return any((mask & L) == mask for L in lines_masks)


def contraction_classes(n_pts, lines_masks, alive_mask, center):
    rem = alive_mask ^ (1 << center)
    used = 0
    cls = []
    for L in lines_masks:
        if L & (1 << center):
            blk = L & rem
            if blk:
                cls.append(blk)
                used |= blk
    left = rem ^ used
    while left:
        lsb = left & -left
        cls.append(lsb)
        left ^= lsb
    return cls


def h_poly_H1(n_pts, lines_masks, w):
    """Calcula H_N(y) = sum_{T no colineal} y^{D(T)} [a_p][a_q][a_r] (H1, independiente)."""
    # Precomputar rectas maximas para circuito fundamental de c respecto de T={p,q,r}
    # Para par (u,v), hallar la recta que los contiene (si tiene >= 3 puntos)
    pair_line = {}
    for L in lines_masks:
        pts = [i for i in range(n_pts) if L & (1 << i)]
        for u, v in itertools.combinations(pts, 2):
            pair_line[(u, v)] = L
            pair_line[(v, u)] = L

    deg_max = sum(w) - 3
    poly = [0] * (deg_max + 1)

    def poly_mul_qint(coeffs, a):
        # multiplica por 1 + y + ... + y^{a-1}
        res = [0] * (len(coeffs) + a - 1)
        for d, val in enumerate(coeffs):
            if val:
                for k in range(a):
                    res[d + k] += val
        return res

    for p, q, r in itertools.combinations(range(n_pts), 3):
        t_mask = (1 << p) | (1 << q) | (1 << r)
        if is_collinear_mask(lines_masks, t_mask):
            continue
        # Calcular D(T) = masa de puntos pasivos con orden natural 0 < 1 < ... < n_pts-1
        l_pq = pair_line.get((p, q), (1 << p) | (1 << q))
        l_pr = pair_line.get((p, r), (1 << p) | (1 << r))
        l_qr = pair_line.get((q, r), (1 << q) | (1 << r))
        D = 0
        for c in range(n_pts):
            if c in (p, q, r):
                continue
            bit = 1 << c
            if l_pq & bit:
                cmin = min(c, p, q)
            elif l_pr & bit:
                cmin = min(c, p, r)
            elif l_qr & bit:
                cmin = min(c, q, r)
            else:
                cmin = min(c, p, q, r)
            if c != cmin:
                D += w[c]
        box = [1]
        box = poly_mul_qint(box, w[p])
        box = poly_mul_qint(box, w[q])
        box = poly_mul_qint(box, w[r])
        for d, val in enumerate(box):
            poly[D + d] += val
    return poly


def staircase_2d(cuts, total_m):
    """Escalera 2D en N^2: union_{l in cuts} [0, total_m - l) x [0, l)."""
    pts = set()
    for l in cuts:
        for u in range(total_m - l):
            for v in range(l):
                pts.add((u, v))
    return pts


def ideal_from_1axis_stack(n_pts, w, stages, axis='z'):
    """Construye el ideal 3D explicito a partir de una pila de 1 eje.
    axis='z': pila en z (capas z en [C_{s-1}, C_s), escalera en (x, y) = [0, m-C_s-l) x [0, l)).
    axis='y': pila en y (capas y en [C_{s-1}, C_s), escalera en (z, x) = [0, m-C_s-l) x [0, l),
              como en RESULTADO_8.md §4 para Teorema W2).
    """
    m = sum(w[i] for i in range(n_pts))
    Gamma = set()
    C = 0
    for j, ord_cls in stages:
        ws = [sum(w[i] for i in range(n_pts) if c & (1 << i)) for c in ord_cls]
        cuts = []
        s = 0
        for v in ws[:-1]:
            s += v
            cuts.append(s)
        C_prev = C
        C += w[j]
        W_rem = m - C
        E = staircase_2d(cuts, W_rem)
        for a_coord in range(C_prev, C):
            for u, v in E:
                if axis == 'z':
                    Gamma.add((u, v, a_coord))
                elif axis == 'y':
                    # escalera en (z, x): z = u < W_rem - l, x = v < l
                    Gamma.add((v, a_coord, u))
                else:
                    raise ValueError(axis)
    return Gamma


def ideal_from_W2(n_pts, w, p1, p2, ep1_rays, ep2_rays, stages_pp):
    """Construye el ideal 3D explicito Gamma de Teorema W2 (RESULTADO_8.md §4)."""
    # N'' = N \ {p1, p2}, m'' = a(N''), m' = m'' + a(p2)
    a1, a2 = w[p1], w[p2]
    m_tot = sum(w)
    m_pp = m_tot - a1 - a2
    m_p = m_pp + a2

    # Construir Gamma'' apilado en eje y (sobre N'', usando pesos con w[p1]=w[p2]=0)
    w_pp = list(w)
    w_pp[p1] = 0
    w_pp[p2] = 0
    Gamma_pp = ideal_from_1axis_stack(n_pts, w_pp, stages_pp, axis='y')

    # E_{p2} en (y, z): union_t [0, M_t) x [0, m'' - M_t)
    Ms = []
    s = 0
    for r in ep2_rays[:-1]:
        s += sum(w[i] for i in range(n_pts) if r & (1 << i))
        Ms.append(s)
    Ep2 = set()
    for M in Ms:
        for y in range(M):
            for z in range(m_pp - M):
                Ep2.add((y, z))

    # Gamma' = ([0, a2) x E_{p2}) U (Gamma'' + a2 e_1)
    Gamma_p = set()
    for x in range(a2):
        for y, z in Ep2:
            Gamma_p.add((x, y, z))
    for x, y, z in Gamma_pp:
        Gamma_p.add((x + a2, y, z))

    # E_{p1} en (x, y): union_r [0, m' - L_r) x [0, L_r)
    Ls = []
    s = 0
    for r in ep1_rays:
        s += sum(w[i] for i in range(n_pts) if r & (1 << i))
        Ls.append(s)
    Ep1 = set()
    for L in Ls:
        for x in range(m_p - L):
            for y in range(L):
                Ep1.add((x, y))

    # Gamma = (E_{p1} x [0, a1)) U (Gamma' + a1 e_3)
    Gamma = set()
    for x, y in Ep1:
        for z in range(a1):
            Gamma.add((x, y, z))
    for x, y, z in Gamma_p:
        Gamma.add((x, y, z + a1))
    return Gamma


def verify_pure_3d_ideal(Gamma, n_pts, lines_masks, w):
    """Verificacion literal e independiente de ideal de orden puro 3D contra H_N(y)."""
    expected = h_poly_H1(n_pts, lines_masks, w)
    target_deg = sum(w) - 3
    assert len(Gamma) == sum(expected), f"|Gamma|={len(Gamma)} != sum(H)={sum(expected)}"
    # 1. Cierre por decremento y pureza
    h_obs = [0] * (target_deg + 1)
    for x, y, z in Gamma:
        assert x >= 0 and y >= 0 and z >= 0
        if x > 0:
            assert (x - 1, y, z) in Gamma, f"No cerrado en x en {(x,y,z)}"
        if y > 0:
            assert (x, y - 1, z) in Gamma, f"No cerrado en y en {(x,y,z)}"
        if z > 0:
            assert (x, y, z - 1) in Gamma, f"No cerrado en z en {(x,y,z)}"
        d = x + y + z
        assert d <= target_deg, f"Grado {d} > {target_deg}"
        h_obs[d] += 1
        # Si es maximal, debe tener grado target_deg
        if ((x + 1, y, z) not in Gamma and
            (x, y + 1, z) not in Gamma and
            (x, y, z + 1) not in Gamma):
            assert d == target_deg, f"Maximal {(x,y,z)} de grado {d} != {target_deg}"
    # 2. Serie de Hilbert exacta
    assert h_obs == expected, f"H_Gamma={h_obs} != H_N={expected}"
    return len(Gamma)


def verify_1axis_stack(n_pts, lines_masks, w, stages):
    alive = (1 << n_pts) - 1
    prev_cuts = None
    for idx, (j, ord_cls) in enumerate(stages):
        assert alive & (1 << j), f"Etapa {idx}: {j} no vivo"
        true_cls = set(contraction_classes(n_pts, lines_masks, alive, j))
        assert set(ord_cls) == true_cls and len(ord_cls) == len(true_cls), \
            f"Etapa {idx}: clases invalidas"
        ws = [sum(w[i] for i in range(n_pts) if c & (1 << i)) for c in ord_cls]
        cuts = []
        s = 0
        for v in ws[:-1]:
            s += v
            cuts.append(s)
        if prev_cuts is not None:
            win = w[j]
            for c in cuts:
                assert any(c <= p <= c + win for p in prev_cuts), \
                    f"Lema 4 falla en etapa {idx} (j={j}, win={win}): {c} vs {prev_cuts}"
        prev_cuts = cuts
        alive ^= (1 << j)
    assert is_collinear_mask(lines_masks, alive), "Resto final no colineal"
    return True


def verify_W2_certificate(n_pts, lines_masks, w, p1, p2, ep1_rays, ep2_rays, stages_pp):
    full = (1 << n_pts) - 1
    K0 = 0
    for L in lines_masks:
        if (L & (1 << p1)) and (L & (1 << p2)):
            K0 = L ^ (1 << p1) ^ (1 << p2)
            break
    npp = full ^ (1 << p1) ^ (1 << p2)
    alive = npp
    prev_cuts = None
    C_list, first_list, last_list = [], [], []
    C = 0
    for idx, (j, ord_cls) in enumerate(stages_pp):
        assert alive & (1 << j)
        true_cls = set(contraction_classes(n_pts, lines_masks, alive, j))
        assert set(ord_cls) == true_cls and len(ord_cls) == len(true_cls)
        ws = [sum(w[i] for i in range(n_pts) if c & (1 << i)) for c in ord_cls]
        cuts = []
        s = 0
        for v in ws[:-1]:
            s += v
            cuts.append(s)
        if prev_cuts is not None:
            for c in cuts:
                assert any(c <= p <= c + w[j] for p in prev_cuts), f"W2 Lema 4 falla en {idx}"
        prev_cuts = cuts
        C += w[j]
        C_list.append(C)
        first_list.append(ws[0])
        last_list.append(ws[-1])
        alive ^= (1 << j)
    assert is_collinear_mask(lines_masks, alive)

    true_p2 = set(contraction_classes(n_pts, lines_masks, npp | (1 << p2), p2))
    assert set(ep2_rays) == true_p2 and len(ep2_rays) == len(true_p2)
    if K0:
        assert ep2_rays[-1] == K0
    Ms = []
    s = 0
    for r in ep2_rays[:-1]:
        s += sum(w[i] for i in range(n_pts) if r & (1 << i))
        Ms.append(s)
    for C_s, f_s in zip(C_list, first_list):
        assert any(C_s <= M <= C_s + f_s for M in Ms), f"W2-x falla: [{C_s},{C_s+f_s}] vs {Ms}"

    true_p1_all = set(contraction_classes(n_pts, lines_masks, full, p1))
    b_last = (1 << p2) | K0
    assert b_last in true_p1_all
    true_p1_rest = true_p1_all - {b_last}
    assert set(ep1_rays) == true_p1_rest and len(ep1_rays) == len(true_p1_rest)
    Ls = []
    s = 0
    for r in ep1_rays:
        s += sum(w[i] for i in range(n_pts) if r & (1 << i))
        Ls.append(s)
    for C_s, l_s in zip(C_list, last_list):
        assert any(C_s <= L <= C_s + l_s for L in Ls), f"W2-z falla: [{C_s},{C_s+l_s}] vs {Ls}"
    return True


def make_inter(lines_masks, L_pts):
    L_mask = sum(1 << u for u in L_pts)
    def inter(a, b):
        ab = (1 << a) | (1 << b)
        for M in lines_masks:
            if (M & ab) == ab:
                hit = M & L_mask
                if hit:
                    return hit.bit_length() - 1
        return None
    return inter


def build_order(n_pts, lines_masks, alive, j, preferred_reps):
    cls = contraction_classes(n_pts, lines_masks, alive, j)
    placed = []
    used = set()
    for rep in preferred_reps:
        if rep is None:
            continue
        for c in cls:
            if c not in used and (c & (1 << rep)):
                placed.append(c)
                used.add(c)
    for c in cls:
        if c not in used:
            placed.append(c)
            used.add(c)
    return placed


# ---------------------------------------------------------------------------
# Construcciones exactas de RESULTADO_2.md (E1, E2, E3, E4, L4)
# ---------------------------------------------------------------------------

def apply_E1(n_pts_old, stages_old):
    """Agrega v = n_pts_old en posicion general (Teorema E1)."""
    v = n_pts_old
    j1, ord1 = stages_old[0]
    pi0 = [1 << j1]
    for blk in ord1:
        m = blk
        while m:
            lsb = m & -m
            pi0.append(lsb)
            m ^= lsb
    return [(v, pi0)] + stages_old


def apply_E2_P1(n_pts_old, stages_old):
    """Agrega v = n_pts_old libre sobre L bajo (P1) (Teorema E2)."""
    v_bit = 1 << n_pts_old
    return [(j, ord_cls + [v_bit]) for j, ord_cls in stages_old]


def apply_E2_P2(n_pts_old, L_old_mask, stages_old):
    """Agrega v = n_pts_old libre sobre L bajo (P2) (Teorema E2)."""
    v = n_pts_old
    j1, ord1 = stages_old[0]
    assert L_old_mask & (1 << j1)
    L_minus_j1 = L_old_mask ^ (1 << j1)
    pi0 = []
    for blk in ord1:
        if blk == L_minus_j1:
            pi0.append(L_old_mask)
        else:
            m = blk
            while m:
                lsb = m & -m
                pi0.append(lsb)
                m ^= lsb
    return [(v, pi0)] + stages_old


def construct_E3(n_pts, lines_masks, R_pts, L_pts, w):
    r"""Teorema E3: |N \ L| <= 3 -> pila en 1 eje con propiedad (P1)."""
    full = (1 << n_pts) - 1
    inter = make_inter(lines_masks, L_pts)
    if len(R_pts) == 1:
        x = R_pts[0]
        return [(x, build_order(n_pts, lines_masks, full, x, L_pts))]
    if len(R_pts) == 2:
        x, y = R_pts
        return [
            (x, build_order(n_pts, lines_masks, full, x, L_pts + [y])),
            (y, build_order(n_pts, lines_masks, full ^ (1 << x), y, L_pts)),
        ]
    assert len(R_pts) == 3
    m3 = sum(1 << p for p in R_pts)
    if any((M & m3) == m3 for M in lines_masks):
        x, y, z = R_pts
        u0 = inter(x, y)
        F = [u for u in L_pts if u != u0]
        return [
            (x, build_order(n_pts, lines_masks, full, x, [y, u0] + F)),
            (y, build_order(n_pts, lines_masks, full ^ (1 << x), y, [z, u0] + F)),
            (z, build_order(n_pts, lines_masks, full ^ (1 << x) ^ (1 << y), z, [u0] + F)),
        ]
    # Triangulo: y >= z
    x, y, z = sorted(R_pts, key=lambda p: w[p]) # x libre; ordenamos para tener y >= z
    # Reordenar: y >= z (por ejemplo tomar los dos mas pesados como y, z o x libre)
    sR = sorted(R_pts, key=lambda p: -w[p])
    x, y, z = sR[2], sR[0], sR[1] # y >= z!
    uxy, uxz, uyz = inter(x, y), inter(x, z), inter(y, z)
    F = [u for u in L_pts if u not in (uxy, uxz, uyz)]
    return [
        (x, build_order(n_pts, lines_masks, full, x, [y, uxy] + F + [uyz, z, uxz])),
        (y, build_order(n_pts, lines_masks, full ^ (1 << x), y, [uxy] + F + [z, uyz, uxz])),
        (z, build_order(n_pts, lines_masks, full ^ (1 << x) ^ (1 << y), z, [uxy] + F + [uyz, uxz])),
    ]


def construct_E4_two_lines(n_pts, lines_masks, L1_pts, L2_pts, w, split_k=0):
    r"""Teorema E4(1): N = L1 U L2, borrando L2 \ L1 con [Y_L, L2^(s), Y_R]."""
    L1_set, L2_set = set(L1_pts), set(L2_pts)
    u0_list = list(L1_set & L2_set)
    u0 = u0_list[0] if u0_list else None
    Y = [u for u in L1_pts if u not in L2_set]
    J = [v for v in L2_pts if v not in L1_set]
    YL, YR = Y[:split_k], Y[split_k:]
    alive = (1 << n_pts) - 1
    stages = []
    for idx, j in enumerate(J):
        rem_rep = J[idx + 1] if idx + 1 < len(J) else u0
        reps = YL + ([rem_rep] if rem_rep is not None else []) + YR
        stages.append((j, build_order(n_pts, lines_masks, alive, j, reps)))
        alive ^= (1 << j)
    return stages


def construct_E4_plus_z(n_pts, lines_masks, L1_pts, L2_pts, z_pt, w):
    """Teorema E4(2): N = L1 U L2 U {z} con a(z) <= a(y_2), ..., a(y_k)."""
    L1_set, L2_set = set(L1_pts), set(L2_pts)
    u0_list = list(L1_set & L2_set)
    u0 = u0_list[0] if u0_list else None
    inter_L1 = make_inter(lines_masks, [u for u in L1_pts if u not in L2_set])
    ys = sorted([v for v in L2_pts if v not in L1_set], key=lambda v: w[v]) # y_1 minimo, y_2..y_k >= a(z)
    assert all(w[v] >= w[z_pt] for v in ys[1:])
    xs = [inter_L1(z_pt, y) for y in ys]
    xs_set = set(x for x in xs if x is not None)
    F = [u for u in L1_pts if u not in L2_set and u not in xs_set]
    alive = (1 << n_pts) - 1
    stages = []
    k = len(ys)
    for s in range(k):
        y = ys[s]
        rem_rep = ys[s + 1] if s + 1 < k else u0
        after_z = [xs[i] for i in range(s - 1, -1, -1) if xs[i] is not None]
        before_z = [xs[i] for i in range(k - 1, s, -1) if xs[i] is not None]
        reps = ([rem_rep] if rem_rep is not None else []) + before_z + [z_pt] + after_z + F
        stages.append((y, build_order(n_pts, lines_masks, alive, y, reps)))
        alive ^= (1 << y)
    reps_z = ([u0] if u0 is not None else []) + [xs[i] for i in range(k - 1, -1, -1) if xs[i] is not None] + F
    stages.append((z_pt, build_order(n_pts, lines_masks, alive, z_pt, reps_z)))
    return stages


def build_quad_R_opp(n_pts, lines_masks, R_pts, L_pts, w, e1, e2, u_extra_last=()):
    """Lema Q-R de RESULTADO_2.md §4."""
    inter = make_inter(lines_masks, L_pts)
    full = (1 << n_pts) - 1
    a, b = e1
    c, d = sorted(e2, key=lambda q: -w[q])
    u_ab, u_cd = inter(a, b), inter(c, d)
    u_ad = inter(a, d); w_ad = w[u_ad] if u_ad is not None else 0
    u_bd = inter(b, d); w_bd = w[u_bd] if u_bd is not None else 0
    pa, pb = (a, b) if w_ad <= w_bd else (b, a)
    u_pad, u_pac = inter(pa, d), inter(pa, c)
    u_pbd, u_pbc = inter(pb, d), inter(pb, c)
    extra = list(u_extra_last)
    S_prime = [u for u in L_pts if u not in (u_ab, u_cd) and u not in extra]
    rest1 = [u for u in S_prime if u not in (u_pad, u_pac)]
    rest234 = [u for u in S_prime if u not in (u_pbd, u_pbc)]

    seq = [pa, pb, c, d]
    r1_rep = [pb, u_ab, d] + ([u_cd] if u_cd is not None and u_cd != u_ab else []) + rest1 + [c] + extra
    r2_rep = ([u_ab] if u_ab is not None else []) + [d] + ([u_cd] if u_cd is not None and u_cd != u_ab else []) + rest234 + [c] + extra
    if u_ab is not None and u_cd == u_ab:
        r3_rep = [u_ab, d] + ([u_pbd] if u_pbd is not None else []) + rest234 + ([u_pbc] if u_pbc is not None else []) + extra
        r4_rep = [u_ab] + ([u_pbd] if u_pbd is not None else []) + rest234 + ([u_pbc] if u_pbc is not None else []) + extra
    else:
        r3_rep = ([u_ab] if u_ab is not None else []) + ([u_pbd] if u_pbd is not None else []) + [d] + rest234 + ([u_pbc] if u_pbc is not None else []) + extra
        r4_rep = ([u_ab] if u_ab is not None else []) + ([u_pbd] if u_pbd is not None else []) + ([u_cd] if u_cd is not None else []) + rest234 + ([u_pbc] if u_pbc is not None else []) + extra

    stages = []
    alive = full
    for j, rep in zip(seq, [r1_rep, r2_rep, r3_rep, r4_rep]):
        stages.append((j, build_order(n_pts, lines_masks, alive, j, rep)))
        alive ^= (1 << j)
    return stages


def construct_L4(n_pts, lines_masks, R_pts, L_pts, w):
    """Construccion determinista completa del Teorema L4 (RESULTADO_2.md §4)."""
    inter = make_inter(lines_masks, L_pts)
    full = (1 << n_pts) - 1

    col3 = None
    for triple in itertools.combinations(R_pts, 3):
        m3 = sum(1 << q for q in triple)
        if any((M & m3) == m3 for M in lines_masks):
            col3 = list(triple)
            break

    if col3 is not None:
        w_pt = [q for q in R_pts if q not in col3][0]
        x1, x2, x3 = sorted(col3, key=lambda q: -w[q])
        u0 = inter(x1, x2)
        y1, y2, y3 = inter(w_pt, x1), inter(w_pt, x2), inter(w_pt, x3)
        F = [u for u in L_pts if u not in (u0, y1, y2, y3)]
        if y2 is None or w[y2] < w[x3]:
            seq = [w_pt, x1, x2, x3]
            reps = [
                [x1, y1, u0, x2, y2, x3, y3] + F,
                [y1, x2, u0, y2, y3] + F,
                [y1, x3, u0, y2, y3] + F,
                [y1, u0, y2, y3] + F,
            ]
            stages = []
            alive = full
            for j, rep in zip(seq, reps):
                stages.append((j, build_order(n_pts, lines_masks, alive, j, rep)))
                alive ^= (1 << j)
            return "K1-R", ("1axis", stages)

        p1, p2 = w_pt, x1
        npp = full ^ (1 << p1) ^ (1 << p2)
        mid = [u for u in L_pts if u not in (u0, y2)]
        st_pp = [
            (x2, build_order(n_pts, lines_masks, npp, x2, [x3, u0] + mid + [y2])),
            (x3, build_order(n_pts, lines_masks, npp ^ (1 << x2), x3, ([u0] if u0 is not None else []) + mid + [y2])),
        ]
        ep2 = build_order(n_pts, lines_masks, npp | (1 << p2), p2,
                          [x2] + [u for u in L_pts if u not in (u0, y1)] + ([y1] if y1 is not None else []))
        all_p1 = contraction_classes(n_pts, lines_masks, full, p1)
        b_last = (1 << p2) | ((1 << y1) if y1 is not None else 0)
        rest_p1 = [c for c in all_p1 if c != b_last]
        rest_p1.sort(key=lambda c: 0 if (c & (1 << x2)) else 1)
        return "K1-W2", ("W2", p1, p2, rest_p1, ep2, st_pp)

    # Caso 2: Cuadrangulo
    r1, r2, r3, r4 = sorted(R_pts, key=lambda q: -w[q])
    mu = w[r4]
    heavy_L = sorted([u for u in L_pts if w[u] >= mu], key=lambda u: -w[u])

    if len(heavy_L) <= 1:
        if len(heavy_L) == 0:
            return "Quad-R-H0", ("1axis", build_quad_R_opp(n_pts, lines_masks, R_pts, L_pts, w, (r1, r2), (r3, r4)))
        u_top = heavy_L[0]
        edges_u = [(p, q) for p, q in itertools.combinations(R_pts, 2) if inter(p, q) == u_top]
        if edges_u:
            e1 = edges_u[0]
            e2 = tuple(q for q in R_pts if q not in e1)
            return "Quad-R-H1", ("1axis", build_quad_R_opp(n_pts, lines_masks, R_pts, L_pts, w, e1, e2))
        return "Quad-R-H1free", ("1axis", build_quad_R_opp(n_pts, lines_masks, R_pts, L_pts, w, (r1, r2), (r3, r4), u_extra_last=(u_top,)))

    if len(heavy_L) == 2:
        u_top, u_2nd = heavy_L[0], heavy_L[1]
        for e1 in itertools.combinations(R_pts, 2):
            e2 = tuple(q for q in R_pts if q not in e1)
            if inter(e1[0], e1[1]) == u_top and inter(e2[0], e2[1]) == u_2nd:
                return "Quad-R-H2opp", ("1axis", build_quad_R_opp(n_pts, lines_masks, R_pts, L_pts, w, e1, e2))

    # Subcaso 2c: Teorema W2
    z = r4
    ok_assign = None
    for p1, p2 in [(r1, r2), (r1, r3), (r2, r3)]:
        y = [q for q in (r1, r2, r3) if q not in (p1, p2)][0]
        u12, u1z, u2z = inter(p1, p2), inter(p1, z), inter(p2, z)
        u1y, u2y = inter(p1, y), inter(p2, y)
        cands_R = [u for u in heavy_L if u not in (u12, u1z) and (u1y is None or u1y == u or w[u1y] <= w[u])]
        cands_L = [u for u in heavy_L if u not in (u12, u2z) and (u2y is None or u2y == u or w[u2y] <= w[u])]
        for uR in cands_R:
            for uL in cands_L:
                if uR != uL:
                    ok_assign = (p1, p2, y, uR, uL)
                    break
            if ok_assign:
                break
        if ok_assign:
            break
    assert ok_assign is not None, f"Subcaso 2c sin asignacion: heavy={heavy_L}, w={w}"
    p1, p2, y, uR, uL = ok_assign
    u12, u1y, u2y = inter(p1, p2), inter(p1, y), inter(p2, y)
    npp = full ^ (1 << p1) ^ (1 << p2)
    mid = [u for u in L_pts if u not in (uL, uR)]
    st_pp = [
        (y, build_order(n_pts, lines_masks, npp, y, [uL] + mid + [z, uR])),
        (z, build_order(n_pts, lines_masks, npp ^ (1 << y), z, [uL] + mid + [uR])),
    ]
    ep2_reps = [y] + ([uL] if uL != u2y else []) + [u for u in L_pts if u not in (u2y, uL, u12)] + [z] + ([u12] if u12 is not None else [])
    ep2 = build_order(n_pts, lines_masks, npp | (1 << p2), p2, ep2_reps)
    all_p1 = contraction_classes(n_pts, lines_masks, full, p1)
    b_last = (1 << p2) | ((1 << u12) if u12 is not None else 0)
    rest_p1 = [c for c in all_p1 if c != b_last]
    rest_p1.sort(key=lambda c: 0 if (c & (1 << y)) else (1 if (c & (1 << uR)) else 2))
    return "Quad-W2", ("W2", p1, p2, rest_p1, ep2, st_pp)


def verify_L4_cert(n_pts, lines_masks, w, cert):
    if cert[0] == "1axis":
        verify_1axis_stack(n_pts, lines_masks, w, cert[1])
    else:
        _, p1, p2, rest_p1, ep2, st_pp = cert
        verify_W2_certificate(n_pts, lines_masks, w, p1, p2, rest_p1, ep2, st_pp)


def ideal_from_L4_cert(n_pts, w, cert):
    if cert[0] == "1axis":
        return ideal_from_1axis_stack(n_pts, w, cert[1], axis='z')
    _, p1, p2, rest_p1, ep2, st_pp = cert
    return ideal_from_W2(n_pts, w, p1, p2, rest_p1, ep2, st_pp)


# ---------------------------------------------------------------------------
# Ejecucion de los 4 bloques de control
# ---------------------------------------------------------------------------

def main():
    rng = random.Random(20261202)
    print("=== CONTROL INDEPENDIENTE: herramientas/RESULTADO_2.md ===")

    # --- BLOQUE 1: Teoremas E1 y E2 ---
    # 1a. U_{3,m} (m = 4..8) via E1 desde U_{3,3}
    n_e1 = 0
    for m in range(4, 9):
        for _ in range(30):
            w = [rng.randint(1, 50) for _ in range(m)]
            st = [(0, [1 << 1, 1 << 2])]
            for k in range(3, m):
                st = apply_E1(k, st)
            verify_1axis_stack(m, [], w, st)
            n_e1 += 1
    # Ideal 3D explicito para U_{3,6} con pesos asimetricos
    w_u36 = [2, 5, 1, 4, 3, 2]
    st_u36 = [(0, [1 << 1, 1 << 2])]
    for k in range(3, 6):
        st_u36 = apply_E1(k, st_u36)
    sz_u36 = verify_pure_3d_ideal(ideal_from_1axis_stack(6, w_u36, st_u36), 6, [], w_u36)

    # 1b. E1 y E2 (P1) y (P2) sobre Fano (7 pts -> 9 pts)
    fano = [[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6],[4,5,6]]
    fano_m = lines_masks_from_lists(fano)
    # P1 en Fano: w = [4,3,3,2, 1,1,1] (L={4,5,6} liviana) -> agregar 2 puntos libres en L = {7, 8}
    w_fp1 = [4, 3, 3, 2, 1, 1, 1, 3, 2]
    _, cert_fp1 = construct_L4(7, fano_m, [0,1,2,3], [4,5,6], w_fp1[:7])
    assert cert_fp1[0] == "1axis"
    st_fp1 = apply_E2_P1(7, cert_fp1[1])
    st_fp1 = apply_E2_P1(8, st_fp1)
    fano_ext = [[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6],[4,5,6,7,8]]
    fano_ext_m = lines_masks_from_lists(fano_ext)
    verify_1axis_stack(9, fano_ext_m, w_fp1, st_fp1)
    sz_fp1 = verify_pure_3d_ideal(ideal_from_1axis_stack(9, w_fp1, st_fp1), 9, fano_ext_m, w_fp1)

    # P2 en Fano: pila con j1 = 4 in L = {4,5,6} (e.g. w = [1,2,1,1, 4,5,3] -> seq [4,5,0,2])
    # Verificamos E2 (P2) agregando 2 puntos libres 7, 8 sobre L={4,5,6} con pesos arbitrarios!
    w_fp2 = [1, 2, 1, 1, 3, 4, 2, 5, 2]
    # Pila P2 explicita en Fano para w_fp2[:7]:
    # j1=4 (win -): [{0,1}, {2,3}, {5,6}] -> cuts 3, 5
    # j2=5 (win 4): [{0,2}, {1,3}, {6}]   -> cuts 2, 5 (2 in [3-4,3], 5 in [5-4,5])
    # j3=1 (win 2): [{0}, {3}, {2,6}]     -> cuts 1, 2 (1 in [2-2,2], 2 in [2-2,2])
    # j4=2 (win 1): [{0}, {3}, {6}]       -> cuts 1, 2 (identicos!)
    st_p2_base = [
        (4, [(1<<0)|(1<<1), (1<<2)|(1<<3), (1<<5)|(1<<6)]),
        (5, [(1<<0)|(1<<2), (1<<1)|(1<<3), (1<<6)]),
        (1, [(1<<0), (1<<3), (1<<2)|(1<<6)]),
        (2, [(1<<0), (1<<3), (1<<6)]),
    ]
    verify_1axis_stack(7, fano_m, w_fp2[:7], st_p2_base)
    st_fp2 = apply_E2_P2(7, (1<<4)|(1<<5)|(1<<6), st_p2_base)
    st_fp2 = apply_E2_P2(8, (1<<4)|(1<<5)|(1<<6)|(1<<7), st_fp2)
    verify_1axis_stack(9, fano_ext_m, w_fp2, st_fp2)
    sz_fp2 = verify_pure_3d_ideal(ideal_from_1axis_stack(9, w_fp2, st_fp2), 9, fano_ext_m, w_fp2)

    # E1 sobre Fano (agregar punto 7 en posicion general con peso 4)
    w_fe1 = [3, 2, 2, 2, 1, 1, 1, 4]
    _, cert_fe1 = construct_L4(7, fano_m, [0,1,2,3], [4,5,6], w_fe1[:7])
    st_fe1 = apply_E1(7, cert_fe1[1])
    verify_1axis_stack(8, fano_m, w_fe1, st_fe1)
    sz_fe1 = verify_pure_3d_ideal(ideal_from_1axis_stack(8, w_fe1, st_fe1), 8, fano_m, w_fe1)
    print(f"[Bloque 1] E1 y E2 OK: {n_e1} U_{{3,m}} + 4 ideales 3D explicitos (tamanios {sz_u36}, {sz_fp1}, {sz_fp2}, {sz_fe1}), 0 fallas")

    # --- BLOQUE 2: Teoremas E3 y E4 ---
    n_e3 = 0
    for col in [False, True]:
        for k_inter in (range(2) if col else range(4)):
            for extra in [0, 3]:
                R = [0, 1, 2]; L = []; lines = []; nxt = 3
                if col:
                    l2 = [0, 1, 2]
                    if k_inter: l2.append(nxt); L.append(nxt); nxt += 1
                    lines.append(l2)
                else:
                    pairs = [(0,1),(0,2),(1,2)]
                    for a, b in pairs[:k_inter]:
                        lines.append([a, b, nxt]); L.append(nxt); nxt += 1
                for _ in range(extra): L.append(nxt); nxt += 1
                while len(L) < 2: L.append(nxt); nxt += 1
                lines.append(L)
                lm = lines_masks_from_lists(lines)
                for _ in range(100):
                    w = [rng.randint(1, 100) for _ in range(nxt)]
                    st = construct_E3(nxt, lm, R, L, w)
                    verify_1axis_stack(nxt, lm, w, st)
                    n_e3 += 1
    # Ideal 3D explicito para E3 (triangulo con 3 intersecciones + 1 libre, 7 pts)
    e3_lines = [[0,1,3],[0,2,4],[1,2,5],[3,4,5,6]]
    e3_m = lines_masks_from_lists(e3_lines)
    w_e3 = [2, 4, 3, 5, 2, 3, 2]
    st_e3 = construct_E3(7, e3_m, [0,1,2], [3,4,5,6], w_e3)
    verify_1axis_stack(7, e3_m, w_e3, st_e3)
    sz_e3 = verify_pure_3d_ideal(ideal_from_1axis_stack(7, w_e3, st_e3), 7, e3_m, w_e3)

    # E4(1) y E4(2): dos rectas (disjuntas e incidentes) + z con a(z) <= min
    n_e4 = 0
    for has_u0 in [False, True]:
        for s1, s2 in [(3, 3), (4, 5), (6, 4)]:
            L1 = list(range(s1))
            if has_u0:
                L2 = [0] + list(range(s1, s1 + s2 - 1))
                nxt = s1 + s2 - 1
            else:
                L2 = list(range(s1, s1 + s2))
                nxt = s1 + s2
            lm = lines_masks_from_lists([L1, L2])
            for _ in range(50):
                w = [rng.randint(1, 100) for _ in range(nxt)]
                sk = rng.randint(0, len([u for u in L1 if u not in set(L2)]))
                st = construct_E4_two_lines(nxt, lm, L1, L2, w, split_k=sk)
                verify_1axis_stack(nxt, lm, w, st)
                n_e4 += 1
            # Agregar z con parejas entre L1\L2 y L2\L1
            z_pt = nxt
            L1_rem = [u for u in L1 if u not in set(L2)]
            L2_rem = [v for v in L2 if v not in set(L1)]
            k_p = min(len(L1_rem), len(L2_rem))
            lines_z = [L1, L2] + [[z_pt, L1_rem[i], L2_rem[i]] for i in range(k_p)]
            lm_z = lines_masks_from_lists(lines_z)
            for _ in range(50):
                w = [rng.randint(10, 100) for _ in range(nxt + 1)]
                # Permitir que un punto de L2_rem sea < a(z), los demas >= a(z)
                y_sorted = sorted(L2_rem, key=lambda v: w[v])
                w[z_pt] = rng.randint(1, w[y_sorted[1]])
                st = construct_E4_plus_z(nxt + 1, lm_z, L1, L2, z_pt, w)
                verify_1axis_stack(nxt + 1, lm_z, w, st)
                n_e4 += 1
    # Ideal 3D explicito para E4(1) y E4(2)
    l1_e4, l2_e4 = [0,1,2,3], [0,4,5,6]
    lm_e4_1 = lines_masks_from_lists([l1_e4, l2_e4])
    w_e4_1 = [2, 3, 2, 4, 3, 2, 3]
    st_e4_1 = construct_E4_two_lines(7, lm_e4_1, l1_e4, l2_e4, w_e4_1, split_k=1)
    sz_e4_1 = verify_pure_3d_ideal(ideal_from_1axis_stack(7, w_e4_1, st_e4_1), 7, lm_e4_1, w_e4_1)

    lm_e4_2 = lines_masks_from_lists([l1_e4, l2_e4, [7,1,4], [7,2,5], [7,3,6]])
    w_e4_2 = [2, 4, 3, 2, 1, 3, 3, 2] # y_1=4(1), y_2=5(3)>=2, y_3=6(3)>=2, z=7(2)!
    st_e4_2 = construct_E4_plus_z(8, lm_e4_2, l1_e4, l2_e4, 7, w_e4_2)
    verify_1axis_stack(8, lm_e4_2, w_e4_2, st_e4_2)
    sz_e4_2 = verify_pure_3d_ideal(ideal_from_1axis_stack(8, w_e4_2, st_e4_2), 8, lm_e4_2, w_e4_2)
    print(f"[Bloque 2] E3 y E4 OK: {n_e3} E3 + {n_e4} E4 + 3 ideales 3D explicitos (tamanios {sz_e3}, {sz_e4_1}, {sz_e4_2}), 0 fallas")

    # --- BLOQUE 3: Teorema L4 en los 56 tipos x 1.000 instancias = 56.000 controles ---
    mats = []
    for has_u0 in [False, True]:
        for k_y in [0, 1, 2, 3]:
            for extra_F in [0, 2]:
                R = [0, 1, 2, 3]; L = []; lines = []; nxt = 4
                l2 = [0, 1, 2]
                if has_u0: l2.append(nxt); L.append(nxt); nxt += 1
                lines.append(l2)
                for i in range(k_y): lines.append([i, 3, nxt]); L.append(nxt); nxt += 1
                for _ in range(extra_F): L.append(nxt); nxt += 1
                while len(L) < 2: L.append(nxt); nxt += 1
                lines.append(L)
                mats.append((f"K1_u0={int(has_u0)}_y={k_y}_F={extra_F}", nxt, R, L, lines))
    opp = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
    for t0, t1, t2 in itertools.combinations_with_replacement([0, 1, 'D', 2], 3):
        for extra_F in [0, 2]:
            R = [0, 1, 2, 3]; L = []; lines = []; nxt = 4
            for tp, (eA, eB) in zip([t0, t1, t2], opp):
                if tp == 0: pass
                elif tp == 1: lines.append([eA[0], eA[1], nxt]); L.append(nxt); nxt += 1
                elif tp == 'D':
                    lines.append([eA[0], eA[1], nxt]); lines.append([eB[0], eB[1], nxt]); L.append(nxt); nxt += 1
                elif tp == 2:
                    lines.append([eA[0], eA[1], nxt]); L.append(nxt); nxt += 1
                    lines.append([eB[0], eB[1], nxt]); L.append(nxt); nxt += 1
            for _ in range(extra_F): L.append(nxt); nxt += 1
            while len(L) < 2: L.append(nxt); nxt += 1
            lines.append(L)
            mats.append((f"Q_{t0}{t1}{t2}_F={extra_F}", nxt, R, L, lines))

    branch_counts = Counter()
    for name, n_pts, R, L, lines in mats:
        lm = lines_masks_from_lists(lines)
        for trial in range(1000):
            if trial < 250:
                w = [rng.randint(1, 100) for _ in range(n_pts)]
            elif trial < 450:
                w = [rng.randint(30, 80) for _ in range(n_pts)]
                mR = min(w[q] for q in R)
                for u in L: w[u] = rng.randint(1, mR - 1)
                if trial % 2 == 0: w[rng.choice(L)] = rng.randint(mR, 1000)
            elif trial < 650:
                w = [rng.randint(30, 80) for _ in range(n_pts)]
                mR = min(w[q] for q in R)
                for u in L: w[u] = rng.randint(1, mR - 1)
                if len(L) >= 2:
                    for u in rng.sample(L, 2): w[u] = rng.randint(mR, 10000)
            elif trial < 850:
                w = [rng.randint(30, 80) for _ in range(n_pts)]
                mR = min(w[q] for q in R)
                for u in L: w[u] = rng.randint(1, mR - 1)
                if len(L) >= 3:
                    for u in rng.sample(L, 3): w[u] = rng.randint(mR, 10000)
            else:
                w = [rng.choice([1, 2, 3, 5, 10, 100, 1000]) for _ in range(n_pts)]
            tag, cert = construct_L4(n_pts, lm, R, L, w)
            verify_L4_cert(n_pts, lm, w, cert)
            branch_counts[tag] += 1

    total_l4 = sum(branch_counts.values())
    print(f"[Bloque 3] Teorema L4 en {len(mats)} tipos x 1.000 = {total_l4} certificados verificados, 0 fallas:")
    for tag, cnt in sorted(branch_counts.items()):
        print(f"    {tag}: {cnt}")

    # --- BLOQUE 4: Ideales de orden 3D puros explicitos para TODAS las 7 ramas de L4 ---
    # Elegir ejemplos pequenos asimetricos que disparen exactamente cada una de las 7 ramas
    k1_full = (8, [0,1,2,3], [4,5,6,7], [[0,1,2,4],[0,3,5],[1,3,6],[2,3,7],[4,5,6,7]])
    k1_nou0 = (7, [0,1,2,3], [4,5,6],   [[0,1,2],[0,3,4],[1,3,5],[2,3,6],[4,5,6]])
    fano_t  = (7, [0,1,2,3], [4,5,6],   [[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6],[4,5,6]])
    fano_f  = (8, [0,1,2,3], [4,5,6,7], [[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6],[4,5,6,7]])
    q222    = (10,[0,1,2,3], [4,5,6,7,8,9], [[0,1,4],[2,3,5],[0,2,6],[1,3,7],[0,3,8],[1,2,9],[4,5,6,7,8,9]])
    q002    = (6, [0,1,2,3], [4,5],     [[0,3,4],[1,2,5],[4,5]])

    ideal_cases = [
        ("K1-R (con u0)",       k1_full, [4, 3, 2, 5, 3, 4, 1, 3], "K1-R"),
        ("K1-R (sin u0)",       k1_nou0, [4, 3, 2, 3, 3, 1, 2],    "K1-R"),
        ("K1-W2 (con u0)",      k1_full, [4, 3, 2, 5, 4, 3, 4, 2], "K1-W2"),
        ("K1-W2 (sin u0)",      k1_nou0, [4, 3, 2, 3, 2, 3, 2],    "K1-W2"),
        ("Quad-R-H0 (Fano)",    fano_t,  [4, 3, 3, 2, 1, 1, 1],    "Quad-R-H0"),
        ("Quad-R-H1 (Fano)",    fano_t,  [4, 3, 3, 2, 6, 1, 1],    "Quad-R-H1"),
        ("Quad-R-H1free",       fano_f,  [4, 3, 3, 2, 1, 1, 1, 5], "Quad-R-H1free"),
        ("Quad-R-H2opp (Q222)", q222,    [4, 3, 2, 2, 5, 4, 1, 1, 1, 1], "Quad-R-H2opp"),
        ("Quad-R-H2opp (Q002)", q002,    [2, 3, 4, 5, 4, 5],       "Quad-R-H2opp"),
        ("Quad-W2 (Fano)",      fano_t,  [2, 3, 2, 2, 5, 4, 3],    "Quad-W2"),
        ("Quad-W2 (Q222 |H|=3)",q222,    [3, 3, 2, 2, 4, 3, 3, 1, 1, 1], "Quad-W2"),
        ("Quad-W2 (Fano+libre)",fano_f,  [2, 2, 3, 2, 4, 1, 1, 5], "Quad-W2"),
    ]
    seen_branches = set()
    sizes = []
    for label, (n_pts, R, L, lines), w, exp_tag in ideal_cases:
        lm = lines_masks_from_lists(lines)
        tag, cert = construct_L4(n_pts, lm, R, L, w)
        assert tag == exp_tag, f"{label}: esperaba {exp_tag}, salio {tag}"
        verify_L4_cert(n_pts, lm, w, cert)
        Gamma = ideal_from_L4_cert(n_pts, w, cert)
        sz = verify_pure_3d_ideal(Gamma, n_pts, lm, w)
        seen_branches.add(tag)
        sizes.append((label, tag, sz))
    assert seen_branches == set(branch_counts.keys()), f"Ramas cubiertas {seen_branches} != {set(branch_counts.keys())}"
    print(f"[Bloque 4] {len(ideal_cases)} ideales 3D puros explicitos (todas las 7 ramas de L4), 0 fallas:")
    for label, tag, sz in sizes:
        print(f"    {label:22s} [{tag:13s}]: |Gamma| = {sz}")

    print("=== TODOS LOS CONTROLES APROBADOS: 0 FALLAS ===")


if __name__ == "__main__":
    main()
