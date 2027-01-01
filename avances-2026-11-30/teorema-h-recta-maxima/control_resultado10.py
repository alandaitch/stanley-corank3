#!/usr/bin/env python3
"""Control independiente de RESULTADO_10.md:
1. Lema C-Sep+ (programacion dinamica exacta sobre los 6 incisos) y cotas
   exhaustivas de filas f_2^(2), f_2^(3) y suma de huecos en HA3-6b (J = 5).
2. Lema F-Gen y Teoremas HA3-5b, HA3-6a y HA3-6b sobre restricciones reales de
   AG(2,7) y PG(2,7), espacios lineales explicitos de frontera, y 100.000
   tableros adversarios consistentes con el Lema G (s = 1..4) y Lema G_F.
3. Corolario W-U1d: ideales de orden 3D puros explicitos (cierre de orden,
   pureza de grado a(N) - 3 y serie de Hilbert exacta h(N(a_p)^*)) sobre
   restricciones reales con rectas <= 7 cubriendo HA3-5b, HA3-6a, HA3-6b y W-U.
4. Teorema W-U-DG: verificacion exacta de (OD-0) y (E3) en 7 <= q <= 100,
   q + 4 <= m <= 2q - 1, 2 <= r_D <= q - 3, y 1.000 restricciones reales de
   PG(2,7) y PG(2,11) con m = 2q - 1 faltantes (mas casos dirigidos a DG).
"""
import itertools
import math
import random
from collections import Counter
from math import comb


# ---------------- Geometria PG(2,q) y AG(2,q) ----------------
def make_pg2q(q):
    pts = (
        [(1, x, y) for x in range(q) for y in range(q)]
        + [(0, 1, y) for y in range(q)]
        + [(0, 0, 1)]
    )
    lines = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a, b, c) == (0, 0, 0):
                    continue
                for v in (a, b, c):
                    if v != 0:
                        inv = pow(v, -1, q)
                        key = ((a * inv) % q, (b * inv) % q, (c * inv) % q)
                        break
                if key in seen:
                    continue
                seen.add(key)
                lines.append(
                    tuple(
                        i
                        for i, (x, y, z) in enumerate(pts)
                        if (a * x + b * y + c * z) % q == 0
                    )
                )
    return len(pts), lines


def make_ag2q(q):
    _, lines_pg = make_pg2q(q)
    aff_pts = set(range(q * q))
    aff_lines = []
    for L in lines_pg:
        inter = tuple(x for x in L if x in aff_pts)
        if len(inter) >= 2:
            aff_lines.append(inter)
    return q * q, aff_lines


def extract_matroid(S_set, all_lines, p):
    inc = []
    ext = []
    for L in all_lines:
        inter = [x for x in L if x in S_set]
        if p in inter:
            if len(inter) >= 2:
                inc.append(len(inter) - 1)
        else:
            if len(inter) >= 2:
                ext.append(len(inter))
    inc.sort(reverse=True)
    ext.sort(reverse=True)
    return inc, ext


# ---------------- Algoritmo D (tablero perforado) ----------------
def run_alg_D_board(g1, k, Z, nu_list, e):
    """Corre Algoritmo D original sobre tablero perforado (g1, k, Z, nu[1..J], e)."""
    rows = [k] * g1 + [x for x in range(k - 1, 0, -1) if x not in Z]
    rows.sort(reverse=True)
    area = sum(rows)
    if area != 2 * nu_list[0] + sum(nu_list[1:]) + e:
        return False, dict(reason="area_mismatch"), []

    dem = list(nu_list)
    chains = []
    W_total = 0
    rnd = 0
    W1 = 0
    W_reg_after1 = 0
    r_k_after1 = 0
    T3 = 0
    T2 = 0
    q_M = 0
    x1_phase2 = None
    entered_p1 = False
    p_after1 = 0
    f0_2 = None

    while dem and dem[0] > 0:
        rnd += 1
        p_act = len(dem)
        if len(rows) < p_act + 1:
            return False, dict(reason="len_rows", rnd=rnd, p_act=p_act), []
        offers = rows[: p_act + 1]
        if rnd == 2:
            f0_2 = offers[0]
        q = 0
        for i in range(p_act):
            if dem[i] >= offers[i + 1]:
                q = i + 1
            else:
                break
        if q >= 1:
            rows = rows[q + 1 :]
            w_reg = offers[0] - offers[1]
            W_total += w_reg
            if rnd >= 2 and not entered_p1:
                W_reg_after1 += w_reg
        ex_vals = ([dem[0]] if q == 0 else []) + [dem[i] for i in range(q, p_act)]
        ex_w = 0
        for v in sorted(ex_vals):
            pos = -1
            for idx in range(len(rows) - 1, -1, -1):
                if rows[idx] >= v:
                    pos = idx
                    break
            if pos == -1:
                return False, dict(reason="no_exit", rnd=rnd), []
            rval = rows.pop(pos)
            ex_w += rval - v
        W_total += ex_w
        if rnd == 1:
            W1 = ex_w
            r_k_after1 = sum(1 for r in rows if r == k)
        ch = [offers[i + 1] for i in range(q)] + [dem[i] for i in range(q, p_act)]
        for i in range(len(ch) - 1):
            if ch[i] < ch[i + 1]:
                return False, dict(reason="non_mono_chain", rnd=rnd), []
        chains.append(ch)
        new_dem = [dem[i] - offers[i + 1] for i in range(q)]
        while new_dem and new_dem[-1] == 0:
            new_dem.pop()
        for i in range(len(new_dem) - 1):
            if new_dem[i] <= new_dem[i + 1]:
                return False, dict(reason="non_strict_dec", rnd=rnd), []

        if rnd == 1:
            p_after1 = len(new_dem)
            if p_after1 <= 1:
                entered_p1 = True
                x1_phase2 = rows[0] if rows else 0
        elif not entered_p1:
            if len(new_dem) <= 1:
                entered_p1 = True
                q_M = q
                x1_phase2 = rows[0] if rows else 0
            else:
                if q == 3:
                    T3 += 1
                elif q == 2:
                    T2 += 1

        dem = new_dem

    return (
        True,
        dict(
            W_total=W_total,
            W1=W1,
            W_reg_after1=W_reg_after1,
            r_k_after1=r_k_after1,
            p_after1=p_after1,
            T3=T3,
            T2=T2,
            q_M=q_M,
            f0_2=f0_2,
            x1_phase2=x1_phase2,
            k=k,
            e=e,
        ),
        chains,
    )


def verify_chains_C1_C2_board(chains, g1, k, Z, nu_list):
    """Verificador independiente de (C1)+(C2)."""
    J = len(nu_list)
    for i in range(1, J + 1):
        s = sum(ch[i - 1] for ch in chains if len(ch) >= i)
        if s != nu_list[i - 1]:
            return False
    req = []
    for ch in chains:
        if not ch:
            continue
        for j in range(len(ch) - 1):
            if ch[j] < ch[j + 1]:
                return False
        req.append(ch[0])
        req.extend(ch)
    rows = sorted([k] * g1 + [x for x in range(k - 1, 0, -1) if x not in Z], reverse=True)
    req.sort(reverse=True)
    if len(req) > len(rows):
        return False
    for r, av in zip(req, rows):
        if av < r:
            return False
    return True


def board_from_rays_ext(g1, rays, ext_sizes):
    k = sum(rays)
    g2 = rays[0]
    h = g2 - 1
    Z = {sum(max(0, r - c) for r in rays) for c in range(1, h + 1)}
    J = max(ext_sizes) - 2 if ext_sizes else 0
    e = len(ext_sizes)
    nu = [sum(max(0, sz - 1 - i) for sz in ext_sizes) for i in range(1, J + 1)]
    return k, Z, nu, e


# ---------------- Ideales de orden 3D puros explicitos ----------------
def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def h_rank2_by_classes(class_weights):
    m = sum(class_weights)
    L = []
    acc = 0
    for w in class_weights[:-1]:
        acc += w
        L.append(acc)
    deg_cnt = [0] * (m - 1)
    r = 0
    for x in range(L[-1]):
        while x >= L[r]:
            r += 1
        for y in range(m - L[r]):
            deg_cnt[x + y] += 1
    return deg_cnt


def h_simple_rank3(m, line_sizes):
    h = [0] * (m - 2)
    for s in range(3, m + 1):
        cs = comb(m, s) - sum(comb(sz, s) for sz in line_sizes if sz >= s)
        if cs == 0:
            continue
        k = s - 3
        for d in range(k + 1):
            sign = -1 if ((k - d) % 2 == 1) else 1
            h[d] += cs * sign * comb(k, d)
    h_rev = list(reversed(h))
    while len(h_rev) > 1 and h_rev[-1] == 0:
        h_rev.pop()
    return h_rev


def h_weighted_one_point(m_rest, lines_rest_sizes, rays_of_p, a_p):
    part1 = poly_mul(h_rank2_by_classes(rays_of_p), [1] * a_p)
    if len(lines_rest_sizes) == 1 and lines_rest_sizes[0] == m_rest:
        part2 = []
    else:
        part2 = [0] * a_p + h_simple_rank3(m_rest, lines_rest_sizes)
    return poly_add(part1, part2)


def build_ideal_from_D_chains(g1, rays, chains, a_p):
    """Construye ideal 3D explicito por Teorema MT (C27 §4)."""
    k = sum(rays)
    g2 = rays[0]
    h = g2 - 1
    Z = sorted(sum(max(0, r - c) for r in rays) for c in range(1, h + 1))
    m_tot = a_p + g1 + k
    for ch in chains:
        for i in range(len(ch) - 1):
            if ch[i] < k:
                assert ch[i] > ch[i + 1], f"cadena con repetido < k: {ch}"

    items = [("p", a_p + sum(1 for z in Z if z >= 1))]
    for idx, ch in enumerate(chains):
        if ch and ch[0] >= 1:
            items.append(("c", idx, 1 + sum(1 for v in ch if v >= 1)))
    cur_sum = sum(it[-1] for it in items)
    M1 = m_tot - 1
    assert cur_sum <= M1
    items.extend([("a", 1)] * (M1 - cur_sum))

    pisos = []
    for s in range(1, k + 1):
        pisos.append([it[-1] for it in items])
        if s == k:
            break
        nxt = []
        for it in items:
            if it[0] == "p":
                w = it[1]
                if s in Z:
                    nxt.append(("p", w - 1))
                    nxt.append(("a", 1))
                else:
                    nxt.append(("p", w))
            elif it[0] == "c":
                _, idx, w = it
                ch = chains[idx]
                if ch[0] == s:
                    assert w == 2
                    nxt.append(("a", 1))
                    nxt.append(("a", 1))
                elif s in ch:
                    nxt.append(("c", idx, w - 1))
                    nxt.append(("a", 1))
                else:
                    nxt.append(("c", idx, w))
            else:
                nxt.append(it)
        pos_a = -1
        for i in range(len(nxt) - 1, -1, -1):
            if nxt[i][0] == "a":
                pos_a = i
                break
        assert pos_a != -1
        nxt.pop(pos_a)
        items = nxt

    gamma = set()
    for s, pi in enumerate(pisos, start=1):
        x = s - 1
        M_s = sum(pi)
        assert M_s == m_tot - s
        L = []
        acc = 0
        for w in pi[:-1]:
            acc += w
            L.append(acc)
        r = 0
        for y in range(L[-1]):
            while y >= L[r]:
                r += 1
            for z in range(M_s - L[r]):
                gamma.add((x, y, z))
    return gamma


def build_ideal_W1_from_Dprime(m_rest, inc_rest, ext_rest, a_p):
    """Construye ideal 3D explicito via Teorema W1 + D' en N\\p (R8 §2)."""
    K_prime = max([inc_rest[0]] + ext_rest)
    k_prime = m_rest - K_prime
    all_sec = [sz for sz in inc_rest if sz >= 2] + [sz for sz in ext_rest if sz >= 2]
    all_sec.remove(K_prime)
    k_b, Z_b, nu_b, e_b = board_from_rays_ext(K_prime, [1] * k_prime, all_sec)
    ok, _, chains_p = run_alg_D_board(K_prime, k_b, Z_b, nu_b, e_b)
    assert ok

    items = []
    for idx, ch in enumerate(chains_p):
        if ch and ch[0] >= 1:
            items.append(("c", idx, 1 + sum(1 for v in ch if v >= 1)))
    cur_sum = sum(it[-1] for it in items)
    items.extend([("a", 1)] * (m_rest - 1 - cur_sum))

    pisos = []
    for s in range(1, k_prime + 1):
        pisos.append([it[-1] for it in items])
        if s == k_prime:
            break
        nxt = []
        for it in items:
            if it[0] == "c":
                _, idx, w = it
                ch = chains_p[idx]
                if ch[0] == s:
                    nxt.append(("a", 1))
                    nxt.append(("a", 1))
                elif s in ch:
                    nxt.append(("c", idx, w - 1))
                    nxt.append(("a", 1))
                else:
                    nxt.append(("c", idx, w))
            else:
                nxt.append(it)
        for i in range(len(nxt) - 1, -1, -1):
            if nxt[i][0] == "a":
                nxt.pop(i)
                break
        items = nxt

    gamma_p = set()
    for s, pi in enumerate(pisos, start=1):
        x = s - 1
        M_s = sum(pi)
        l_vals = []
        acc = 0
        for w in pi[:-1]:
            acc += w
            l_vals.append(acc)
        for y in range(M_s - l_vals[0]):
            hz = 0
            for lj in l_vals:
                if y < M_s - lj:
                    hz = lj
            for z in range(hz):
                gamma_p.add((x, y, z))

    ord_rays = list(inc_rest[1:]) + [inc_rest[0]]
    L = []
    acc = 0
    for w in ord_rays[:-1]:
        acc += w
        L.append(acc)
    E_p = set()
    r = 0
    for x in range(L[-1]):
        while x >= L[r]:
            r += 1
        for y in range(m_rest - L[r]):
            E_p.add((x, y))

    # Pegado W1: Gamma = (E_p x [0, a_p)) U (gamma_p + (0, 0, a_p))
    gamma = set()
    for x, y in E_p:
        for z in range(a_p):
            gamma.add((x, y, z))
    for x, y, z in gamma_p:
        assert (x, y) in E_p, f"Wall_z fallo en ({x}, {y})"
        gamma.add((x, y, z + a_p))
    return gamma


def verify_3d_pure_ideal(gamma, target_h, expected_deg):
    for x, y, z in gamma:
        if x > 0 and (x - 1, y, z) not in gamma:
            return False, f"no cerrado en x: {(x, y, z)}"
        if y > 0 and (x, y - 1, z) not in gamma:
            return False, f"no cerrado en y: {(x, y, z)}"
        if z > 0 and (x, y, z - 1) not in gamma:
            return False, f"no cerrado en z: {(x, y, z)}"
    for x, y, z in gamma:
        if (
            (x + 1, y, z) not in gamma
            and (x, y + 1, z) not in gamma
            and (x, y, z + 1) not in gamma
        ):
            if x + y + z != expected_deg:
                return False, f"maximal de grado {x + y + z} != {expected_deg}: {(x, y, z)}"
    h_obs = [0] * (expected_deg + 1)
    for x, y, z in gamma:
        h_obs[x + y + z] += 1
    while len(h_obs) > 1 and h_obs[-1] == 0:
        h_obs.pop()
    if h_obs != target_h:
        return False, f"H mismatch: {h_obs} != {target_h}"
    return True, "ok"


# ---------------- Criterios WU y DG ----------------
def check_WU(g1, rays, ext_sizes):
    g2 = rays[0]
    k = sum(rays)
    K_prime = max(g1, ext_sizes[0])
    nu = [0] + [sum(max(0, sz - 1 - i) for sz in ext_sizes) for i in range(1, g2)]
    for i in range(1, g2 - 1):
        t_ip2 = sum(1 for r in rays if r >= i + 2)
        cond1 = nu[i] >= (i + 1) * (t_ip2 - 1) + (K_prime - g1)
        cond2 = nu[i] >= k
        if not (cond1 or cond2):
            return False, i
    return True, None


def check_DG_exact(g1, rays, ext_sizes):
    """Verifica (N1), (OD-0) y (E3) del Teorema DG (R5 §1) exactamente."""
    k, Z, nu, e = board_from_rays_ext(g1, rays, ext_sizes)
    h = len(Z)
    J = len(nu)
    if k < h + J + 1:
        return False, "N1", 0, 0
    Z_sorted = sorted(Z)
    # L_max(Z, J) y h_low(Z, J)
    non_holes = [x for x in range(1, k) if x not in Z]
    L0 = non_holes[J - 1] if len(non_holes) >= J else k
    h0 = sum(1 for z in Z_sorted if z < L0)
    # c_0(s)
    c0 = [0] * (J + 1)
    for s in range(1, J + 1):
        best = 0
        for a in range(len(Z_sorted)):
            for b in range(a, len(Z_sorted)):
                cnt = b - a + 1
                span = Z_sorted[b] - Z_sorted[a] + 1
                if span - cnt <= s - 1 and cnt > best:
                    best = cnt
        c0[s] = best
    # kappa_0
    ind_k = 1 if (g1 >= 2 and nu[0] >= k) else 0
    val_k = max(0, nu[0] - 1 - k * ind_k)
    kappa0 = min(k // 2, math.isqrt(val_k))
    # (OD-0)
    min_od0 = 10**9
    for p_lvl in range(1, J + 1):
        rhs = (
            kappa0
            + comb(J, 2)
            - comb(p_lvl, 2)
            - p_lvl
            + (h - h0)
            + p_lvl * h0
            + sum(c0[1 : J - p_lvl + 1])
        )
        min_od0 = min(min_od0, e - rhs)
    if min_od0 <= 0:
        return False, "OD-0", min_od0, 0
    # q_1 con (HM) (g1 >= J + 1) o sin (HM)
    rows1 = sorted([k] * g1 + [x for x in range(k - 1, 0, -1) if x not in Z], reverse=True)
    offers1 = rows1[: J + 1]
    q1 = 0
    for i in range(J):
        if nu[i] >= offers1[i + 1]:
            q1 = i + 1
        else:
            break
    # (E3) para 2 <= i <= q1
    min_e3 = 10**9
    for i in range(2, q1 + 1):
        f_i = offers1[i]
        d_i = nu[i - 2] - nu[i - 1]
        d_eff = d_i - (1 if i >= g1 else 0)
        rem = nu[i - 1] - f_i - 1
        c_star = 0
        while (c_star + 1) + (i + 1) * comb(c_star + 1, 2) <= rem:
            c_star += 1
        rhs_e3 = 1 + c_star + h + J - i
        min_e3 = min(min_e3, d_eff - rhs_e3)
    if min_e3 < 0:
        return False, "E3", min_od0, min_e3
    return True, "DG", min_od0, min_e3


# ---------------- Bloque 1: Lema C-Sep+ (DP exacta) + cotas de filas ----------------
def dp_c_sep_plus():
    """Calcula el maximo exacto de W(V) en un bloque (y varios bloques) con agujeros
    no consecutivos y k - 1 not in Z mediante programacion dinamica exacta."""

    def solve_exact(mode, max_len=20):
        # Estado en posicion l = 1..max_len:
        #   mode '1': |V| <= 3, a(l) <= 3
        #   mode '2': |V| <= 4, a(l) <= 2, a lo sumo una pos con a(l) == 2
        #   mode '3': V = V1 U {v*}, |V1| <= 3 con dist >= 2 entre elem de V1
        #   mode '4': |V| <= 4, a(l) <= 3
        #   mode '5a': V = V1 U {va, vb}, |V1| <= 2 con dist >= 2
        #   mode '5b': V = V1 U {va, vb}, |V1| <= 2 con dist >= 2 y va != vb
        #   mode '6': V = {1} U V', 1 not in Z, |V'| <= 3, a(l) <= 3
        # Estado: (Q, prev_hole, aux...) -> max W acumulado
        # En la ultima posicion l = max_len forzamos hole = 0 (k - 1 not in Z).
        if mode == "1":
            states = {(0, 0, 0): 0}  # (Q, prev_hole, used)
        elif mode == "2":
            states = {(0, 0, 0, 0): 0}  # (Q, prev_hole, used, used_dup)
        elif mode == "3":
            states = {(0, 0, 0, 0, 0): 0}  # (Q, prev_hole, u1, prev_v1, u_star)
        elif mode == "4":
            states = {(0, 0, 0): 0}
        elif mode in ("5a", "5b"):
            states = {(0, 0, 0, 0, 0): 0}  # (Q, prev_hole, u1, prev_v1, u_ab)
        elif mode == "6":
            states = {(0, 0, 0): 0}  # (Q, prev_hole, used_Vprime)

        for pos in range(1, max_len + 1):
            nxt = {}
            is_last = pos == max_len
            for st, w in states.items():
                prev_hole = st[1]
                hole_opts = [0] if (is_last or prev_hole == 1 or (mode == "6" and pos == 1)) else [0, 1]
                for h_bit in hole_opts:
                    s_free = 1 - h_bit
                    if mode == "1":
                        Q, _, used = st
                        for add in range(min(3, 3 - used) + 1):
                            nQ = max(0, Q + add - s_free)
                            ns = (nQ, h_bit, used + add)
                            nw = w + nQ
                            if nw > nxt.get(ns, -1):
                                nxt[ns] = nw
                    elif mode == "2":
                        Q, _, used, udup = st
                        for add in range(min(2, 4 - used) + 1):
                            if add == 2 and udup == 1:
                                continue
                            nQ = max(0, Q + add - s_free)
                            ns = (nQ, h_bit, used + add, udup + (1 if add == 2 else 0))
                            nw = w + nQ
                            if nw > nxt.get(ns, -1):
                                nxt[ns] = nw
                    elif mode == "3":
                        Q, _, u1, pv1, ust = st
                        v1_opts = [0] if (pv1 == 1 or u1 == 3) else [0, 1]
                        st_opts = [0] if ust == 1 else [0, 1]
                        for a1 in v1_opts:
                            for ast in st_opts:
                                nQ = max(0, Q + a1 + ast - s_free)
                                ns = (nQ, h_bit, u1 + a1, a1, ust + ast)
                                nw = w + nQ
                                if nw > nxt.get(ns, -1):
                                    nxt[ns] = nw
                    elif mode == "4":
                        Q, _, used = st
                        for add in range(min(3, 4 - used) + 1):
                            nQ = max(0, Q + add - s_free)
                            ns = (nQ, h_bit, used + add)
                            nw = w + nQ
                            if nw > nxt.get(ns, -1):
                                nxt[ns] = nw
                    elif mode in ("5a", "5b"):
                        Q, _, u1, pv1, uab = st
                        v1_opts = [0] if (pv1 == 1 or u1 == 2) else [0, 1]
                        ab_max = 1 if mode == "5b" else 2
                        for a1 in v1_opts:
                            for aab in range(min(ab_max, 2 - uab) + 1):
                                nQ = max(0, Q + a1 + aab - s_free)
                                ns = (nQ, h_bit, u1 + a1, a1, uab + aab)
                                nw = w + nQ
                                if nw > nxt.get(ns, -1):
                                    nxt[ns] = nw
                    elif mode == "6":
                        Q, _, used_vp = st
                        base = 1 if pos == 1 else 0
                        for add in range(min(3 - base, 3 - used_vp) + 1):
                            nQ = max(0, Q + base + add - s_free)
                            ns = (nQ, h_bit, used_vp + add)
                            nw = w + nQ
                            if nw > nxt.get(ns, -1):
                                nxt[ns] = nw
            states = nxt
        return max(states.values())

    res = {
        "c1": solve_exact("1"),
        "c2": solve_exact("2"),
        "c3": solve_exact("3"),
        "c4": solve_exact("4"),
        "c5a": solve_exact("5a"),
        "c5b": solve_exact("5b"),
        "c6": solve_exact("6"),
    }
    assert res == dict(c1=9, c2=13, c3=10, c4=15, c5a=14, c5b=13, c6=11), f"C-Sep+ mismatch: {res}"
    return res


def check_round2_round3_bounds_exhaustive():
    """Control exhaustivo de las cotas de filas de HA3-6b (J = 5, m = 2, h = 5, z_1 <= k - 6)."""
    k = 17
    # Todos los conjuntos Z de 5 agujeros en [2, k - 6] = [2, 11] sin adyacentes
    valid_Z = []
    for Z in itertools.combinations(range(2, k - 5), 5):
        if all(Z[i + 1] - Z[i] >= 2 for i in range(4)):
            valid_Z.append(set(Z))
    assert len(valid_Z) > 0

    min_f2_2 = 10**9
    max_gap_2 = -1
    min_f2_3 = 10**9
    max_sum_gap_23 = -1
    checked = 0

    for Z in valid_Z:
        base_stair = [x for x in range(k - 1, 0, -1) if x not in Z]
        for u in (0, 1, 2):
            r_k = u
            # Elegir u filas usadas en base_stair (las mas altas o cualesquiera: probamos top-8 + extremos)
            for U1 in itertools.combinations(base_stair, u):
                U1_set = set(U1)
                rows2 = [k] * r_k + [x for x in base_stair if x not in U1_set]
                f0_2, f1_2, f2_2 = rows2[0], rows2[1], rows2[2]
                min_f2_2 = min(min_f2_2, f2_2)
                max_gap_2 = max(max_gap_2, f1_2 - f2_2)
                # Rama q2 = 3: retira 4 filas top, sin v_ex3
                rows3_q3 = rows2[4:]
                f1_3, f2_3 = rows3_q3[1], rows3_q3[2]
                min_f2_3 = min(min_f2_3, f2_3)
                max_sum_gap_23 = max(max_sum_gap_23, (f1_2 - f2_2) + (f1_3 - f2_3))
                checked += 1
                # Rama q2 = 2: retira 3 filas top, y v_ex3 usa 1 fila libre cualquiera restante
                rows3_base = rows2[3:]
                for idx_ex in range(len(rows3_base)):
                    rows3_q2 = rows3_base[:idx_ex] + rows3_base[idx_ex + 1 :]
                    f1_3, f2_3 = rows3_q2[1], rows3_q2[2]
                    min_f2_3 = min(min_f2_3, f2_3)
                    max_sum_gap_23 = max(max_sum_gap_23, (f1_2 - f2_2) + (f1_3 - f2_3))
                    checked += 1

    assert min_f2_2 == k - 3, f"min_f2_2={min_f2_2}"
    assert max_gap_2 == 3, f"max_gap_2={max_gap_2}"
    assert min_f2_3 == k - 9, f"min_f2_3={min_f2_3}"
    assert max_sum_gap_23 <= 9, f"max_sum_gap_23={max_sum_gap_23}"
    return checked, min_f2_2, max_gap_2, min_f2_3, max_sum_gap_23


# ---------------- Espacio lineal explicito para HA3-5b (sin HM, WU falla en i=3) ----------------
def build_linear_space_ha35b(rng, g1=5, rays_spec=None, n4_extra=0, n3_extra=20):
    """Construye una matroide simple de rango 3 real con g1=g2=g3=5, J=5 (|F_max|=7)
    donde (WU) falla en i = 3 (o i = 2) y nu_3 < k <= nu_2."""
    if rays_spec is None:
        rays_spec = [5, 5, 1, 1, 1, 1]  # k = 14, d - 1 = 6, z_1 = 8 = k - 6
    pts_L0 = list(range(1, g1 + 1))
    ray_pts = []
    cur = g1 + 1
    for rsz in rays_spec:
        ray_pts.append(list(range(cur, cur + rsz)))
        cur += rsz
    m_rest = cur - 1
    F_max = [pts_L0[0]] + [rp[0] for rp in ray_pts[:6]]
    assert len(F_max) == 7

    covered = set()

    def add_line(L):
        for a, b in itertools.combinations(L, 2):
            pr = (a, b) if a < b else (b, a)
            assert pr not in covered
            covered.add(pr)

    add_line([0] + pts_L0)
    for rp in ray_pts:
        add_line([0] + rp)
    add_line(F_max)

    ext_lines = [F_max]
    # Empaquetar rectas externas de tamano 4 (aportan 1 a nu_2, 0 a nu_3 -> nu_3^{rest} = 0!)
    if n4_extra > 0:
        cand4 = []
        r_idx = list(range(len(ray_pts)))
        for _ in range(4000):
            if len(ext_lines) - 1 >= n4_extra:
                break
            use_L0 = rng.random() < 0.65
            if use_L0:
                a = rng.choice(pts_L0[1:])
                rs = rng.sample(r_idx, 3)
                quad = [a] + [rng.choice(ray_pts[r]) for r in rs]
            else:
                rs = rng.sample(r_idx, 4)
                quad = [rng.choice(ray_pts[r]) for r in rs]
            pairs = [tuple(sorted(pr)) for pr in itertools.combinations(quad, 2)]
            if all(pr not in covered for pr in pairs):
                add_line(quad)
                ext_lines.append(quad)
    # Empaquetar rectas externas de tamano 3 (aportan 1 a nu_1, 0 a nu_2, nu_3)
    if n3_extra > 0:
        r_idx = list(range(len(ray_pts)))
        for _ in range(3000):
            if sum(1 for L in ext_lines if len(L) == 3) >= n3_extra:
                break
            a = rng.choice(pts_L0[1:])
            r1, r2 = rng.sample(r_idx, 2)
            tri = [a, rng.choice(ray_pts[r1]), rng.choice(ray_pts[r2])]
            pairs = [tuple(sorted(pr)) for pr in itertools.combinations(tri, 2)]
            if all(pr not in covered for pr in pairs):
                add_line(tri)
                ext_lines.append(tri)
    # Completar pares con rectas de 2 puntos
    for a, b in itertools.combinations(range(1, m_rest + 1), 2):
        if (a, b) not in covered:
            covered.add((a, b))
            ext_lines.append([a, b])

    ext_sizes = sorted([len(L) for L in ext_lines], reverse=True)
    return m_rest, [g1] + rays_spec, ext_sizes


# ---------------- Programa principal ----------------
def main():
    rng = random.Random(20261202)
    print("=== CONTROL RESULTADO_10.md ===")

    # --- BLOQUE 1: Lema C-Sep+ (DP exacta) + cotas de filas ---
    csep = dp_c_sep_plus()
    chk_rows, min_f22, max_g2, min_f23, max_g23 = check_round2_round3_bounds_exhaustive()
    print(
        f"[OK] Bloque 1: Lema C-Sep+ DP exacta = {csep}; "
        f"cotas exhaustivas HA3-6b (J=5, k=17, {chk_rows} estados): "
        f"min f2^(2)={min_f22} (=k-3), max(f1-f2)={max_g2}, "
        f"min f2^(3)={min_f23} (=k-9), max sum23={max_g23} (<=9). 0 fallas."
    )

    # --- BLOQUE 2: Reales (AG(2,7), PG(2,7), espacios lineales) + 100.000 adversarios ---
    n_ag7, lines_ag7 = make_ag2q(7)
    n_pg7, lines_pg7 = make_pg2q(7)
    real_counts = Counter()
    fgen_checked = 0
    fgen_min_margin = 10**9

    # 2a) Restricciones reales de AG(2,7) y PG(2,7) con rectas <= 7
    ag7_ideals_cand = {}
    for label, n_pts, lines in [("AG7", n_ag7, lines_ag7), ("PG7", n_pg7, lines_pg7)]:
        trials = 10000 if label == "AG7" else 4000
        for _ in range(trials):
            if label == "PG7":
                # Quitar >=1 punto de cada recta grande: elegir un subconjunto con todas las rectas <= 7
                # Metodo rapido: quitar una recta completa (~AG7) o un arco bloqueante pequeno + subconjunto
                sz = rng.randint(24, 46)
                S = set(rng.sample(range(n_pts), sz))
            else:
                sz = rng.randint(20, 48)
                S = set(rng.sample(range(n_pts), sz))
            p = rng.choice(tuple(S))
            inc, ext = extract_matroid(S, lines, p)
            if len(inc) < 3 or not ext:
                continue
            max_line = max(inc[0] + 1, ext[0])
            if max_line > 7:
                continue
            g1, g2, g3 = inc[0], inc[1], inc[2]
            J = ext[0] - 2
            if g3 <= 4 or (g3 == 5 and g1 == 5 and J <= 4):
                continue
            rays = inc[1:]
            k, Z, nu, e = board_from_rays_ext(g1, rays, ext)
            wu_ok, fail_i = check_WU(g1, rays, ext)

            branch = None
            if g1 == 5 and g2 == 5 and g3 == 5 and J == 5:
                if wu_ok:
                    branch = "HA3-5b_WU"
                elif fail_i == 1:
                    assert nu[0] < k
                    branch = "HA3-5b_i1"
                elif fail_i == 2:
                    assert nu[1] < k
                    ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                    assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                    branch = "HA3-5b_i2"
                else:
                    assert fail_i == 3 and nu[2] < k <= nu[1]
                    ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                    assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                    branch = "HA3-5b_i3"
            elif g1 == 6 and g3 in (5, 6) and J <= 5:
                if len(nu) >= 2 and nu[1] < k:
                    branch = "HA_nu2"
                elif wu_ok:
                    branch = "WU_g1=6"
                    if "WU" not in ag7_ideals_cand and label == "AG7" and len(S) <= 34:
                        ag7_ideals_cand["WU"] = (len(S) - 1, inc, ext)
                elif len(nu) < 3 or nu[2] < k:
                    assert len(nu) >= 2 and nu[1] >= k
                    ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                    assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                    branch = f"HA3-6a_g2={g2}"
                    if branch not in ag7_ideals_cand and label == "AG7" and len(S) <= 32:
                        ag7_ideals_cand[branch] = (len(S) - 1, inc, ext, ch)
                else:
                    assert g2 == 6 and g3 == 6 and (len(nu) < 4 or nu[3] < k)
                    ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                    assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                    if st["p_after1"] >= 2 and st["r_k_after1"] <= 2 and st["q_M"] >= 1:
                        lhs = st["W_reg_after1"] + st["x1_phase2"]
                        rhs = k - 3 * st["T3"] - 2 * st["T2"] - st["q_M"]
                        assert lhs <= rhs
                        fgen_checked += 1
                        fgen_min_margin = min(fgen_min_margin, rhs - lhs)
                    branch = f"HA3-6b_J={J}"
                    if "HA3-6b" not in ag7_ideals_cand and label == "AG7" and len(S) <= 36:
                        ag7_ideals_cand["HA3-6b"] = (len(S) - 1, inc, ext, ch)
            if branch:
                real_counts[branch] += 1

    # 2b) Restricciones dirigidas en AG(2,7) para poblar HA3-6a (g2=5, 6), HA3-6b y HA3-5b
    # En AG(2,7): p = 0, hay 8 rectas por p (cada una de 7 pts -> 6 pts fuera de p).
    p0 = 0
    lines_thru_0 = [list(L) for L in lines_ag7 if p0 in L]
    rays_0 = [[x for x in L if x != p0] for L in lines_thru_0]
    assert len(rays_0) == 8 and all(len(r) == 6 for r in rays_0)

    for target_g1, target_g2, target_g3, extra_pts in [
        (6, 5, 5, 4),
        (6, 5, 5, 8),
        (6, 6, 5, 6),
        (6, 6, 6, 4),
        (6, 6, 6, 8),
        (6, 6, 6, 12),
        (6, 6, 6, 16),
    ]:
        for _ in range(300):
            S = {p0}
            S.update(rays_0[0][:target_g1])
            S.update(rays_0[1][:target_g2])
            S.update(rays_0[2][:target_g3])
            pool = [x for r in rays_0[3:] for x in r]
            S.update(rng.sample(pool, min(extra_pts, len(pool))))
            inc, ext = extract_matroid(S, lines_ag7, p0)
            if len(inc) < 3 or not ext:
                continue
            g1, g2, g3 = inc[0], inc[1], inc[2]
            if not (g1 == 6 and g3 in (5, 6)):
                continue
            rays = inc[1:]
            k, Z, nu, e = board_from_rays_ext(g1, rays, ext)
            J = len(nu)
            if J > 5 or (len(nu) >= 2 and nu[1] < k):
                continue
            wu_ok, _ = check_WU(g1, rays, ext)
            if wu_ok:
                real_counts["WU_g1=6"] += 1
                if "WU" not in ag7_ideals_cand and len(S) <= 30:
                    ag7_ideals_cand["WU"] = (len(S) - 1, inc, ext)
            elif len(nu) < 3 or nu[2] < k:
                ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                key = f"HA3-6a_g2={g2}"
                real_counts[key] += 1
                if key not in ag7_ideals_cand and len(S) <= 30:
                    ag7_ideals_cand[key] = (len(S) - 1, inc, ext, ch)
            else:
                assert g2 == 6 and g3 == 6 and (len(nu) < 4 or nu[3] < k)
                ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
                assert ok and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                if st["p_after1"] >= 2 and st["r_k_after1"] <= 2 and st["q_M"] >= 1:
                    lhs = st["W_reg_after1"] + st["x1_phase2"]
                    rhs = k - 3 * st["T3"] - 2 * st["T2"] - st["q_M"]
                    assert lhs <= rhs
                    fgen_checked += 1
                    fgen_min_margin = min(fgen_min_margin, rhs - lhs)
                real_counts[f"HA3-6b_J={J}"] += 1
                if "HA3-6b" not in ag7_ideals_cand and len(S) <= 34:
                    ag7_ideals_cand["HA3-6b"] = (len(S) - 1, inc, ext, ch)

    # 2c) Espacios lineales reales para HA3-5b con (WU) fallando en i = 2 y en i = 3
    for rays_spec, n4_ex, n3_ex in [
        ([5, 5, 1, 1, 1, 1], 0, 20),
        ([5, 5, 1, 1, 1, 1], 14, 15),
        ([5, 5, 2, 1, 1, 1], 18, 15),
        ([5, 5, 3, 2, 1, 1], 22, 15),
    ]:
        for _ in range(15):
            m_rest, inc, ext = build_linear_space_ha35b(rng, 5, rays_spec, n4_ex, n3_ex)
            rays = inc[1:]
            k, Z, nu, e = board_from_rays_ext(5, rays, ext)
            wu_ok, fail_i = check_WU(5, rays, ext)
            if not wu_ok and fail_i == 3 and nu[1] >= k:
                assert nu[2] <= k - 9
                ok, st, ch = run_alg_D_board(5, k, Z, nu, e)
                assert ok and verify_chains_C1_C2_board(ch, 5, k, Z, nu)
                real_counts["HA3-5b_i3"] += 1
                if "HA3-5b_i3" not in ag7_ideals_cand and m_rest <= 24:
                    ag7_ideals_cand["HA3-5b_i3"] = (m_rest, inc, ext, ch)
            elif not wu_ok and fail_i == 2:
                assert nu[1] < k
                ok, st, ch = run_alg_D_board(5, k, Z, nu, e)
                assert ok and verify_chains_C1_C2_board(ch, 5, k, Z, nu)
                real_counts["HA3-5b_i2"] += 1

    # 2d) 100.000 tableros adversarios consistentes con Lema G (s=1..4) y Lema G_F
    adv_counts = Counter()
    adv_target = 100000

    def sample_adversarial_board(regime):
        if regime == "HA3-5b":
            g1, g2, h = 5, 5, 4
            k = rng.randint(14, 34)
            # z_1 <= k - 6, z_4 >= 2, no adyacentes
            gaps = [rng.randint(2, 4) for _ in range(4)]
            # colocar z_4..z_1 <= k - 6
            z4 = rng.randint(2, max(2, k - 12))
            zs = [z4]
            for g in gaps[:3]:
                zs.append(zs[-1] + g)
            if zs[-1] > k - 6:
                zs = [2, 4, 6, 8]
            Z = set(zs)
            area = g1 * k + k * (k - 1) // 2 - sum(Z)
            # Elegir n7 >= 1, n6, n5, n4 con nu_3 = 3n7 + 2n6 + n5 <= k - 9, nu_2 >= k
            n7 = rng.randint(1, min(3, (k - 9) // 3))
            n6 = rng.randint(0, (k - 9 - 3 * n7) // 2)
            n5 = rng.randint(0, k - 9 - 3 * n7 - 2 * n6)
            nu5 = n7
            nu4 = 2 * n7 + n6
            nu3 = 3 * n7 + 2 * n6 + n5
            min_n4 = max(0, k - (4 * n7 + 3 * n6 + 2 * n5))
            n4 = rng.randint(min_n4, min_n4 + rng.randint(0, 12))
            nu2 = 4 * n7 + 3 * n6 + 2 * n5 + n4
            # Elegir e respetando Lema G_F: e >= max(25, ceil((5k + 3)/3)) y n3 >= 0
            e_min = max(25, (5 * k + 3 + 2) // 3)
            # area = 2 nu1 + nu2 + nu3 + nu4 + nu5 + e, y nu1 = nu2 + d2 con d2 >= n7+n6+n5+n4
            rem_base = area - (nu2 + nu3 + nu4 + nu5)
            # necesitamos 2 nu1 + e = rem_base, nu1 >= nu2 + (n7+n6+n5+n4), e >= e_min, e >= nu1 - (5n7+4n6+3n5+2n4) + (n7+n6+n5+n4)
            d2_min = n7 + n6 + n5 + n4
            nu1_min = nu2 + d2_min
            nu1_max = (rem_base - e_min) // 2
            if nu1_max < nu1_min:
                return None
            # Sesgar hacia e chico (adversario!)
            nu1 = rng.randint(max(nu1_min, nu1_max - 6), nu1_max)
            e = rem_base - 2 * nu1
            if e < e_min or e < nu1 - nu2:
                return None
            nu = [x for x in (nu1, nu2, nu3, nu4, nu5) if x > 0]
            return g1, k, Z, nu, e

        elif regime in ("HA3-6a_5", "HA3-6a_6"):
            g1 = 6
            g2 = 5 if regime == "HA3-6a_5" else 6
            h = g2 - 1
            k = rng.randint(12 if g2 == 5 else 14, 34)
            J = rng.choice([2, 3, 4, 5])
            max_z1 = k - 6 if J == 5 else k - 2
            z_lo = 1 if (g2 == 6 and rng.random() < 0.4) else 2
            if z_lo + 2 * (h - 1) > max_z1:
                z_lo = 1 if g2 == 6 else 2
            zs = [z_lo]
            for _ in range(h - 1):
                slack = max_z1 - (zs[-1] + 2 * (h - len(zs)))
                step = 2 + (rng.randint(0, min(2, slack)) if slack > 0 else 0)
                zs.append(zs[-1] + step)
            Z = set(zs)
            area = g1 * k + k * (k - 1) // 2 - sum(Z)
            n7 = rng.randint(1, min(3, (k - 1) // 3)) if J == 5 else 0
            n6 = rng.randint(1 if J == 4 else 0, min(4, (k - 1 - 3 * n7) // 2)) if J >= 4 else 0
            n5 = rng.randint(1 if J == 3 else 0, k - 1 - 3 * n7 - 2 * n6) if J >= 3 else 0
            nu5 = n7
            nu4 = 2 * n7 + n6
            nu3 = 3 * n7 + 2 * n6 + n5
            if nu3 >= k:
                return None
            max_nu2 = comb(k - g2, 2)
            min_n4 = max(0, k - (4 * n7 + 3 * n6 + 2 * n5))
            max_n4 = max_nu2 - (4 * n7 + 3 * n6 + 2 * n5)
            if max_n4 < min_n4:
                return None
            # Sesgar a T = 0, 1, 2, 3
            n4 = rng.randint(min_n4, min(max_n4, min_n4 + rng.randint(0, 3 * k)))
            nu2 = 4 * n7 + 3 * n6 + 2 * n5 + n4
            d2_min = max(1 + nu2 - k, n7 + n6 + n5 + n4)
            e_min = max(g1 * g2, (6 * k - nu3 + 2) // 3, (6 * k - nu2 + 1) // 2)
            rem_base = area - (nu2 + nu3 + nu4 + nu5)
            nu1_min = nu2 + d2_min
            nu1_max = (rem_base - e_min) // 2
            if nu1_max < nu1_min:
                return None
            nu1 = rng.randint(max(nu1_min, nu1_max - 8), nu1_max)
            e = rem_base - 2 * nu1
            if e < e_min or e < nu1 - nu2 or 2 * e < 6 * k - nu2 or 3 * e < 6 * k - nu3:
                return None
            nu = [x for x in (nu1, nu2, nu3, nu4, nu5) if x > 0]
            return g1, k, Z, nu, e

        else:  # HA3-6b (g1=g2=g3=6, J<=5, nu_4 < k <= nu_3)
            g1, g2, h = 6, 6, 5
            k = rng.randint(17, 38)
            J = rng.choice([3, 4, 5, 5, 5])  # sesgado a J = 5 (peor caso)
            max_z1 = k - 6 if J == 5 else k - 2
            zs = [2]
            for _ in range(h - 1):
                slack = max_z1 - (zs[-1] + 2 * (h - len(zs)))
                step = 2 + (rng.randint(0, min(2, slack)) if slack > 0 else 0)
                zs.append(zs[-1] + step)
            Z = set(zs)
            area = g1 * k + k * (k - 1) // 2 - sum(Z)
            if J == 5:
                n7 = rng.randint(1, min(6, (k - 1) // 2))
                n6 = rng.randint(0, k - 1 - 2 * n7)
            elif J == 4:
                n7 = 0
                n6 = rng.randint(1, k - 1)
            else:
                n7 = 0
                n6 = 0
            nu5 = n7
            nu4 = 2 * n7 + n6
            if nu4 >= k:
                return None
            max_nu3 = comb(k - 6, 2) // 3
            min_n5 = max(0, k - (3 * n7 + 2 * n6))
            max_n5 = max_nu3 - (3 * n7 + 2 * n6)
            if max_n5 < min_n5:
                return None
            # Incluir borde exacto nu3 == k con frecuencia!
            if rng.random() < 0.15:
                n5 = min_n5
            else:
                n5 = rng.randint(min_n5, min(max_n5, min_n5 + rng.randint(0, 3 * k)))
            nu3 = 3 * n7 + 2 * n6 + n5
            n4 = rng.randint(0, rng.randint(0, 2 * k))
            nu2 = 4 * n7 + 3 * n6 + 2 * n5 + n4
            d2_min = n7 + n6 + n5 + n4
            # Lema G para s = 2, 3, 4 y e >= 36
            e_min = max(
                36,
                (6 * k - nu4 + 3) // 4,
                (6 * k - nu3 + 2) // 3,
                (6 * k - nu2 + 1) // 2,
            )
            rem_base = area - (nu2 + nu3 + nu4 + nu5)
            nu1_min = nu2 + d2_min
            nu1_max = (rem_base - e_min) // 2
            if nu1_max < nu1_min:
                return None
            # Sesgar fuertemente hacia e minimo (adversario puro!)
            nu1 = rng.randint(max(nu1_min, nu1_max - 5), nu1_max)
            e = rem_base - 2 * nu1
            if e < e_min or e < nu1 - nu2:
                return None
            nu = [x for x in (nu1, nu2, nu3, nu4, nu5) if x > 0]
            return g1, k, Z, nu, e

    regimes = ["HA3-5b", "HA3-6a_5", "HA3-6a_6", "HA3-6b"]
    per_reg = adv_target // len(regimes)
    min_phase2_margin = 10**9
    for reg in regimes:
        done = 0
        while done < per_reg:
            b = sample_adversarial_board(reg)
            if b is None:
                continue
            g1, k, Z, nu, e = b
            ok, st, ch = run_alg_D_board(g1, k, Z, nu, e)
            assert ok, f"Falla D en adversario {reg}: k={k}, Z={Z}, nu={nu}, e={e}, st={st}"
            assert verify_chains_C1_C2_board(ch, g1, k, Z, nu), f"Falla (C1)+(C2) en {reg}"
            # Verificar Lema F-Gen cuando p_after1 >= 2 y entra en Fase II
            if st["p_after1"] >= 2 and st["q_M"] >= 1 and st["x1_phase2"] is not None:
                lhs = st["W_reg_after1"] + st["x1_phase2"]
                assert lhs <= k
                if st["r_k_after1"] <= 2:
                    rhs = k - 3 * st["T3"] - 2 * st["T2"] - st["q_M"]
                    assert lhs <= rhs, f"Lema F-Gen fallo: {lhs} > {rhs}"
                    fgen_checked += 1
                    fgen_min_margin = min(fgen_min_margin, rhs - lhs)
            if st["x1_phase2"] is not None:
                min_phase2_margin = min(min_phase2_margin, e - (st["W_total"] + st["x1_phase2"]))
            done += 1
            adv_counts[reg] += 1

    print(
        f"[OK] Bloque 2: Reales ({sum(real_counts.values())} casos, ramas={dict(real_counts)}) "
        f"+ {sum(adv_counts.values())} tableros adversarios ({dict(adv_counts)}); "
        f"Lema F-Gen verificado en {fgen_checked} corridas (margen min={fgen_min_margin}); "
        f"0 fallas en D y (C1)+(C2)."
    )

    # --- BLOQUE 3: Ideales 3D puros explicitos (Corolario W-U1d) ---
    # Garantizar representantes pequenos de las 5 ramas: HA3-5b_i3, HA3-6a_g2=5, HA3-6a_g2=6, HA3-6b, WU
    assert all(k in ag7_ideals_cand for k in ["HA3-5b_i3", "HA3-6a_g2=5", "HA3-6a_g2=6", "HA3-6b", "WU"]), (
        f"Faltan representantes: {list(ag7_ideals_cand.keys())}"
    )
    ideals_ok = 0
    for name in ["HA3-5b_i3", "HA3-6a_g2=5", "HA3-6a_g2=6", "HA3-6b", "WU"]:
        cand = ag7_ideals_cand[name]
        if name == "WU":
            m_rest, inc, ext = cand
            for a_p in (1, 2):
                th = h_weighted_one_point(m_rest, inc + ext, inc, a_p)
                gam = build_ideal_W1_from_Dprime(m_rest, inc, ext, a_p)
                ok3, msg3 = verify_3d_pure_ideal(gam, th, m_rest + a_p - 3)
                assert ok3, f"Ideal 3D {name} a_p={a_p} fallo: {msg3}"
                ideals_ok += 1
        else:
            m_rest, inc, ext, ch = cand
            g1, rays = inc[0], inc[1:]
            for a_p in (1, 2):
                th = h_weighted_one_point(m_rest, inc + ext, inc, a_p)
                gam = build_ideal_from_D_chains(g1, rays, ch, a_p)
                ok3, msg3 = verify_3d_pure_ideal(gam, th, m_rest + a_p - 3)
                assert ok3, f"Ideal 3D {name} a_p={a_p} fallo: {msg3}"
                ideals_ok += 1

    print(
        f"[OK] Bloque 3: Corolario W-U1d — {ideals_ok} ideales de orden 3D puros explicitos "
        f"verificados (HA3-5b_i3, HA3-6a g2=5/6, HA3-6b, W-U; a_p in {{1,2}}), 0 fallas."
    )

    # --- BLOQUE 4: Teorema W-U-DG ---
    # 4a) Cotas exactas de (OD-0) y (E3) en 7 <= q <= 100, q+4 <= m <= 2q-1, 2 <= r_D <= q-3
    min_poly_od0 = 10**18
    min_od0_margin = 10**9
    min_e3_margin = 10**9
    grid_checked = 0
    for q in range(7, 101):
        poly_val = (q * q + 4 * q + 3) ** 2 - 16 * (q**3 - 3 * q**2)
        assert poly_val == q**2 * (q - 4) ** 2 + 54 * q**2 + 24 * q + 9 > 0
        min_poly_od0 = min(min_poly_od0, poly_val)
        for m in range(q + 4, 2 * q):
            k = q * q - m
            e = q * q
            assert k >= 2 * q - 1
            nu1 = q * q * (q - 1) - q * m
            kappa0 = min(k // 2, math.isqrt(max(0, nu1 - 1 - k)))
            for r_D in range(2, q - 2):
                delta = q - r_D - 1
                h0 = (q - 2) // delta
                c0 = [0] + [1 + (s - 1) // delta for s in range(1, q)]
                for p_lvl in range(1, q):
                    rhs = (
                        kappa0
                        + comb(q - 1, 2)
                        - comb(p_lvl, 2)
                        - p_lvl
                        + (q - 1)
                        + (p_lvl - 1) * h0
                        + sum(c0[1 : q - p_lvl])
                    )
                    min_od0_margin = min(min_od0_margin, e - rhs)
                    assert e > rhs
                grid_checked += 1
            # (E3) peor caso para 2 <= i <= q - 3
            for i in range(2, q - 2):
                t = q - i
                d_lo = q * q - (m * (m - 1)) // (t * (t - 1))
                nu_hi = q * q * t - q * m + (m * (m - 1)) // 6
                rem = max(0, nu_hi - k - 1)
                c_star = 0
                while (c_star + 1) + (i + 1) * comb(c_star + 1, 2) <= rem:
                    c_star += 1
                rhs_e3 = 1 + c_star + 2 * (q - 1) - i
                min_e3_margin = min(min_e3_margin, d_lo - rhs_e3)
                assert d_lo >= rhs_e3

    # 4b) 1.000 restricciones reales de PG(2,7) y PG(2,11) con m = 2q - 1 faltantes
    #     + 200 casos dirigidos que fuerzan g1 = q, 2 <= r_D <= q - 3 y nu_{q-2} < k (rama DG!)
    n_pg11, lines_pg11 = make_pg2q(11)
    wudg_counts = Counter()
    dg_real_min_od0 = 10**9
    dg_real_min_e3 = 10**9

    for q, n_pts, lines in [(7, n_pg7, lines_pg7), (11, n_pg11, lines_pg11)]:
        m_miss = 2 * q - 1
        # 500 al azar
        for _ in range(500):
            D_miss = set(rng.sample(range(n_pts), m_miss))
            S = set(range(n_pts)) - D_miss
            p = rng.choice(tuple(S))
            inc, ext = extract_matroid(S, lines, p)
            g1, rays = inc[0], inc[1:]
            wu_ok, _ = check_WU(g1, rays, ext)
            if wu_ok:
                wudg_counts[f"PG({q})_WU"] += 1
            else:
                dg_ok, msg, m_od, m_e3 = check_DG_exact(g1, rays, ext)
                assert dg_ok, f"DG fallo en PG({q}): {msg}"
                k, Z, nu, e = board_from_rays_ext(g1, rays, ext)
                ok_d, _, ch = run_alg_D_board(g1, k, Z, nu, e)
                assert ok_d and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                dg_real_min_od0 = min(dg_real_min_od0, m_od)
                dg_real_min_e3 = min(dg_real_min_e3, m_e3)
                wudg_counts[f"PG({q})_DG"] += 1

        # 100 dirigidos a la rama DG (concentrar D en r_D in [2, q - 3] rayos, evitando L_0)
        p = 0
        rays_p = [[x for x in L if x != p] for L in lines if p in L]
        for _ in range(100):
            r_D = rng.randint(2, q - 3)
            chosen_rays = rays_p[1 : 1 + r_D]
            pool = [x for r in chosen_rays for x in r]
            if len(pool) < m_miss:
                continue
            D_miss = set(rng.sample(pool, m_miss))
            S = set(range(n_pts)) - D_miss
            inc, ext = extract_matroid(S, lines, p)
            g1, rays = inc[0], inc[1:]
            assert g1 == q
            wu_ok, _ = check_WU(g1, rays, ext)
            if wu_ok:
                wudg_counts[f"PG({q})_dir_WU"] += 1
            else:
                dg_ok, msg, m_od, m_e3 = check_DG_exact(g1, rays, ext)
                assert dg_ok, f"DG dirigido fallo en PG({q}): {msg}"
                k, Z, nu, e = board_from_rays_ext(g1, rays, ext)
                ok_d, _, ch = run_alg_D_board(g1, k, Z, nu, e)
                assert ok_d and verify_chains_C1_C2_board(ch, g1, k, Z, nu)
                dg_real_min_od0 = min(dg_real_min_od0, m_od)
                dg_real_min_e3 = min(dg_real_min_e3, m_e3)
                wudg_counts[f"PG({q})_dir_DG"] += 1

    print(
        f"[OK] Bloque 4: Teorema W-U-DG — malla 7<=q<=100 ({grid_checked} triplas (q,m,r_D): "
        f"min margen OD-0={min_od0_margin}, min margen E3={min_e3_margin}, "
        f"min identidad pol={min_poly_od0}) + 1.200 instancias reales PG(2,7)/PG(2,11) "
        f"con m=2q-1 ({dict(wudg_counts)}; DG real min OD-0={dg_real_min_od0}, E3={dg_real_min_e3}), 0 fallas."
    )
    print("=== TODOS LOS CONTROLES PASARON CON 0 FALLAS ===")


if __name__ == "__main__":
    main()
