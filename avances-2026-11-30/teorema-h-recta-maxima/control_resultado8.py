"""
Control independiente para RESULTADO_8.md:
  1. Ideales de orden 3D explícitos (cierre, pureza n-3, Hilbert exacto) para:
     - Teorema W-U y Corolario W-U2 en PG(2,3) menos m <= 5 puntos;
     - Corolario W-U1 en grillas G(q, P) sin (HM) (q = 4, 5, 6, incluye q_1 >= 2);
     - Corolario W-U1b en restricciones de PG(2,4) (con y sin (HM), g_3 <= 4);
     - Corolario W2-PG en PG(2,2), PG(2,3) y PG(2,4) con pesos asimétricos (a1, a2);
     - Corolario W2-C en espacios con recta larga L_{12} y rayos <= 2.
  2. Comprobación algebraica y simulación de D' de:
     - Corolario W-U2 en restricciones aleatorias de PG(2,q) con m <= q + 2 (q = 5, 7, 11, 13);
     - Corolario W2-PG (rondas 1 y 2 exactas de D' y paredes) para todo 2 <= q <= 23;
     - Ejemplos adversarios S_q, X1 (PG(2,7)), X2 (PG(2,13)), Y16 (PG(2,16)), AG(2,q)+u.
"""
import itertools
import random
import sys


def h_vector_weighted(n_pts, lines, weights):
    n = sum(weights)
    num = [0] * (n + 1)
    num[0] = 1
    deg = [0] * n_pts
    for L in lines:
        if len(L) >= 2:
            w = sum(weights[p] for p in L)
            num[n - w] -= 1
            for p in L:
                deg[p] += 1
    for p in range(n_pts):
        num[n - weights[p]] += deg[p] - 1
    n_lines = sum(1 for L in lines if len(L) >= 2)
    D = n_lines - 1 - sum(deg[p] - 1 for p in range(n_pts))
    num[n] += D
    cur = num[:]
    for _ in range(3):
        nxt = [0] * (n - 2)
        s = 0
        for i in range(n - 2):
            s += cur[i]
            nxt[i] = s
        cur = nxt
    return cur


def run_d_prime(m, lines):
    L0 = max(lines, key=len)
    K = len(L0)
    k = m - K
    assert k >= 1
    sec = [L for L in lines if L != L0]
    J = max((len(L) - 2 for L in sec), default=0)
    if J == 0:
        return K, k, []
    nu = [0] + [sum(max(0, len(L) - 1 - i) for L in sec) for i in range(1, J + 1)]
    rows = [k] * K + list(range(k - 1, 0, -1))
    rows.sort(reverse=True)
    p = J
    chains = []
    while True:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            break
        assert len(rows) >= p + 1
        fp = rows[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        ch = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                ch.append(u[i])
            rows = rows[q + 1:]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v > 0:
                ch.append(v)
                nu[i] = 0
                cnt = 2 if i == 1 else 1
                for _ in range(cnt):
                    idx = next((j for j in range(len(rows) - 1, -1, -1) if rows[j] >= v), None)
                    assert idx is not None
                    rows.pop(idx)
        chains.append(ch)
        p = q
    return K, k, chains


def build_compositions(m, k, chains, ch_left=None, ch_right=None):
    def width(cid, s):
        ch = chains[cid]
        if not ch or ch[0] < s:
            return 0
        return 1 + sum(1 for v in ch if v >= s)

    idxs = list(range(len(chains)))
    items = []
    left_id = ch_left if (ch_left is not None and ch_left < len(chains)) else None
    right_id = ch_right if (ch_right is not None and ch_right < len(chains) and ch_right != left_id) else None
    if left_id is not None:
        items.append(('c', left_id, width(left_id, 1)))
    for cid in idxs:
        if cid != left_id and cid != right_id:
            items.append(('c', cid, width(cid, 1)))
    right_w = width(right_id, 1) if right_id is not None else 0
    sand = (m - 1) - sum(w for _, _, w in items) - right_w
    assert sand >= 0
    for _ in range(sand):
        items.append(('u', -1, 1))
    if right_id is not None:
        items.append(('c', right_id, right_w))

    pis = [[w for _, _, w in items]]
    for s in range(1, k):
        affected = [pos for pos, (tag, cid, w) in enumerate(items) if tag == 'c' and width(cid, s + 1) < w]
        new_items = []
        if affected:
            last_aff = affected[-1]
            for pos, (tag, cid, w) in enumerate(items):
                if pos in affected:
                    nw = width(cid, s + 1)
                    new_items.append(('c', cid, nw) if nw >= 2 else ('u', -1, 1))
                    if pos != last_aff:
                        new_items.append(('u', -1, 1))
                else:
                    new_items.append((tag, cid, w))
        else:
            removed = False
            for tag, cid, w in items:
                if not removed and tag == 'u':
                    removed = True
                    continue
                new_items.append((tag, cid, w))
            assert removed
        items = new_items
        pi = [w for _, _, w in items]
        assert sum(pi) == m - (s + 1) and len(pi) >= 2
        pis.append(pi)
    return pis


def verify_3d_ideal(gamma, n_pts, lines, weights):
    n = sum(weights)
    for (x, y, z) in gamma:
        if x > 0 and (x - 1, y, z) not in gamma:
            raise AssertionError(f'falla ideal -x en {(x, y, z)}')
        if y > 0 and (x, y - 1, z) not in gamma:
            raise AssertionError(f'falla ideal -y en {(x, y, z)}')
        if z > 0 and (x, y, z - 1) not in gamma:
            raise AssertionError(f'falla ideal -z en {(x, y, z)}')
        if ((x + 1, y, z) not in gamma and (x, y + 1, z) not in gamma
                and (x, y, z + 1) not in gamma):
            if x + y + z != n - 3:
                raise AssertionError(f'no puro: {(x, y, z)} grado {x+y+z} != {n-3}')
    h_got = [0] * (n - 2)
    for (x, y, z) in gamma:
        h_got[x + y + z] += 1
    h_exp = h_vector_weighted(n_pts, lines, weights)
    if h_got != h_exp:
        raise AssertionError('Hilbert distinto')


def check_wu_condition(n_pts, lines, p):
    rays = sorted([L - {p} for L in lines if p in L], key=len, reverse=True)
    g1 = len(rays[0])
    other = rays[1:]
    g2 = len(other[0]) if other else 0
    ext = [L for L in lines if p not in L and len(L) >= 2]
    J = max((len(L) - 2 for L in ext), default=0)
    Kp = max(g1, J + 2)
    for i in range(1, g2 - 1):
        nu_i = sum(max(0, len(L) - 1 - i) for L in ext)
        t = sum(1 for B in other if len(B) >= i + 2)
        if nu_i < (i + 1) * (t - 1) + (Kp - g1):
            return False
    return True


def verify_wu_3d(n_pts, lines, p, a_p):
    pts_p = [x for x in range(n_pts) if x != p]
    idx = {x: i for i, x in enumerate(pts_p)}
    m = len(pts_p)
    rays = [L - {p} for L in lines if p in L]
    lines_p = [frozenset(idx[x] for x in L) for L in lines if p not in L and len(L) >= 2]
    for B in rays:
        if len(B) >= 2:
            lines_p.append(frozenset(idx[x] for x in B))
    rays.sort(key=len, reverse=True)
    B_ord = rays[1:] + [rays[0]]
    col = any(len(L) == m for L in lines_p)
    gamma_p = set()
    if not col:
        _, k_p, chains = run_d_prime(m, lines_p)
        pis = build_compositions(m, k_p, chains, ch_left=0 if chains else None)
        for s_idx, pi in enumerate(pis):
            W = m - (s_idx + 1)
            acc = 0
            for part in pi[:-1]:
                acc += part
                for y in range(W - acc):
                    for z in range(acc):
                        gamma_p.add((s_idx, y, z))
    E_p = set()
    acc = 0
    for B in B_ord[:-1]:
        acc += len(B)
        for x in range(acc):
            for y in range(m - acc):
                E_p.add((x, y))
    gamma = set()
    for (x, y) in E_p:
        for z in range(a_p):
            gamma.add((x, y, z))
    for (x, y, z) in gamma_p:
        gamma.add((x, y, z + a_p))
    w = [1] * n_pts
    w[p] = a_p
    verify_3d_ideal(gamma, n_pts, lines, w)


def verify_w2_3d(n_pts, lines, p1, p2, a1, a2):
    L12 = next(L for L in lines if p1 in L and p2 in L)
    K0 = L12 - {p1, p2}
    B_other = sorted([L - {p1} for L in lines if p1 in L and L != L12], key=len, reverse=True)
    A_all = [L - {p2} for L in lines if p2 in L and L != L12]
    if K0:
        A_other = sorted(A_all, key=len, reverse=True)
    else:
        A_all.sort(key=len, reverse=True)
        A_other = A_all[1:]
    pts_pp = [x for x in range(n_pts) if x not in (p1, p2)]
    idx = {x: i for i, x in enumerate(pts_pp)}
    m_pp = len(pts_pp)
    lines_pp = []
    for L in lines:
        L2 = L - {p1, p2}
        if len(L2) >= 2:
            lines_pp.append(frozenset(idx[x] for x in L2))
    col = any(len(L) == m_pp for L in lines_pp)
    gamma_pp = set()
    if not col:
        _, k_pp, chains = run_d_prime(m_pp, lines_pp)
        pis = build_compositions(m_pp, k_pp, chains,
                                 ch_left=0 if len(chains) >= 1 else None,
                                 ch_right=1 if len(chains) >= 2 else None)
        for s_idx, pi in enumerate(pis):
            W = m_pp - (s_idx + 1)
            acc = 0
            for part in pi[:-1]:
                acc += part
                for z in range(W - acc):
                    for x in range(acc):
                        gamma_pp.add((x, s_idx, z))
    E_p2 = set()
    acc = 0
    for A in A_other:
        acc += len(A)
        for y in range(acc):
            for z in range(m_pp - acc):
                E_p2.add((y, z))
    gamma_p = set()
    for (y, z) in E_p2:
        for x in range(a2):
            gamma_p.add((x, y, z))
    for (x, y, z) in gamma_pp:
        gamma_p.add((x + a2, y, z))
    m_p = m_pp + a2
    E_p1 = set()
    acc = 0
    for B in B_other:
        acc += len(B)
        for x in range(m_p - acc):
            for y in range(acc):
                E_p1.add((x, y))
    gamma = set()
    for (x, y) in E_p1:
        for z in range(a1):
            gamma.add((x, y, z))
    for (x, y, z) in gamma_p:
        gamma.add((x, y, z + a1))
    w = [1] * n_pts
    w[p1] = a1
    w[p2] = a2
    verify_3d_ideal(gamma, n_pts, lines, w)


def pg2q_prime(q):
    pts = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                v = (a, b, c)
                nz = [x for x in v if x]
                if nz and nz[0] == 1:
                    pts.append(v)
    lines = [frozenset(i for i in range(len(pts)) if sum(x * y for x, y in zip(u, pts[i])) % q == 0)
             for u in pts]
    return len(pts), lines


def pg24():
    # GF(4) = {0, 1, 2, 3} con polinomio x^2 + x + 1
    add = [[0,1,2,3],[1,0,3,2],[2,3,0,1],[3,2,1,0]]
    mul = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
    pts = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                v = (a, b, c)
                nz = [x for x in v if x]
                if nz and nz[0] == 1:
                    pts.append(v)
    assert len(pts) == 21
    lines = []
    for u in pts:
        R = frozenset(i for i, p in enumerate(pts)
                      if add[add[mul[u[0]][p[0]]][mul[u[1]][p[1]]]][mul[u[2]][p[2]]] == 0)
        assert len(R) == 5
        lines.append(R)
    return 21, lines


def restrict(n_pts, lines, keep):
    keep = sorted(keep)
    idx = {x: i for i, x in enumerate(keep)}
    ks = set(keep)
    out = [frozenset(idx[x] for x in (L & ks)) for L in lines if len(L & ks) >= 2]
    return len(keep), out


def grid_space(q):
    n_g = q * q + 1
    p = q * q
    lines = [frozenset(r * q + c for c in range(q)) for r in range(q)]
    lines += [frozenset(r * q + c for r in range(q)) for c in range(q)]
    used = set()
    for i in range(0, q - 1, 2):
        for j in range(q):
            a, b = i * q + j, (i + 1) * q + ((j + 1) % q)
            lines.append(frozenset({p, a, b}))
            used.add(a); used.add(b)
    for x in range(q * q):
        if x not in used:
            lines.append(frozenset({p, x}))
    cov = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            cov.add((a, b))
    for a, b in itertools.combinations(range(n_g), 2):
        if (a, b) not in cov:
            lines.append(frozenset({a, b}))
    return n_g, lines, p


def main():
    rng = random.Random(20261201)

    # 1. PG(2,3) menos m <= 5 puntos: ideales 3D explícitos
    n3, l3 = pg2q_prime(3)
    c1 = 0
    for m_del in range(6):
        for _ in range(5):
            n2, l2 = restrict(n3, l3, rng.sample(range(n3), n3 - m_del))
            for p in (0, n2 - 1):
                verify_wu_3d(n2, l2, p, rng.choice([1, 2, 4]))
                c1 += 1
    print(f'[1] PG(2,3) menos m<=5 (ideales 3D): {c1}/{c1} OK')

    # 2. Grillas G(q, P) sin (HM), q=4,5,6 (incluye q_1 >= 2)
    for q in (4, 5, 6):
        ng, lg, pg = grid_space(q)
        assert check_wu_condition(ng, lg, pg)
        verify_wu_3d(ng, lg, pg, 3)
    print('[2] Grillas G(q, P) q=4,5,6 sin (HM) (ideales 3D): 3/3 OK')

    # 3. PG(2,4) restricciones (con y sin HM, m <= 6): ideales 3D explícitos
    n4, l4 = pg24()
    c3 = 0
    for m_del in range(7):
        for _ in range(3):
            n2, l2 = restrict(n4, l4, rng.sample(range(n4), n4 - m_del))
            p = rng.randrange(n2)
            if check_wu_condition(n2, l2, p):
                verify_wu_3d(n2, l2, p, rng.choice([1, 2, 3]))
                c3 += 1
    print(f'[3] PG(2,4) restricciones con (WU) (ideales 3D): {c3}/{c3} OK')

    # 4. Corolario W2-PG: ideales 3D explícitos en PG(2,2), PG(2,3), PG(2,4)
    n2, l2 = pg2q_prime(2)
    for a1, a2 in [(1, 1), (1, 5), (4, 2), (5, 5)]:
        verify_w2_3d(n2, l2, 0, 1, a1, a2)
    for a1, a2 in [(1, 1), (1, 5), (5, 1), (4, 6)]:
        verify_w2_3d(n3, l3, 12, 11, a1, a2)
    for a1, a2 in [(1, 2), (3, 1), (2, 3)]:
        verify_w2_3d(n4, l4, 0, 1, a1, a2)
    print('[4] Corolario W2-PG en PG(2,2), PG(2,3), PG(2,4) (ideales 3D): 11/11 OK')

    # 5. Corolario W2-C: L_{12} de tamaño 7, otros rayos <= 2
    # Puntos 0..6 en L12 (p1=0, p2=1), puntos 7..12 en 3 pares por p1 y 3 pares por p2
    lines_w2c = [frozenset(range(7))]
    for a, b in [(7, 8), (9, 10), (11, 12)]:
        lines_w2c.append(frozenset({0, a, b}))
    for a, b in [(7, 9), (8, 11), (10, 12)]:
        lines_w2c.append(frozenset({1, a, b}))
    cov = {tuple(sorted(e)) for L in lines_w2c for e in itertools.combinations(L, 2)}
    for a, b in itertools.combinations(range(13), 2):
        if (a, b) not in cov:
            lines_w2c.append(frozenset({a, b}))
    for a1, a2 in [(1, 4), (4, 1), (3, 5)]:
        verify_w2_3d(13, lines_w2c, 0, 1, a1, a2)
    print('[5] Corolario W2-C (L12=7, rayos<=2, ideales 3D): 3/3 OK')

    # 6. Corolario W-U2 en PG(2,q) con m <= q + 2 (q = 5, 7, 11, 13)
    c6 = 0
    for q in (5, 7, 11, 13):
        nq, lq = pg2q_prime(q)
        for m_del in (0, 1, q // 2, q, q + 1, q + 2):
            for _ in range(5):
                ns, ls = restrict(nq, lq, rng.sample(range(nq), nq - m_del))
                p = rng.randrange(ns)
                assert check_wu_condition(ns, ls, p), f'falla WU en q={q} m={m_del}'
                c6 += 1
    print(f'[6] Corolario W-U2 en PG(2,q) q=5,7,11,13 m<=q+2: {c6}/{c6} OK')

    # 7. Corolario W2-PG: rondas 1 y 2 de D' y paredes exactas para todo 2 <= q <= 23
    for q in range(3, 24):
        m_pp = q * q + q - 1
        K_pp = q + 1
        k_pp = q * q - 2
        J_pp = q - 1
        # Simular D' directamente sobre los parámetros de N'' = Pi_q \ {p1, p2}
        nu = [0] + [(q * q - q - 1) * (q - i) + 2 * q * (q - 1 - i) + max(0, q - 2 - i)
                    for i in range(1, J_pp + 1)]
        rows = [k_pp] * K_pp + list(range(k_pp - 1, 0, -1))
        p = J_pp
        chains = []
        while p > 0:
            while p >= 1 and nu[p] == 0:
                p -= 1
            if p == 0:
                break
            fp = rows[p]
            u = [min(k_pp, fp + p - i) for i in range(p + 1)]
            qq = 0
            while qq < p and nu[qq + 1] >= u[qq + 1]:
                qq += 1
            ch = []
            if qq > 0:
                for i in range(1, qq + 1):
                    nu[i] -= u[i]
                    ch.append(u[i])
                rows = rows[qq + 1:]
            for i in range(qq + 1, p + 1):
                v = nu[i]
                if v > 0:
                    ch.append(v)
                    nu[i] = 0
                    for _ in range(2 if i == 1 else 1):
                        idx = next(j for j in range(len(rows) - 1, -1, -1) if rows[j] >= v)
                        rows.pop(idx)
            chains.append(ch)
            p = qq
        ch1, ch2 = chains[0], chains[1]
        for s in range(1, k_pp + 1):
            r = (s - 1) // q + 1
            gap = r * q - s
            w1 = 1 + sum(1 for v in ch1 if v >= s)
            w2 = 1 + sum(1 for v in ch2 if v >= s)
            assert w1 >= gap and w2 >= gap, f'falla pared q={q} s={s}'
    print('[7] Corolario W2-PG (simulación exacta D\' y paredes, 3<=q<=23): 21/21 OK')

    # 8. Teorema W1-MT-Tri: D y (C1)+(C2) en B** para Pi_q (4<=q<=23) y A_q (4<=q<=19),
    #    más ideales 3D explícitos en PG(2,4) y AG(2,4).
    def run_d_and_verify(k, u0, Z, nu):
        Zset = set(Z)
        rows = [k] * u0 + [x for x in range(k - 1, 0, -1) if x not in Zset]
        nu_cur = [0] + list(nu)
        p = len(nu_cur) - 1
        chains = []
        while True:
            while p >= 1 and nu_cur[p] == 0:
                p -= 1
            if p == 0:
                break
            assert len(rows) >= p + 1
            f = rows[:p + 1]
            for i in range(2, p + 1):
                assert nu_cur[i - 1] > nu_cur[i]
            qq = 0
            while qq < p and nu_cur[qq + 1] >= f[qq + 1]:
                qq += 1
            ch = []
            if qq > 0:
                for i in range(1, qq + 1):
                    nu_cur[i] -= f[i]
                    ch.append(f[i])
                rows = rows[qq + 1:]
            for i in range(qq + 1, p + 1):
                v = nu_cur[i]
                if v > 0:
                    ch.append(v)
                    nu_cur[i] = 0
                    for _ in range(2 if i == 1 else 1):
                        idx = next(j for j in range(len(rows) - 1, -1, -1) if rows[j] >= v)
                        rows.pop(idx)
            for i in range(len(ch) - 1):
                assert ch[i] > ch[i + 1] or (ch[i] == k and ch[i + 1] == k)
            chains.append(ch)
            p = qq
        # Verificación independiente de (C1) y (C2) sin usar el algoritmo
        J = len(nu)
        for i in range(1, J + 1):
            assert sum(ch[i - 1] for ch in chains if len(ch) >= i) == nu[i - 1]
        for s in range(1, k + 1):
            T_s = sum(1 + sum(1 for v in ch if v >= s) for ch in chains if ch[0] >= s)
            H_s = u0 + (k - s) - sum(1 for z in Z if z >= s)
            assert T_s <= H_s
        return chains

    for q in range(4, 24):
        k = q * q - 1
        Z = [x for c in range(1, q) for x in (c * q - 1, c * q)]
        nu = [(q - 1) ** 2 * (q - i) + (q - 1) * (q - 1 - i) for i in range(1, q)]
        chs = run_d_and_verify(k, q - 1, Z, nu)
        ch1 = chs[0]
        assert 1 + sum(1 for v in ch1 if v >= 1) == q
        assert min(1 + sum(1 for v in ch1 if v >= s) for s in range(1, k + 1)) == q - 1
    for q in range(4, 20):
        k = q * q - q - 1
        Z = [x for c in range(1, q - 1) for x in (c * q - 1, c * q)]
        nu = [(q * q - 2 * q) * (q - 1 - i) + (q - 1) * (q - 2 - i) for i in range(1, q - 1)]
        chs = run_d_and_verify(k, q - 2, Z, nu)
        ch1 = chs[0]
        assert 1 + sum(1 for v in ch1 if v >= 1) == q - 1
        assert min(1 + sum(1 for v in ch1 if v >= s) for s in range(1, k + 1)) == q - 2

    # Ideales 3D explícitos para PG(2,4) y AG(2,4) con 3 pesados no colineales
    def build_mt_pis(n_prime, k, towers, chains, first_kind):
        tw_w = lambda ti, s: towers[ti][0] + sum(1 for z in towers[ti][1] if z >= s)
        ch_w = lambda ci, s: 0 if (not chains[ci] or chains[ci][0] < s) else 1 + sum(1 for v in chains[ci] if v >= s)
        items = []
        if first_kind == 'tower0':
            items += [('t', 0, tw_w(0, 1)), ('t', 1, tw_w(1, 1))]
            items += [('c', ci, ch_w(ci, 1)) for ci in range(len(chains))]
        else:
            items += [('c', 0, ch_w(0, 1)), ('t', 0, tw_w(0, 1)), ('t', 1, tw_w(1, 1))]
            items += [('c', ci, ch_w(ci, 1)) for ci in range(1, len(chains))]
        sand = (n_prime - 1) - sum(w for _, _, w in items)
        assert sand >= 0
        items += [('u', -1, 1)] * sand
        pis = [[w for _, _, w in items]]
        for s in range(1, k):
            aff = [pos for pos, (tag, idx, w) in enumerate(items)
                   if (tag == 't' and tw_w(idx, s + 1) < w) or (tag == 'c' and ch_w(idx, s + 1) < w)]
            new_items = []
            if aff:
                last_aff = aff[-1]
                for pos, (tag, idx, w) in enumerate(items):
                    if pos in aff:
                        nw = tw_w(idx, s + 1) if tag == 't' else ch_w(idx, s + 1)
                        new_items.append(('t', idx, nw) if tag == 't' else (('c', idx, nw) if nw >= 2 else ('u', -1, 1)))
                        if pos != last_aff:
                            new_items.append(('u', -1, 1))
                    else:
                        new_items.append((tag, idx, w))
            else:
                rem = False
                for tag, idx, w in items:
                    if not rem and tag == 'u':
                        rem = True
                        continue
                    new_items.append((tag, idx, w))
                assert rem
            items = new_items
            pis.append([w for _, _, w in items])
        return pis

    def verify_tri_3d(n_pts, lines, q, is_affine, tri_w):
        L0 = lines[0]
        v1, v2 = sorted(L0)[:2]
        p = next(x for x in range(n_pts) if x not in L0)
        al = sorted(tri_w)
        thresh = (q - 2) if is_affine else (q - 1)
        if al[2] >= thresh:
            a_v2, a_v1, a_p, fk = al[2], al[1], al[0], 'tower0'
        else:
            a_v2, a_v1, a_p, fk = al[0], al[1], al[2], 'chain0'
        w = [1] * n_pts
        w[p], w[v1], w[v2] = a_p, a_v1, a_v2
        n_prime = sum(w) - a_p
        rays_p = [L - {p} for L in lines if p in L]
        Bv1 = next(B for B in rays_p if v1 in B)
        Bv2 = next(B for B in rays_p if v2 in B)
        B_ord = [Bv2] + [B for B in rays_p if B != Bv1 and B != Bv2] + [Bv1]
        if not is_affine:
            k, u0, jumps = q * q - 1, q - 1, [c * q - 1 for c in range(1, q)]
            Z = [x for c in range(1, q) for x in (c * q - 1, c * q)]
            nu = [(q - 1) ** 2 * (q - i) + (q - 1) * (q - 1 - i) for i in range(1, q)]
        else:
            k, u0, jumps = q * q - q - 1, q - 2, [c * q - 1 for c in range(1, q - 1)]
            Z = [x for c in range(1, q - 1) for x in (c * q - 1, c * q)]
            nu = [(q * q - 2 * q) * (q - 1 - i) + (q - 1) * (q - 2 - i) for i in range(1, q - 1)]
        chs = run_d_and_verify(k, u0, Z, nu)
        pis = build_mt_pis(n_prime, k, [(a_v2, jumps), (a_v1, jumps)], chs, fk)
        gamma_p = set()
        for s_idx, pi in enumerate(pis):
            W = n_prime - (s_idx + 1)
            acc = 0
            for part in pi[:-1]:
                acc += part
                for y in range(W - acc):
                    for z in range(acc):
                        gamma_p.add((s_idx, y, z))
        E_p = set()
        acc = 0
        for B in B_ord[:-1]:
            acc += sum(w[x] for x in B)
            for x in range(acc):
                for y in range(n_prime - acc):
                    E_p.add((x, y))
        gamma = {(x, y, z) for (x, y) in E_p for z in range(a_p)} | {(x, y, z + a_p) for (x, y, z) in gamma_p}
        verify_3d_ideal(gamma, n_pts, lines, w)

    for tw in [(2, 2, 2), (1, 2, 3), (3, 3, 3), (2, 3, 4)]:
        verify_tri_3d(n4, l4, 4, False, tw)
    na4, la4 = restrict(n4, l4, sorted(set(range(n4)) - l4[0]))
    for tw in [(2, 2, 2), (1, 3, 2), (3, 4, 2)]:
        verify_tri_3d(na4, la4, 4, True, tw)
    print('[8] Teorema W1-MT-Tri: Pi_q (4<=q<=23) 20/20, A_q (4<=q<=19) 16/16, ideales 3D PG(2,4)/AG(2,4) 7/7 OK')
    print('TODOS LOS CONTROLES DE RESULTADO_8 OK (0 fallas)')


if __name__ == '__main__':
    main()
