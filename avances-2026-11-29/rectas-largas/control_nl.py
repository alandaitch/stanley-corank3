# Controles independientes para TEOREMA_NL.md:
# 1. Las 4 geometrías abiertas de 8 puntos (8_36, 8_45, 8_53, 8_61) + verificación de Hilbert y pureza.
# 2. Teorema F3-largo (triángulo Δ_M): árboles profundos (prof. 3, grado 3), bosques disconexos y puntos aislados.
# 3. Teorema E-largo: haces de t rectas largas por un punto + genéricos (incluye (3,4,0), (4,4,0), (3,5,0)).
# 4. Teorema DS-largo: estrellas dobles de rectas largas.
# 5. Teorema G3: grillas 3 x b (b = 3, 4, 5, 6).
# 6. Teorema PP-largo: bosque lineal de rectas largas + ternas arbitrarias con punto privado.
import random, sys, time
from fractions import Fraction as F
from math import lcm
import rl

OPEN4 = {
    '8_36': [(0, 6, 7), (1, 2, 7), (1, 5, 6), (2, 4, 6), (3, 4, 5, 7)],
    '8_45': [(0, 1, 7), (0, 5, 6), (1, 4, 6), (2, 3, 6, 7), (3, 4, 5)],
    '8_53': [(0, 3, 7), (0, 5, 6), (1, 3, 6), (1, 4, 5), (2, 3, 5), (2, 4, 6, 7)],
    '8_61': [(0, 3, 6), (0, 4, 5, 7), (1, 2, 6, 7), (1, 3, 5), (2, 3, 4)],
}

REAL4 = {
    '8_36': [(501, 165), (169, 166), (2, 167), (-502, -2), (-168, -2), (-167, -2), (1, 501), (-166, -2)],
    '8_45': [(127546, 56386), (91388, 73677), (-115630, 18242), (-91388, 18242),
             (-18252, 74087), (-35543, 88453), (-73687, 18242), (53244, 18242)],
    '8_53': [(2, -334), (335, -333), (-169, -335), (-165, -332),
             (-168, -335), (-166, 335), (-167, -335), (-166, -335)],
    '8_61': [(-169, -334), (169, -167), (2, -166), (0, 168),
             (-168, -334), (-167, -334), (2, -165), (-165, -334)],
}

def check_open4():
    rng = random.Random(2026)
    for name in ['8_36', '8_45', '8_53', '8_61']:
        lines = OPEN4[name]
        ap = REAL4[name]
        ok = rl.cell_criterion(ap, 8, lines)
        assert ok, f'Fallo criterio de celdas en {name}'
        weights = [[1] * 8] + [[rng.randint(1, 3) for _ in range(8)] for _ in range(5)]
        for w in weights:
            hg, pure = rl.gamma(ap, w)
            hn = rl.hvec(8, lines, w)
            assert pure and hg == hn, f'Fallo Hilbert/pureza en {name} w={w}'
        print(f'ok {name}: cell_criterion=True, Hilbert y pureza en 6 vectores de pesos', flush=True)

def check_f3_largo():
    """Construcción del triángulo Δ_M en bosques de rectas largas con grado <= 3 + puntos aislados."""
    NEG_ED = [(-1, 0), (0, -1), (1, 1)]

    def project(px, py, d, M):
        if d == 0:
            return ((py - 2 * M) / 2, py)
        elif d == 1:
            return (px, (px - 2 * M) / 2)
        else:
            R = M - (px + py) / 2
            return (px + R, py + R)

    def build_forest(M, comp_specs, n_iso, rng):
        # comp_specs: lista de árboles; cada árbol es una lista de (depth, parent_local, dir, size)
        ap = []
        lines = []
        used = []
        M_f = F(M)

        def add_line(parent, d, size, eps_scale):
            assert d not in used[parent]
            px, py = ap[parent]
            cx, cy = project(px, py, d, M_f)
            used[parent].add(d)
            epss = sorted(F(rng.randint(1, 900), 1) * eps_scale for _ in range(size - 1))
            for j in range(1, len(epss)):
                if epss[j] <= epss[j - 1]:
                    epss[j] = epss[j - 1] + eps_scale
            L = [parent]
            for eps in epss:
                ap.append((cx + eps * NEG_ED[d][0], cy + eps * NEG_ED[d][1]))
                used.append({d})
                L.append(len(ap) - 1)
            lines.append(tuple(L))
            return L[1:]

        for spec in comp_specs:
            # Raíz en el interior de Δ_M (en [-M/4, M/4]^2)
            r_idx = len(ap)
            ap.append((F(rng.randint(-M // 4, M // 4), 1), F(rng.randint(-M // 4, M // 4), 1)))
            used.append(set())
            # Construir por niveles: spec = [(depth, node_selector, size)]
            by_depth = {0: [r_idx]}
            for depth, branches in spec:
                by_depth[depth] = []
                eps_scale = F(1, 10 ** (4 * (depth - 1)))
                for p_pos, size in branches:
                    p = by_depth[depth - 1][p_pos]
                    free_d = [d for d in (0, 1, 2) if d not in used[p]]
                    assert free_d
                    d = free_d[0]
                    by_depth[depth].extend(add_line(p, d, size, eps_scale))

        for _ in range(n_iso):
            ap.append((F(rng.randint(-M // 4, M // 4), 1), F(rng.randint(-M // 4, M // 4), 1)))
            used.append(set())

        den = 1
        for x, y in ap:
            den = lcm(den, x.denominator, y.denominator)
        ap_int = [(int(x * den), int(y * den)) for x, y in ap]
        return ap_int, lines

    rng = random.Random(31415)
    # Caso 1: árbol de profundidad 3 con todas las rectas de tamaño 4..5 y grado 3 en nodos internos
    spec_deep = [
        (1, [(0, 4), (0, 4), (0, 5)]),
        (2, [(0, 4), (0, 4), (1, 4), (3, 4), (3, 5), (6, 4)]),
        (3, [(0, 4), (0, 4), (5, 4), (10, 5)]),
    ]
    ap1, lines1 = build_forest(10**9, [spec_deep], 2, rng)
    assert rl.cell_criterion(ap1, len(ap1), lines1)
    print(f'ok F3-largo árbol prof.3 + 2 aislados: m={len(ap1)} rectas={len(lines1)}', flush=True)

    # Caso 2: bosque disconexo de 3 componentes de rectas largas + 3 puntos aislados
    spec_c1 = [(1, [(0, 4), (0, 5)]), (2, [(0, 4), (1, 4)])]
    spec_c2 = [(1, [(0, 4), (0, 4), (0, 4)]), (2, [(0, 4), (3, 4)])]
    spec_c3 = [(1, [(0, 5)]), (2, [(0, 4), (1, 4)])]
    ap2, lines2 = build_forest(10**9, [spec_c1, spec_c2, spec_c3], 3, rng)
    assert rl.cell_criterion(ap2, len(ap2), lines2)
    print(f'ok F3-largo bosque 3 comp. + 3 aislados: m={len(ap2)} rectas={len(lines2)}', flush=True)

    # Caso 3: caso chico (árbol 2 rectas de 4 + 1 de 4 en prof. 2 = 10 pts) con Hilbert exacto en pesos!
    spec_sm = [(1, [(0, 4), (0, 4)]), (2, [(0, 4)])]
    ap3, lines3 = build_forest(10**6, [spec_sm], 0, rng)
    assert rl.cell_criterion(ap3, len(ap3), lines3)
    for w in [[1] * len(ap3), [1, 2, 1, 3, 1, 2, 1, 1, 2, 1]]:
        hg, pure = rl.gamma(ap3, w)
        hn = rl.hvec(len(ap3), lines3, w)
        assert pure and hg == hn
    print(f'ok F3-largo chico (m={len(ap3)}): criterio de celdas + Hilbert y pureza en pesos', flush=True)

def check_e_largo():
    """Haces de t rectas largas por un punto + g puntos genéricos."""
    for sizes, g in [([4, 4, 4], 0), ([4, 4, 4, 4], 0), ([5, 5, 5], 0), ([4, 5, 3, 6], 2), ([4, 4, 4, 4, 4], 3)]:
        lines = []
        cur = 1
        for k in sizes:
            lines.append(tuple([0] + list(range(cur, cur + k - 1))))
            cur += k - 1
        m = cur + g
        t = len(sizes)
        H = max(sizes) + 2
        S = (t + 2) * H + g + 10
        ap = [(0, 0)]
        for idx, k in enumerate(sizes, start=1):
            M_m = (t + 1 - idx) * H
            for j in range(1, k):
                ap.append((-S * idx, M_m + j))
        top_y = (t + 2) * H + 10 * g + 5
        for r in range(1, g + 1):
            ap.append((r * 7, top_y - r * 3))
        assert rl.cell_criterion(ap, m, lines)
        if m <= 10:
            for w in [[1] * m, [1 + (i % 3) for i in range(m)]]:
                hg, pure = rl.gamma(ap, w)
                hn = rl.hvec(m, lines, w)
                assert pure and hg == hn
        print(f'ok E-largo sizes={sizes} g={g} (m={m})', flush=True)

def check_ds_largo():
    """Estrellas dobles de rectas largas."""
    for k0, s0, s1 in [(4, [4, 4], [4, 4]), (4, [4, 4, 4], [4, 4, 4]), (5, [4, 5, 3], [5, 4, 6])]:
        lines = [tuple(range(k0))]
        cur = k0
        for k in s0:
            lines.append(tuple([0] + list(range(cur, cur + k - 1))))
            cur += k - 1
        for k in s1:
            lines.append(tuple([1] + list(range(cur, cur + k - 1))))
            cur += k - 1
        m = cur
        B, S = 200000, 50000
        ap = [(B, 0), (0, B)] + [(-j * 1000, -j * 1000) for j in range(1, k0 - 1)]
        for idx, k in enumerate(s0, start=1):
            M = (len(s0) + 1 - idx) * 100
            for j in range(1, k):
                ap.append((B - (M + j), -S * idx - (M + j)))
        for idx, k in enumerate(s1, start=1):
            M = (len(s1) + 1 - idx) * 100
            for j in range(1, k):
                ap.append((-S * idx - (M + j), B - (M + j)))
        assert rl.cell_criterion(ap, m, lines)
        print(f'ok DS-largo k0={k0} s0={s0} s1={s1} (m={m})', flush=True)

def check_g3():
    """Grillas 3 x b para b = 3, 4, 5, 6."""
    for b in [3, 4, 5, 6]:
        m = 3 * b
        lines = [tuple(range(0, b)), tuple(range(b, 2 * b)), tuple(range(2 * b, 3 * b))] + \
                [(j, b + j, 2 * b + j) for j in range(b)]
        xs = [4 ** j for j in range(1, b + 1)]
        ys = [-(4 ** j) for j in range(1, b + 1)]
        gs = [2 * (4 ** j) for j in range(1, b + 1)]
        R = 3 * max(gs) + 10
        ap = [(R, ys[j]) for j in range(b)] + [(xs[j], R) for j in range(b)] + [(gs[j] - R, -R) for j in range(b)]
        assert rl.cell_criterion(ap, m, lines)
        if b <= 4:
            hg, pure = rl.gamma(ap, [1] * m)
            hn = rl.hvec(m, lines, [1] * m)
            assert pure and hg == hn
        print(f'ok G3 grilla 3x{b} (m={m})', flush=True)

def check_pp_largo():
    """Bosque lineal de rectas largas con k-2 puntos privados + ternas arbitrarias con punto privado."""
    f = 5
    S = [3 ** i for i in range(f)]
    ap = [(F(S[i]), -F(S[i])) for i in range(f)]
    lines = []
    cur = f
    t_cnt = 1
    for (a, b), k in [((0, 1), 5), ((1, 2), 4), ((2, 3), 4), ((3, 4), 5)]:
        pts = [a, b]
        for _ in range(k - 2):
            T = F(t_cnt, 100)
            t_cnt += 1
            ap.append((F(S[a]) - T, -F(S[b]) - T))
            pts.append(cur)
            cur += 1
        lines.append(tuple(pts))
    for a in range(f):
        for b in range(a + 2, f):
            T = F(t_cnt, 100)
            t_cnt += 1
            ap.append((F(S[a]) - T, -F(S[b]) - T))
            lines.append((a, b, cur))
            cur += 1
    ap_int = [(int(x * 100), int(y * 100)) for x, y in ap]
    assert rl.cell_criterion(ap_int, cur, lines)
    print(f'ok PP-largo m={cur} rectas={len(lines)} (4 rectas largas + 6 ternas completas sobre K5)', flush=True)

def main():
    t0 = time.time()
    check_open4()
    check_f3_largo()
    check_e_largo()
    check_ds_largo()
    check_g3()
    check_pp_largo()
    print(f'TODOS LOS CONTROLES OK ({time.time()-t0:.2f}s)', flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())
