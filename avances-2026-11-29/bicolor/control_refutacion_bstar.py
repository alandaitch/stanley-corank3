"""Control independiente y reproducible de la refutacion de la Conjetura B* (bicolor/RESULTADO.md)
y de las 5 estrategias fijas de bicolor.py (OE, EO, alt, mayor, niveles), mas OF y OF-OrigD,
sobre matroides reales en PG(2, 64), junto con el rescate por particion de paridad (OF-Par).

Verifica:
1. Construccion explicita sobre F_64 del arco maximal de Denniston K de grado n'=32 en PG(2, 64)
   (|K| = 2.016, 4.095 secantes de 32 puntos, 65 rectas exteriores, 63 secantes por cada punto de l_inf).
2. Refutacion de Conjetura B* (OE de dbic.py) y de OF en 118 matroides reales de PG(2, 64)
   (incluidas 4 con toda la recta exterior l_inf completa, u0+a0=65):
   - menor masa: u0=16, a0=25, K=66, n=4.098, bO=1.008, Pi=1.180 > bO;
   - mayor cociente: u0=19, a0=32, K=83, n=4.115, bO=1.197, Pi=1.871 > bO (1,563x; tamb. mata EO y mayor);
   - recta exterior completa: u0=21, a0=44, K=109, n=4.141, bO=1.323, Pi=1.443 > bO (tamb. mata EO).
3. Refutacion individual de las 5 estrategias de m-arriba/bicolor.py (OE, EO, alt, mayor, niveles)
   sobre estas matroides reales de PG(2, 64) (mostrando un testigo explicito para cada estrategia).
4. Rescate OF-Par (particion de una cadena impar para alinear paridad con u0) + Ev_OrigD + Teorema P''':
   - rescate de los 118/118 contraejemplos de q=64 con Ev_OrigD + (B3*) + nE<=bE;
   - construccion y verificacion completa de la PVE gruesa de 2.016 pisos (ventanas tau=2 + balance (7.1))
     en los tres testigos principales.

Uso: python3 control_refutacion_bstar.py
"""
import os
import sys
from bisect import bisect_left
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "m-arriba"))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-29", "algoritmo-t"))

import bicolor
import dbic
import control_teorema_of as tof
import control_teorema_od as tod


# ------------------------------------------------------------------ 1. Construccion real en PG(2, 64)
def verificar_arco_denniston_pg264():
    print("[1] Construccion explicita sobre F_64 del arco maximal de Denniston K (grado 32) en PG(2, 64):")
    # F_64 = F_2[t] / (t^6 + t + 1)
    def mul64(a, b):
        res = 0
        for _ in range(6):
            if b & 1:
                res ^= a
            hi = a & 32
            a = (a << 1) & 63
            if hi:
                a ^= 3
            b >>= 1
        return res

    def trace64(a):
        s = 0
        cur = a
        for _ in range(6):
            s ^= cur
            cur = mul64(cur, cur)
        return s

    c_irr = next(c for c in range(1, 64) if trace64(c) == 1)
    for x in range(64):
        for y in range(64):
            if x == 0 and y == 0:
                continue
            assert (mul64(x, x) ^ mul64(x, y) ^ mul64(c_irr, mul64(y, y))) != 0

    # Subgrupo aditivo H de orden 32: {h in 0..63 : bit 5 == 0}
    K_arc = []
    for x in range(64):
        for y in range(64):
            qval = mul64(x, x) ^ mul64(x, y) ^ mul64(c_irr, mul64(y, y))
            if qval < 32:
                K_arc.append((x, y))
    assert len(K_arc) == 2016

    line_sizes = Counter()
    sec_per_inf = Counter()
    # Rectas verticales x = b -> punto (0:1:0) en l_inf
    for b in range(64):
        sz = sum(1 for (x, y) in K_arc if x == b)
        line_sizes[sz] += 1
        if sz > 0:
            sec_per_inf["inf_v"] += 1
    # Rectas y = m*x + b -> punto (1:m:0) en l_inf
    for m in range(64):
        cnt_b = Counter(y ^ mul64(m, x) for (x, y) in K_arc)
        for b in range(64):
            sz = cnt_b[b]
            line_sizes[sz] += 1
            if sz > 0:
                sec_per_inf[m] += 1
    # Recta del infinito z = 0 tiene 0 puntos de K_arc (sumamos 1 a line_sizes[0])
    line_sizes[0] += 1
    assert set(line_sizes.keys()) == {0, 32}
    assert line_sizes[32] == 65 * 63 == 4095
    assert line_sizes[0] == 66  # 65 rectas afines exteriores + l_inf (4.095 + 66 = 4.161 = q^2+q+1)
    assert len(sec_per_inf) == 65 and all(v == 63 for v in sec_per_inf.values())
    print(f"  OK: pol. t^6+t+1, c_irr={c_irr}, |K|=2016, 4.095 secantes de 32 puntos, 66 rectas exteriores (incl. l_inf), 63 secantes por cada uno de los 65 puntos de l_inf.")


# ------------------------------------------------------------------ 2. Refutacion de B* y las 5 estrategias
def calc_Pi(x, u0, chains):
    return sum(1 for s in range(1, x + 1) if (u0 + sum(1 for ch in chains if ch[0] >= s)) % 2 == 1)


def run_OF_origD(x, a0, u0, mi):
    K_f = a0 + u0 // 2
    free = sorted([x] * K_f + list(range(1, x)))
    spare = x if (u0 % 2 == 1) else None
    JO = max(mi) - 1
    nu = [0] + [sum(max(0, m - c) for m in mi) for c in range(1, JO + 1)]
    p = JO
    chains = []
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            break
        if spare is not None:
            f = [0] + [free[-(i + 1)] for i in range(p)]
            q = 0
            while q < p and nu[q + 1] >= f[q + 1]:
                q += 1
            ch = []
            if q >= 1:
                for i in range(1, q + 1):
                    ch.append(f[i])
                    nu[i] -= f[i]
                del free[len(free) - q:]
                spare = None
            for i in range(q + 1, p + 1):
                v = nu[i]
                ch.append(v)
                pos = bisect_left(free, v)
                del free[pos]
                if i == 1:
                    spare = None
                nu[i] = 0
            chains.append(tuple(ch))
            p = q
        else:
            f = [free[-(i + 1)] for i in range(p + 1)]
            q = 0
            while q < p and nu[q + 1] >= f[q + 1]:
                q += 1
            ch = []
            if q >= 1:
                for i in range(1, q + 1):
                    ch.append(f[i])
                    nu[i] -= f[i]
                del free[len(free) - (q + 1):]
                spare = f[0]
            for i in range(q + 1, p + 1):
                v = nu[i]
                ch.append(v)
                if i == 1:
                    pos1 = bisect_left(free, v)
                    del free[pos1]
                    pos2 = bisect_left(free, v)
                    spare = free[pos2]
                    del free[pos2]
                else:
                    pos = bisect_left(free, v)
                    del free[pos]
                nu[i] = 0
            chains.append(tuple(ch))
            p = q
    return chains


def parity_split_rescue(x, a0, u0, mi, me, verify_pve=False):
    bO = len(mi)
    bE = len(me)
    K = 2 * a0 + u0
    n = 2 * x + K
    ch_O, rem_free, spare, _ = tof.run_OF(x, a0, u0, mi, me, audit=True)
    ch_O = sorted(ch_O, key=lambda c: -c[0])
    rem_free = list(rem_free)
    splits = 0
    while calc_Pi(x, u0, ch_O) > bO:
        best = None
        for idx, ch in enumerate(ch_O):
            l1 = ch[0]
            l2 = ch[1] if len(ch) >= 2 else 0
            if l1 <= l2 + 1:
                continue
            v1 = max(l2 + 1, (l1 + 1) // 2)
            v2 = l1 - v1
            if v2 < 1:
                continue
            cand = ch_O[:idx] + [(v1,) + ch[1:], (v2,)] + ch_O[idx + 1:]
            pv = calc_Pi(x, u0, cand)
            if best is None or pv < best[0]:
                best = (pv, idx, v1, v2, cand)
        assert best is not None
        _, _, _, v2, ch_O = best
        pos = bisect_left(rem_free, v2)
        assert pos < len(rem_free)
        del rem_free[pos]
        if spare is not None and spare >= v2:
            spare = None
        else:
            pos2 = bisect_left(rem_free, v2)
            assert pos2 < len(rem_free)
            spare = rem_free[pos2]
            del rem_free[pos2]
        ch_O.sort(key=lambda c: -c[0])
        splits += 1
        assert splits <= 5
    Pi_new = calc_Pi(x, u0, ch_O)
    assert Pi_new <= bO
    k_eff = max(rem_free)
    r_eff = sum(1 for v in rem_free if v == k_eff)
    pres = {v for v in rem_free if v < k_eff}
    holes = [l for l in range(1, k_eff) if l not in pres]
    nu_E = tod.nu_from_ms(me)
    ok_e, ch_E, msg_e, _ = tod.run_original_D(k_eff, r_eff, holes, nu_E)
    assert ok_e and tod.verify_chains_C1_C2(k_eff, r_eff, holes, nu_E, ch_E), f"Ev_OrigD fallo: {msg_e}"
    assert sum(1 for ch in ch_E if ch[0] < x) <= bE
    if verify_pve:
        masas_sec = [2 * m + 1 for m in mi] + [2 * (m + 1) for m in me]
        pve = tof.construir_pve_P3(n, K, x, ch_E, ch_O, bO, bE)
        tof.verificar_pve_gruesa(pve, n, K, masas_sec)
    return splits, Pi_new, len(ch_O), len(ch_E)


def test_refutacion_y_rescate():
    print("\n[2] Refutacion de Conjetura B* (OE de dbic.py), OF, OF-OrigD y las 5 estrategias de bicolor.py en PG(2, 64):")
    q, np_deg, x, sec = 64, 32, 2016, 63
    testigos = [
        ("menor n (u0=16, a0=25)", 16, 25),
        ("mayor cociente (u0=19, a0=32)", 19, 32),
        ("l_inf completa (u0=21, a0=44)", 21, 44),
    ]
    for label, u0, a0 in testigos:
        K = 2 * a0 + u0
        n = 2 * x + K
        bO = u0 * sec
        mi = [np_deg] * bO
        me = [np_deg] * (a0 * sec) + [np_deg - 1] * ((q + 1 - u0 - a0) * sec)
        bE = len(me)
        slack_u = bO + 2 * bE
        assert K * x + x * (x - 1) == sum(m * m for m in mi) + sum(m * m + m for m in me)
        assert K >= 2 * (np_deg + 1)  # L0 es estrictamente de masa maxima (K >= 66 > 65, 64)

        (cO_oe, cE_oe), st_oe, _ = dbic.correr(x, K, mi, me, slack_u, orden="OE")
        assert st_oe == "ok"
        Pi_oe = calc_Pi(x, u0, cO_oe)
        assert Pi_oe > bO

        cO_of, _, _, _ = tof.run_OF(x, a0, u0, mi, me, audit=True)
        Pi_of = calc_Pi(x, u0, cO_of)
        assert Pi_of > bO

        cO_od = run_OF_origD(x, a0, u0, mi)
        Pi_od = calc_Pi(x, u0, cO_od)
        assert Pi_od > bO

        sp, Pi_res, nO_res, nE_res = parity_split_rescue(x, a0, u0, mi, me, verify_pve=True)
        print(f"  Testigo {label:30s}: K={K:3d}, n={n}, bO={bO:4d} | OE: Pi={Pi_oe} (nO={len(cO_oe)}) | OF: Pi={Pi_of} | OF-OrigD: Pi={Pi_od} -> FALSIFICA B*!")
        print(f"    Rescate OF-Par ({sp} particion): Pi={Pi_res:3d} <= bO={bO}, nO={nO_res}, nE={nE_res}, PVE gruesa de 2.016 pisos VERIFICADA!")

    print("\n[3] Censo en PG(2, 64) (grado n'=32) de todas las 118 fallas de OE/OF, las 5 estrategias de bicolor.py y rescate OF-Par:")
    ce_list = []
    fail_by_est = {est: [] for est in bicolor.ESTRATEGIAS}
    rescued = 0
    for u0 in range(1, 35):
        bO = u0 * sec
        if bO >= x:
            continue
        for a0 in range(max(1, (2 * (np_deg + 1) - u0 + 1) // 2), q + 2 - u0):
            K = 2 * a0 + u0
            mi = [np_deg] * bO
            me = [np_deg] * (a0 * sec) + [np_deg - 1] * ((q + 1 - u0 - a0) * sec)
            cO_of, _, _, _ = tof.run_OF(x, a0, u0, mi)
            Pi_of = calc_Pi(x, u0, cO_of)
            if Pi_of <= bO:
                continue
            ce_list.append((u0, a0, K, bO, Pi_of))
            # Verificar OE y las 5 estrategias de bicolor.py
            for est in bicolor.ESTRATEGIAS:
                sis, _ = bicolor.sistema_bicolor(x, K, mi, me, est)
                if sis is None or calc_Pi(x, u0, sis[0]) > bO:
                    Pi_e = None if sis is None else calc_Pi(x, u0, sis[0])
                    fail_by_est[est].append((u0, a0, K, bO, Pi_e))
            # Verificar rescate OF-Par + Ev_OrigD en todos los 118!
            sp, Pi_r, _, _ = parity_split_rescue(x, a0, u0, mi, me, verify_pve=False)
            assert Pi_r <= bO
            rescued += 1

    assert len(ce_list) == 118
    assert len(fail_by_est["OE"]) == 118
    assert rescued == 118
    full_cnt = sum(1 for (u0, a0, _, _, _) in ce_list if u0 + a0 == 65)
    print(f"  Total contraejemplos reales en PG(2, 64) (n'=32): {len(ce_list)} (de ellos {full_cnt} con l_inf completa u0+a0=65).")
    for est in bicolor.ESTRATEGIAS:
        ex = fail_by_est[est][0]
        print(f"    Estrategia {est:7s}: {len(fail_by_est[est]):3d} fallas de (B3*) (ej. u0={ex[0]}, a0={ex[1]}, K={ex[2]}, bO={ex[3]}, Pi={ex[4]})")
    print(f"  Rescate OF-Par + Ev_OrigD + (B3*) + nE<=bE: {rescued}/{len(ce_list)} rescatados con exito!")


if __name__ == "__main__":
    verificar_arco_denniston_pg264()
    test_refutacion_y_rescate()
    print("\nTODOS LOS CONTROLES DE LA REFUTACION DE CONJETURA B* Y RESCATE OF-PAR PASARON SIN ERRORES.")
