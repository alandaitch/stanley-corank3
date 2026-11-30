"""Control independiente y reproducible del Teorema MT (PVE multi-torre tau=1 para r puntos pesados
colineales de pesos arbitrarios), Teorema rH-A (inflado de recta en pilas reales de 1 eje) y
Corolarios MT-PG-r, MT-PG-2 y MT-AG-2:
- Todos los planos proyectivos Pi_q (q >= 2, desarguesianos o no) con cualesquiera DOS puntos de pesos
  arbitrarios (a_1, a_2) en Z_>=1^2; y con r puntos pesados colineales para todo q >= (r+4)^2.
- Todos los planos afines A_q (q >= 2, desarguesianos o no) con cualesquiera DOS puntos de pesos
  arbitrarios (a_1, a_2) en Z_>=1^2 (sin computadora para todo q >= 4!), y con r puntos pesados colineales
  para todo q >= (r+4)^2.

Verifica:
1. Control directo de la PVE multi-torre tau=1 (ventanas tau=1, >=2 partes, anidamiento y funcion de
   Hilbert exacta H_Gamma == H_N grado a grado) en PG(2,5) (r=2), PG(2,7) (r=2), PG(2,8) (r=3),
   AG(2,4) (r=2), AG(2,5) (r=2) y AG(2,7) (r=3) con pesos arbitrarios.
2. Cierre de PG(2,3) y PG(2,4) con r=2 puntos pesados por Teorema 2H-A: construccion explicita de las
   pilas reales de 1 eje (dual simple terminando en (h_1, h_2) con B primero), verificacion de ventanas
   y control exacto de H_<T> == H_N para multiples pares (a_1, a_2) incluyendo pesos asimetricos y grandes.
3. Cierre de todo entero 5 <= q <= 15 para PG(2,q) con r=2 mediante D original en el tablero independiente
   de los pesos B** (sin depender de teoremas de no existencia de planos de orden 6, 10, 12, 14, 15!).
4. Control del criterio cerrado Teorema OD en PG(2,q) para r=2 (16 <= q <= 60), r=3 (29 <= q <= 64),
   r=4 (43 <= q <= 81), y en AG(2,q) para r=2 (4 <= q <= 60) y r=3 (29 <= q <= 64).

Uso: python3 control_teorema_mt.py
"""
import os
import sys
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-29", "pilas-reales"))

import control_teorema_od as tod
import control_conos as cc


# ------------------------------------------------------------------ Constructor y verificador PVE multi-torre tau=1
def build_multitower_pve(k, K, towers_w, chains_rem):
    n = K + k
    m_tow = len(towers_w)
    m_ch = len(chains_rem)
    m_it = m_tow + m_ch

    def tam_item(idx, s):
        if idx < m_tow:
            return towers_w[idx][s - 1]
        ch = chains_rem[idx - m_tow]
        vivos = sum(1 for v in ch if v >= s)
        return (vivos + 1) if vivos >= 1 else 0

    tams1 = [tam_item(i, 1) for i in range(m_it)]
    W1 = n - 1
    arena1 = W1 - sum(tams1)
    assert arena1 >= 0, f"Desborde en piso 1: {sum(tams1)} > {W1}"
    bols = [0] * m_it + [arena1]

    def make_comp(tams, b_vec):
        comp = []
        for i in range(m_it):
            comp.extend([1] * b_vec[i])
            if tams[i] > 0:
                comp.append(tams[i])
        comp.extend([1] * b_vec[m_it])
        return comp

    pve = [make_comp(tams1, bols)]
    t_cur = tams1
    for s in range(1, k):
        t_nxt = [tam_item(i, s + 1) for i in range(m_it)]
        new_b = bols[:]
        affected = []
        for i in range(m_it):
            tc, tn = t_cur[i], t_nxt[i]
            if tc > 0 and tn > 0:
                delta = tc - tn
                assert delta in (0, 1), f"Salto inesperado {tc} -> {tn}"
                if delta == 1:
                    new_b[i + 1] += 1
                    affected.append(i)
            elif tc == 2 and tn == 0:
                new_b[i + 1] += new_b[i] + 2
                new_b[i] = 0
                affected.append(i)
            elif tc == 0 and tn == 0:
                new_b[i + 1] += new_b[i]
                new_b[i] = 0
            else:
                raise AssertionError(f"Transicion inesperada {tc} -> {tn}")
        merged = [0] * (m_it + 1)
        acc = 0
        for i in range(m_it):
            acc += new_b[i]
            if t_nxt[i] != 0:
                merged[i] = acc
                acc = 0
        merged[m_it] = acc + new_b[m_it]

        def slot_right(i):
            j = i + 1
            while j < m_it and t_nxt[j] == 0:
                j += 1
            return j

        if affected:
            j_del = slot_right(affected[-1])
            assert merged[j_del] >= 1
            merged[j_del] -= 1
        else:
            j_del = next((j for j in range(m_it + 1) if merged[j] >= 1), None)
            assert j_del is not None, f"Sin arena en paso {s}"
            merged[j_del] -= 1
        bols = merged
        t_cur = t_nxt
        pve.append(make_comp(t_cur, bols))
    return pve


def verify_tau1_pve_and_hilbert(pve, n, K, line_masses, pt_weights_deg):
    k = len(pve)
    assert n - k == K
    for s_idx, comp in enumerate(pve):
        assert sum(comp) == n - (s_idx + 1)
        assert len(comp) >= 2
        if s_idx > 0:
            prev = pve[s_idx - 1]
            c_prev = set()
            acc = 0
            for v in prev[:-1]:
                acc += v
                c_prev.add(acc)
            acc = 0
            for v in comp[:-1]:
                acc += v
                assert (acc in c_prev) or ((acc + 1) in c_prev), f"Ventana tau=1 rota en piso {s_idx+1}, corte {acc}"
    d = n - 3
    h_gamma = [0] * (d + 1)
    for z, comp in enumerate(pve):
        W = sum(comp)
        cuts = []
        acc = 0
        for v in comp[:-1]:
            acc += v
            cuts.append(acc)
        num2 = [0] * (W + 2)
        prev_x = 0
        for l in reversed(cuts):
            a, b, c = prev_x, W - l - 1, l - 1
            num2[a] += 1
            num2[b + 1] -= 1
            num2[a + c + 1] -= 1
            num2[b + c + 2] += 1
            prev_x = b + 1
        for _ in range(2):
            for i in range(1, len(num2)):
                num2[i] += num2[i - 1]
        for deg2, cnt in enumerate(num2):
            if cnt:
                h_gamma[z + deg2] += cnt
    num = [0] * (n + 1)
    num[0] = 1
    for wL in line_masses:
        num[n - wL] -= 1
    for ap, dp in pt_weights_deg:
        num[n - ap] += dp - 1
    num[n] += len(line_masses) - 1 - sum(dp - 1 for _, dp in pt_weights_deg)
    h_N = num[:]
    for _ in range(3):
        for i in range(1, len(h_N)):
            h_N[i] += h_N[i - 1]
    assert all(v == 0 for v in h_N[d + 1:])
    assert h_gamma == h_N[:d + 1], "Hilbert mismatch!"


# ------------------------------------------------------------------ 1. Control PVE multi-torre + Hilbert exacto
def test_multitower_hilbert():
    print("[1] Verificacion exacta de PVE multi-torre tau=1 (ventanas + H_Gamma == H_N):")
    # Planos proyectivos PG(2, q)
    for q, wh in [(5, [7, 13]), (7, [5, 11]), (8, [4, 9, 15]), (9, [1, 10])]:
        r = len(wh)
        k = q * q
        u0 = q + 1 - r
        K = sum(wh) + u0
        n = K + k
        holes = [c * q + j for c in range(1, q) for j in range(r)]
        nu = [0] + [u0 * q * (q - i) for i in range(1, q)]
        ok, ch_rem, msg, _ = tod.run_original_D(k, u0, holes, nu)
        assert ok and tod.verify_chains_C1_C2(k, u0, holes, nu, ch_rem), msg
        towers_w = [[av + sum(1 for c in range(1, q) if q * (q - c) >= s) for s in range(1, k + 1)] for av in wh]
        pve = build_multitower_pve(k, K, towers_w, ch_rem)
        line_masses = [K] + [av + q for av in wh for _ in range(q)] + [q + 1] * (u0 * q)
        pt_wd = [(av, q + 1) for av in wh] + [(1, q + 1)] * (u0 + k)
        verify_tau1_pve_and_hilbert(pve, n, K, line_masses, pt_wd)
        print(f"  PG(2,{q}) r={r} pesos={str(wh):12s} (n={n:3d}, d={n-3:3d}): PVE tau=1 y H_Gamma == H_N OK!")

    # Planos afines AG(2, q)
    for q, wh in [(4, [6, 11]), (5, [3, 14]), (7, [2, 8, 12]), (8, [1, 9])]:
        r = len(wh)
        k = q * (q - 1)
        u0 = q - r
        K = sum(wh) + u0
        n = K + k
        holes = [c * q + j for c in range(1, q - 1) for j in range(r)]
        b_rem = u0 * q + (q - 1)
        nu = [0] + [b_rem * (q - 1 - i) for i in range(1, q - 1)]
        ok, ch_rem, msg, _ = tod.run_original_D(k, u0, holes, nu)
        assert ok and tod.verify_chains_C1_C2(k, u0, holes, nu, ch_rem), msg
        towers_w = [[av + sum(1 for c in range(1, q - 1) if q * (q - 1 - c) >= s) for s in range(1, k + 1)] for av in wh]
        pve = build_multitower_pve(k, K, towers_w, ch_rem)
        # Rectas de AG(2,q): L0 (masa K), q rectas por cada v in H0 (masa av + q - 1),
        # u0*q rectas por unidades de L0 (masa q) + (q-1) paralelas a L0 (masa q).
        line_masses = [K] + [av + q - 1 for av in wh for _ in range(q)] + [q] * b_rem
        # Grado de cada punto en AG(2,q): q + 1
        pt_wd = [(av, q + 1) for av in wh] + [(1, q + 1)] * (u0 + k)
        verify_tau1_pve_and_hilbert(pve, n, K, line_masses, pt_wd)
        print(f"  AG(2,{q}) r={r} pesos={str(wh):12s} (n={n:3d}, d={n-3:3d}): PVE tau=1 y H_Gamma == H_N OK!")


# ------------------------------------------------------------------ 2. Teorema 2H-A en PG(2,3) y PG(2,4)
def pg2q_prime(q):
    pts = []
    for x in range(q):
        for y in range(q):
            for z in range(q):
                if (x, y, z) == (0, 0, 0):
                    continue
                v = (x, y, z)
                for c in v:
                    if c != 0:
                        inv = pow(c, -1, q)
                        v = tuple((t * inv) % q for t in v)
                        break
                if v not in pts:
                    pts.append(v)
    big = [tuple(sorted(i for i, p in enumerate(pts) if sum(eq[k] * p[k] for k in range(3)) % q == 0)) for eq in pts]
    return len(pts), big


def pg24():
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    inv = [0, 1, 3, 2]
    pts = []
    for x in range(4):
        for y in range(4):
            for z in range(4):
                if (x, y, z) == (0, 0, 0):
                    continue
                v = (x, y, z)
                for c in v:
                    if c != 0:
                        iv = inv[c]
                        v = tuple(mul[t][iv] for t in v)
                        break
                if v not in pts:
                    pts.append(v)
    big = [tuple(sorted(i for i, p in enumerate(pts) if (mul[eq[0]][p[0]] ^ mul[eq[1]][p[1]] ^ mul[eq[2]][p[2]]) == 0)) for eq in pts]
    return len(pts), big


def test_2HA_pg3_pg4():
    print("\n[2] Teorema 2H-A — Cierre de PG(2,3) y PG(2,4) para TODO par de pesos (a_1, a_2) en Z_>=1^2:")
    for name, (m, big), q_ord in [("PG(2,3)", pg2q_prime(3), 3), ("PG(2,4)", pg24(), 4)]:
        lines = cc.all_lines_from_big(m, big)
        L0 = big[0]
        h1, h2 = L0[0], L0[1]
        B = tuple(sorted(p for p in L0 if p not in (h1, h2)))
        init_alive = frozenset(range(m)) - {h1, h2}
        init_big_cuts = tuple(len(B) + q_ord * j for j in range(q_ord))

        memo_fail = set()
        def dfs_td(alive, big_cuts):
            if len(alive) == 2 or any(alive.issubset(L) for L in lines):
                return []
            key = (alive, big_cuts)
            if key in memo_fail:
                return None
            allowed = set()
            for Wp in big_cuts:
                allowed.add(Wp)
                allowed.add(Wp - 1)
            n_rem = len(alive) - 1
            for e in sorted(alive):
                nxt_alive = alive - {e}
                cls = cc.get_classes(lines, sorted(nxt_alive), e)
                sizes = sorted([len(cl) for cl in cls], reverse=True)
                cnt = defaultdict(int)
                for s in sizes:
                    cnt[s] += 1
                uniq = sorted(cnt.keys(), reverse=True)
                sub_memo = set()
                chosen_sz = []
                def find_ord(s_cur, rem_t):
                    if s_cur == n_rem:
                        return True
                    if (s_cur, rem_t) in sub_memo:
                        return False
                    for idx, sz in enumerate(uniq):
                        if rem_t[idx] == 0:
                            continue
                        ns = s_cur + sz
                        if ns < n_rem and ns not in allowed:
                            continue
                        nr = list(rem_t)
                        nr[idx] -= 1
                        chosen_sz.append(sz)
                        if find_ord(ns, tuple(nr)):
                            return True
                        chosen_sz.pop()
                    sub_memo.add((s_cur, rem_t))
                    return False
                if find_ord(0, tuple(cnt[s] for s in uniq)):
                    by_sz = defaultdict(list)
                    for cl in cls:
                        by_sz[len(cl)].append(cl)
                    fl = tuple(by_sz[sz].pop() for sz in chosen_sz)
                    small_cuts = []
                    acc = 0
                    for sz in chosen_sz[:-1]:
                        acc += sz
                        small_cuts.append(acc)
                    res = dfs_td(nxt_alive, tuple(small_cuts))
                    if res is not None:
                        return [(e, fl)] + res
            memo_fail.add(key)
            return None

        res = dfs_td(init_alive, init_big_cuts)
        assert res is not None
        used_e = {e for e, _ in res}
        base_pts = sorted(init_alive - used_e)
        assert any(set(base_pts).issubset(L) for L in lines)
        rev = list(reversed(res))
        cls_h1 = cc.get_classes(lines, sorted(init_alive), h1)
        fl_h1 = (B,) + tuple(cl for cl in cls_h1 if cl != B)
        cls_h2 = cc.get_classes(lines, sorted(init_alive | {h1}), h2)
        C_star = tuple(sorted(B + (h1,)))
        fl_h2 = (C_star,) + tuple(cl for cl in cls_h2 if cl != C_star)
        full_steps = rev + [(h1, fl_h1), (h2, fl_h2)]

        # Verificar simbolicamente que en pesos unitarios (1..1) valen TODAS las ventanas,
        # y que fl_h1 tiene B primero y fl_h2 tiene B U {h1} primero con |S|-|U|==0 -> Teorema 2H-A vale para todo (a1, a2) >= (1, 1)!
        assert fl_h1[0] == B and fl_h2[0] == C_star
        prev_cuts_u = None
        for idx_s, (e, fl) in enumerate(full_steps):
            cuts_u = [sum(len(cl) for cl in fl[:j + 1]) for j in range(len(fl) - 1)]
            if prev_cuts_u is not None:
                for Wp in prev_cuts_u:
                    assert any(Wp <= Wn <= Wp + 1 for Wn in cuts_u)
            prev_cuts_u = cuts_u

        # Verificar Hilbert exacto en 6 pares concretos (a_1, a_2)
        for a1, a2 in [(1, 1), (1, 17), (17, 1), (7, 19), (19, 7), (11, 25)]:
            a = [1] * m
            a[h1] = a1
            a[h2] = a2
            e0, fl0 = full_steps[0]
            K0 = sum(a[p] for p in base_pts)
            W = 0
            T = []
            for cl in fl0[:-1]:
                W += sum(a[p] for p in cl)
                T.append((W - 1, K0 - W - 1, a[e0] - 1))
            n_cur = K0 + a[e0]
            for e, fl in full_steps[1:]:
                ae = a[e]
                T_nxt = [(x, y, z + ae) for (x, y, z) in T]
                W = 0
                for cl in fl[:-1]:
                    W += sum(a[p] for p in cl)
                    T_nxt.append((W - 1, n_cur - W - 1, ae - 1))
                T = T_nxt
                n_cur += ae
            assert cc.hilb_fast(T, sum(a) - 3) == cc.h_weighted(m, big, a)
        print(f"  {name}: pila real de {len(full_steps)} pisos (base={base_pts}, ultimos=({h1},{h2})) verificada simbolicamente + Hilbert exacto en 6 pares (a_1,a_2)!")
        if name == "PG(2,3)":
            print("    Orden de insercion PG(2,3):", base_pts + [e for e, _ in full_steps])
            for idx_s, (e, fl) in enumerate(full_steps, 1):
                print(f"      piso {idx_s:2d} (+{e:2d}): {list(fl)}")


# ------------------------------------------------------------------ 3 & 4. Cierre de 5<=q<=15 y cotas cerradas OD
def test_pg_and_ag_ranges():
    print("\n[3] Cierre de PG(2,q) con r=2 para TODO entero 5 <= q <= 15 via D original en Teorema MT (tablero B**):")
    for q in range(5, 16):
        k = q * q
        u0 = q - 1
        holes = [c * q + j for c in range(1, q) for j in range(2)]
        nu = [0] + [u0 * q * (q - i) for i in range(1, q)]
        ok, ch, msg, _ = tod.run_original_D(k, u0, holes, nu)
        assert ok and tod.verify_chains_C1_C2(k, u0, holes, nu, ch), f"Fallo PG q={q}: {msg}"
        print(f"  q={q:2d} (k={k:3d}, u0={u0:2d}, h={len(holes):2d}, e={(q-1)**2:3d}): D original OK ({len(ch):2d} cadenas verificadas C1+C2)!")

    print("\n[4] Verificacion del criterio cerrado Teorema OD en PG(2,q) y AG(2,q):")
    # PG(2, q): r=2 (16..60), r=3 (29..64), r=4 (43..81), y frontera exacta q=(r+4)^2 para r=2..10
    for r, q_lo, q_hi in [(2, 16, 60), (3, 29, 64), (4, 43, 81)]:
        min_mr = 10 ** 9
        min_md = 10 ** 9
        for q in range(q_lo, q_hi + 1):
            k = q * q
            u0 = q + 1 - r
            holes = [c * q + j for c in range(1, q) for j in range(r)]
            nu = [0] + [u0 * q * (q - i) for i in range(1, q)]
            res = tod.check_criterio_OD(k, u0, holes, nu)
            assert res["ok_od"], f"PG r={r}, q={q} fallo OD: {res}"
            min_mr = min(min_mr, res["mr1"])
            min_md = min(min_md, res["md"])
        print(f"  PG(2,q) r={r} ({q_lo}<=q<={q_hi}): {q_hi-q_lo+1}/{q_hi-q_lo+1} cumplen Teorema OD (margen min filas=+{min_mr}, desc=+{min_md})!")

    # AG(2, q): r=2 (4..60), r=3 (29..64)
    for r, q_lo, q_hi in [(2, 4, 60), (3, 29, 64)]:
        min_mr = 10 ** 9
        min_md = 10 ** 9
        for q in range(q_lo, q_hi + 1):
            k = q * (q - 1)
            u0 = q - r
            holes = [c * q + j for c in range(1, q - 1) for j in range(r)]
            b_rem = u0 * q + (q - 1)
            nu = [0] + [b_rem * (q - 1 - i) for i in range(1, q - 1)]
            res = tod.check_criterio_OD(k, u0, holes, nu)
            assert res["ok_od"], f"AG r={r}, q={q} fallo OD: {res}"
            min_mr = min(min_mr, res["mr1"])
            if res["md"] < 10 ** 8:
                min_md = min(min_md, res["md"])
        print(f"  AG(2,q) r={r} ({q_lo}<=q<={q_hi}): {q_hi-q_lo+1}/{q_hi-q_lo+1} cumplen Teorema OD (margen min filas=+{min_mr}, desc=+{min_md})!")

    # Umbral analitico q = (r + 4)^2 para r = 2..10 en PG y AG
    for r in range(2, 11):
        q = (r + 4) ** 2
        # PG
        res_pg = tod.check_criterio_OD(
            q * q, q + 1 - r,
            [c * q + j for c in range(1, q) for j in range(r)],
            [0] + [(q + 1 - r) * q * (q - i) for i in range(1, q)],
        )
        assert res_pg["ok_od"], f"PG fallo en q=(r+4)^2 para r={r}: {res_pg}"
        # AG
        b_rem = (q - r) * q + (q - 1)
        res_ag = tod.check_criterio_OD(
            q * (q - 1), q - r,
            [c * q + j for c in range(1, q - 1) for j in range(r)],
            [0] + [b_rem * (q - 1 - i) for i in range(1, q - 1)],
        )
        assert res_ag["ok_od"], f"AG fallo en q=(r+4)^2 para r={r}: {res_ag}"
        print(f"  Umbral q=(r+4)^2: r={r:2d}, q={q:3d} -> PG OK (filas=+{res_pg['mr1']}, desc=+{res_pg['md']}), AG OK (filas=+{res_ag['mr1']}, desc=+{res_ag['md']})")


if __name__ == "__main__":
    test_multitower_hilbert()
    test_2HA_pg3_pg4()
    test_pg_and_ag_ranges()
    print("\nTODOS LOS CONTROLES DEL TEOREMA MT Y TEOREMA rH-A PASARON SIN ERRORES.")
