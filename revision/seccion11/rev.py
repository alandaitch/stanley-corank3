"""Revision independiente de la seccion 11 (pilas virtuales y regla voraz).

Codigo escrito de cero a partir del texto de RESULTADO.md.
No usa greedy, rows_from_chains ni verify_rows del autor.
"""
import itertools
import random
from math import comb
from collections import Counter
import numpy as np


# ================================================================ h-vector
def h_from_f(f):
    """f[i] = caras de tamano i, i = 0..r. Devuelve h_0..h_r con sum f_i (x-1)^(r-i) = sum h_j x^(r-j)."""
    r = len(f) - 1
    return [sum((-1) ** (j - i) * comb(r - i, j - i) * f[i] for i in range(j + 1)) for j in range(r + 1)]


def noncollinear_triples(n, lines):
    col = set()
    for L in lines:
        if len(L) >= 3:
            col.update(itertools.combinations(sorted(L), 3))
    return [t for t in itertools.combinations(range(n), 3) if t not in col]


_POP = {}


def popcounts(n):
    if n not in _POP:
        p = np.zeros(1, dtype=np.uint8)
        for _ in range(n):
            p = np.concatenate([p, p + 1])
        _POP[n] = p
    return _POP[n]


def f_dual_brute(n, lines):
    """f-vector del complejo de independencia de M = N*, por definicion.
    I es independiente en M  <=>  E - I contiene una base de N (terna no colineal)."""
    span = np.zeros(1 << n, dtype=bool)
    for (a, b, c) in noncollinear_triples(n, lines):
        span[(1 << a) | (1 << b) | (1 << c)] = True
    view = span.reshape((2,) * n)
    for ax in range(n):
        i1 = [slice(None)] * n
        i0 = [slice(None)] * n
        i1[ax] = 1
        i0[ax] = 0
        view[tuple(i1)] |= view[tuple(i0)]
    pop = popcounts(n)
    cnt = np.zeros(n + 1, dtype=np.int64)
    step = 1 << 22
    for a in range(0, 1 << n, step):
        sl = slice(a, a + step)
        cnt += np.bincount(pop[sl][span[sl]], minlength=n + 1)
    return [int(cnt[n - i]) for i in range(n - 2)]


def f_dual_naive(n, lines):
    """Version ingenua sin numpy, para n chico. Mismo criterio de independencia dual."""
    bases = [frozenset(t) for t in noncollinear_triples(n, lines)]
    full = frozenset(range(n))
    f = [0] * (n - 2)
    for mask in range(1 << n):
        I = frozenset(e for e in range(n) if mask >> e & 1)
        if len(I) > n - 3:
            continue
        comp = full - I
        if any(b <= comp for b in bases):
            f[len(I)] += 1
    return f


def f_dual_count(n, sizes):
    """f-vector de M contando generadores de N: C(n,j) menos los subconjuntos de j puntos dentro de una recta."""
    return [comb(n, n - i) - sum(comb(s, n - i) for s in sizes) for i in range(n - 2)]


def h_lemma10(n, sizes):
    """Formula del Lema 10 con alpha y beta explicitos y division exacta por (1-y)^3."""
    num = [0] * (n + 1)
    num[0] = 1
    for s in sizes:
        assert 2 <= s <= n - 1
        num[n - s] -= 1
    num[n - 1] += sum(sizes) - n
    num[n] += n - 1 - sum(s - 1 for s in sizes)
    q = [0] * (n - 2)
    rem = num[:]
    for d in range(n - 2):
        c = rem[d]
        q[d] = c
        rem[d] -= c
        rem[d + 1] += 3 * c
        rem[d + 2] -= 3 * c
        rem[d + 3] += c
    return q, all(x == 0 for x in rem)


def is_linear_space(n, lines):
    seen = set()
    for L in lines:
        if len(set(L)) != len(L) or len(L) < 2 or len(L) > n - 1:
            return False
        for p in itertools.combinations(sorted(L), 2):
            if p in seen:
                return False
            seen.add(p)
    return n >= 3 and len(seen) == comb(n, 2)


# ================================================================ escaleras y multicomplejo
def cuts(w):
    out = []
    t = 0
    for x in w[:-1]:
        t += x
        out.append(t)
    return out


def ladder(w):
    """E(w) = union sobre cortes l de [0, W - l) x [0, l)."""
    W = sum(w)
    cells = set()
    for l in cuts(w):
        for u in range(W - l):
            for v in range(l):
                cells.add((u, v))
    return cells


def gamma_set(rows):
    G = set()
    for s, w in enumerate(rows, start=1):
        for (u, v) in ladder(w):
            G.add((u, v, s - 1))
    return G


def check_gamma_set(G, n):
    """Devuelve (ideal de orden, puro de grado n-3, funcion de Hilbert de largo n-2 o None)."""
    ideal = True
    for (u, v, z) in G:
        if (u and (u - 1, v, z) not in G) or (v and (u, v - 1, z) not in G) or (z and (u, v, z - 1) not in G):
            ideal = False
            break
    if any(sum(c) > n - 3 for c in G):
        return ideal, False, None
    hil = [0] * (n - 2)
    for c in G:
        hil[sum(c)] += 1
    pure = True
    for (u, v, z) in G:
        if (u + 1, v, z) not in G and (u, v + 1, z) not in G and (u, v, z + 1) not in G and u + v + z != n - 3:
            pure = False
            break
    return ideal, pure, hil


def check_gamma_np(rows, n):
    """Lo mismo con arreglos de numpy."""
    k = len(rows)
    A = np.zeros((k + 1, n + 1, n + 1), dtype=bool)
    for z, w in enumerate(rows):
        W = sum(w)
        l = 0
        for x in w[:-1]:
            l += x
            A[z, :W - l, :l] = True
    ideal = not ((A[:, 1:, :] & ~A[:, :-1, :]).any() or (A[:, :, 1:] & ~A[:, :, :-1]).any()
                 or (A[1:] & ~A[:-1]).any())
    zz, uu, vv = np.nonzero(A)
    deg = zz + uu + vv
    if deg.size and int(deg.max()) > n - 3:
        return ideal, False, None
    hil = np.bincount(deg, minlength=n - 2).tolist()
    up = np.zeros_like(A)
    up[:, :-1, :] |= A[:, 1:, :]
    up[:, :, :-1] |= A[:, :, 1:]
    up[:-1] |= A[1:]
    z2, u2, v2 = np.nonzero(A & ~up)
    pure = bool(((z2 + u2 + v2) == n - 3).all())
    return ideal, pure, hil


# ================================================================ pila virtual
def B_counts(n, sizes, f):
    """B_c = (rectas con c+1 puntos o mas) - [f >= c+1], para c = 1..n-1."""
    return {c: sum(1 for s in sizes if s >= c + 1) - (1 if f >= c + 1 else 0) for c in range(1, n)}


def check_virtual(n, sizes, f, rows):
    """Chequea la definicion de pila virtual. Devuelve None o el motivo de la falla."""
    k = n - f
    if not (2 <= f <= n - 1) or max(sizes) < f:
        return "f invalido"
    if len(rows) != k:
        return "cantidad de filas"
    for s, w in enumerate(rows, start=1):
        if any(p < 1 for p in w):
            return "parte nula en fila %d" % s
        if sum(w) != n - s:
            return "total de fila %d" % s
        if len(w) < 2:
            return "fila %d con una sola parte" % s
    for s in range(1, k):
        prev = set(cuts(rows[s - 1]))
        for l in cuts(rows[s]):
            if l not in prev and (l + 1) not in prev:
                return "V1 en fila %d" % (s + 1)
    B = B_counts(n, sizes, f)
    cnt = Counter(p for w in rows for p in w)
    for c in cnt:
        if c >= n:
            return "parte demasiado grande"
    for c in range(2, n):
        if cnt.get(c, 0) != B[c]:
            return "V2 en c=%d (%d contra %d)" % (c, cnt.get(c, 0), B[c])
    return None


# ================================================================ Lema 11 y Teorema 9
def lemma11(w, E):
    """Lema 11 literal. w: composicion. E: conjunto no vacio de indices (base 0)."""
    e = max(E)
    out = []
    for i, x in enumerate(w):
        if i in E and i != e:
            out += [x - 1, 1]
        elif i == e:
            out.append(x - 1)
        else:
            out.append(x)
    return [x for x in out if x != 0]


def lemma11_tagged(row, E):
    """Lema 11 sobre partes etiquetadas (tamano, cadena o None)."""
    e = max(E)
    out = []
    for i, (x, tag) in enumerate(row):
        if i in E:
            if x - 1 >= 1:
                out.append((x - 1, tag if x - 1 >= 2 else None))
            if i != e:
                out.append((1, None))
        else:
            out.append((x, tag))
    assert [x for x, _ in out] == lemma11([x for x, _ in row], E)
    return out


def rows_from_M(n, M, pick="first", rng=None):
    """Arma las filas segun la demostracion del Teorema 9. M[s-1][c-2] = M_c(s).
    Lanza AssertionError si un paso de la demostracion no esta definido."""
    k = len(M)
    C = len(M[0]) if M else 0

    def z(i, s):
        return 1 + sum(1 for c in range(C) if M[s - 1][c] >= i)

    d = M[0][0] if C else 0
    row = [(z(i, 1), i) for i in range(1, d + 1)]
    assert all(x >= 2 for x, _ in row)
    o1 = n - 1 - sum(x for x, _ in row)
    assert o1 >= 0, "o(1) negativo"
    row += [(1, None)] * o1
    rows = [[x for x, _ in row]]
    for s in range(1, k):
        E = set()
        for pos, (x, tag) in enumerate(row):
            if tag is None:
                continue
            assert x == z(tag, s), "tamano de cadena inconsistente"
            znew = z(tag, s + 1)
            assert znew in (x, x - 1), "una cadena cambia mas de 1"
            if znew == x - 1:
                E.add(pos)
        if E:
            row = lemma11_tagged(row, E)
        else:
            ones = [pos for pos, (x, tag) in enumerate(row) if x == 1]
            assert ones, "E vacio y no hay parte igual a 1"
            pos = ones[0] if pick == "first" else ones[-1] if pick == "last" else rng.choice(ones)
            assert row[pos][1] is None
            row = row[:pos] + row[pos + 1:]
        rows.append([x for x, _ in row])
    return rows


def check_abcde(n, K, others, M):
    """Condiciones (a)-(e) del Teorema 9. others: tamanos de las rectas distintas de L0."""
    k = n - K
    bad = set()
    if len(M) != k:
        return ["k"]
    C = len(M[0]) if M else 0

    def m(c, s):
        return M[s - 1][c - 2] if 2 <= c <= C + 1 else 0

    for s in range(1, k + 1):
        for c in range(2, C + 2):
            if m(c, s) < 0:
                bad.add("negativo")
            if m(c, s) < m(c + 1, s):
                bad.add("a")
            if s < k and m(c, s) < m(c, s + 1):
                bad.add("a")
            if c >= 3 and s < k and m(c - 1, s + 1) < m(c, s):
                bad.add("b")
        tot = sum(m(c, s) for c in range(2, C + 2))
        if m(2, s) + tot > n - s:
            bad.add("d")
        if tot > n - s - 2:
            bad.add("e")
    for c in range(2, max(C + 2, max(others) + 2)):
        if sum(m(c, s) for s in range(1, k + 1)) != sum(max(0, x - c) for x in others):
            bad.add("c")
    return sorted(bad)


# ================================================================ Corolario 9 y Algoritmo G
def M_from_chains(k, chains, J):
    """M_c(s) = cantidad de cadenas con t_(c-1) >= s. Columnas c = 2..J+1."""
    return [[sum(1 for t in chains if len(t) >= j and t[j - 1] >= s) for j in range(1, J + 1)]
            for s in range(1, k + 1)]


def check_E(n, K, mL, chains):
    """Condiciones (E1), (E2), (E3) del Corolario 9, mas rango de etiquetas y largo de cadenas."""
    k = n - K
    J = max(mL) - 1
    bad = set()
    if J > K - 2:
        bad.add("L0 no es mayor")
    for t in chains:
        if not (1 <= len(t) <= J):
            bad.add("largo")
        if any(not (1 <= x <= k) for x in t):
            bad.add("rango")
        for a, b in zip(t, t[1:]):
            if not (a > b or (a == b == k)):
                bad.add("E1")
    for j in range(1, J + 1):
        if sum(t[j - 1] for t in chains if len(t) >= j) != sum(max(0, m - j) for m in mL):
            bad.add("E2")
    cnt = [0] * (k + 2)
    for t in chains:
        for lev, x in enumerate(t):
            if 1 <= x <= k:
                cnt[x] += 1 + (lev == 0)
    acc = 0
    for s in range(k, 0, -1):
        acc += cnt[s]
        if acc > n - s:
            bad.add("E3")
    return sorted(bad)


def algG(K, k, mL, stats=None):
    """Algoritmo G segun el texto. mL: valores m_L = |L| - 1 de las rectas distintas de L0.
    Devuelve (cadenas, termina_bien)."""
    J = max(mL) - 1
    assert J >= 1
    nu = [None] + [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
    q = [None] + [0] * J
    chains = []
    mark = False
    board = [k] * K + list(range(k - 1, 0, -1))
    skipped = capped = 0
    for v in board:
        pending = any(x > 0 for x in nu[1:])
        if mark:
            t1 = min(v, nu[1])
            assert t1 >= 1
            chains.append([t1])
            nu[1] -= t1
            q[1] += 1
            mark = False
            continue
        avail = [j for j in range(1, J + 1) if nu[j] > 0 and (j == 1 or q[j] < q[j - 1])]
        if not avail:
            skipped += pending
            continue
        j = max(avail, key=lambda x: (nu[x], -x))
        if j == 1:
            mark = True
            continue
        ch = chains[q[j]]
        assert len(ch) == j - 1, "la cadena q_j + 1 no tiene exactamente j - 1 niveles"
        p = ch[j - 2]
        if p == k and v == k:
            lab = min(v, nu[j])
        else:
            lab = min(v, nu[j], p - 1)
            if p - 1 < min(v, nu[j]):
                capped += 1
        if lab > 0:
            ch.append(lab)
            nu[j] -= lab
            q[j] += 1
        else:
            skipped += 1
    ok = (not mark) and all(x == 0 for x in nu[1:])
    if stats is not None:
        stats["skipped"] = skipped
        stats["capped"] = capped
    return chains, ok


def pipeline(n, sizes, pick="first"):
    """Algoritmo G + Corolario 9 + Teorema 9 con L0 = recta mayor.
    Devuelve dict con las filas, o None si G no termina bien."""
    sizes = sorted(sizes, reverse=True)
    K = sizes[0]
    others = sizes[1:]
    k = n - K
    out = dict(f=K, chains=None, M=None, stats=None)
    if max(others) <= 2:
        out["rows"] = [[1] * (n - s) for s in range(1, k + 1)]
        return out
    mL = [s - 1 for s in others]
    st = {}
    chains, ok = algG(K, k, mL, st)
    if not ok:
        return None
    e = check_E(n, K, mL, chains)
    assert not e, ("G termina bien pero falla", e, n, sizes[:12], chains)
    J = max(mL) - 1
    M = M_from_chains(k, chains, J)
    a = check_abcde(n, K, others, M)
    assert not a, ("(E1)-(E3) valen pero falla", a, n, sizes[:12], chains)
    out.update(chains=chains, M=M, stats=st, rows=rows_from_M(n, M, pick))
    return out


# ================================================================ multiconjuntos admisibles
def is_admissible(n, K, big):
    b = sorted(big, reverse=True)
    if any(x < 3 or x > K for x in b):
        return False
    if sum(comb(x, 2) for x in b) > comb(n, 2) - comb(K, 2):
        return False
    return sum(max(0, x - i) for i, x in enumerate(b, start=1)) <= n - K


def admissible(n, K):
    """Tuplas decrecientes admisibles para (n, K). Incluye la tupla vacia."""
    k = n - K

    def rec(pref, left, diag):
        yield tuple(pref)
        i = len(pref) + 1
        top = pref[-1] if pref else K
        for m in range(3, top + 1):
            if comb(m, 2) <= left and diag + max(0, m - i) <= k:
                pref.append(m)
                yield from rec(pref, left - comb(m, 2), diag + max(0, m - i))
                pref.pop()

    yield from rec([], comb(n, 2) - comb(K, 2), 0)


# ================================================================ enumeraciones para los teoremas
def all_compositions(W):
    """Composiciones de W con dos partes o mas."""
    out = []
    for mask in range(1, 1 << (W - 1)):
        w = []
        last = 0
        for pos in range(1, W):
            if mask >> (pos - 1) & 1:
                w.append(pos - last)
                last = pos
        w.append(W - last)
        out.append(tuple(w))
    return out


def enum_virtual(n, sizes, f, cap, rng=None, nodecap=400000):
    """Todas las pilas virtuales (hasta cap) para n, tamanos y f."""
    k = n - f
    B = B_counts(n, sizes, f)
    comps = {}
    for W in range(f, n):
        lst = []
        for w in all_compositions(W):
            cnt = Counter(x for x in w if x >= 2)
            if all(cnt[c] <= B[c] for c in cnt):
                lst.append((w, frozenset(cuts(w)), cnt))
        if rng:
            rng.shuffle(lst)
        comps[W] = lst
    state = dict(found=0, nodes=0)
    rem = dict(B)
    acc = []

    def rec(s, prevcuts):
        if state["found"] >= cap or state["nodes"] >= nodecap:
            return
        state["nodes"] += 1
        if s > k:
            if all(rem[c] == 0 for c in range(2, n)):
                state["found"] += 1
                yield [list(w) for w in acc]
            return
        if any(rem[c] > 0 for c in range(max(2, n - s), n)):
            return
        for w, cs, cnt in comps[n - s]:
            if prevcuts is not None and any((l not in prevcuts) and (l + 1 not in prevcuts) for l in cs):
                continue
            if any(cnt[c] > rem[c] for c in cnt):
                continue
            for c in cnt:
                rem[c] -= cnt[c]
            acc.append(w)
            yield from rec(s + 1, cs)
            acc.pop()
            for c in cnt:
                rem[c] += cnt[c]

    yield from rec(1, None)


def enum_M(n, K, others, cap, relax=()):
    """Arreglos M_c(s) con (a)-(e). relax: condiciones de {b, d, e} que no se exigen."""
    k = n - K
    cmax = max(others) - 1
    if cmax < 2:
        yield [[] for _ in range(k)]
        return
    cs = list(range(2, cmax + 1))
    C = len(cs)
    BB = [sum(max(0, x - c) for x in others) for c in cs]
    state = dict(found=0)

    def gen_row(s, prev, rem):
        left = k - s + 1

        def rec(ci, vec):
            if ci == C:
                tot = sum(vec)
                if "d" not in relax and vec[0] + tot > n - s:
                    return
                if "e" not in relax and tot > n - s - 2:
                    return
                yield list(vec)
                return
            hi = rem[ci]
            if prev is not None:
                hi = min(hi, prev[ci])
            if ci > 0:
                hi = min(hi, vec[ci - 1])
            lo = -(-rem[ci] // left)
            if prev is not None and "b" not in relax and ci + 1 < C:
                lo = max(lo, prev[ci + 1])
            for x in range(lo, hi + 1):
                vec.append(x)
                yield from rec(ci + 1, vec)
                vec.pop()

        yield from rec(0, [])

    acc = []

    def rec(s, prev, rem):
        if state["found"] >= cap:
            return
        if s > k:
            if all(r == 0 for r in rem):
                state["found"] += 1
                yield [list(r) for r in acc]
            return
        for vec in gen_row(s, prev, rem):
            if state["found"] >= cap:
                return
            acc.append(vec)
            yield from rec(s + 1, vec, [r - x for r, x in zip(rem, vec)])
            acc.pop()

    yield from rec(1, None, BB)


def enum_chain_systems(n, K, big, cap):
    """Sistemas de cadenas con (E1), (E2), (E3) para (n, K) y rectas grandes big. Hasta cap."""
    k = n - K
    mL = [m - 1 for m in big]
    J = max(mL) - 1
    R = [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
    allch = []

    def gen(pref):
        if pref:
            allch.append(tuple(pref))
        if len(pref) == J:
            return
        top = pref[-1] if pref else k
        for x in range(1, top + 1):
            if pref and not (x < pref[-1] or (x == k and pref[-1] == k)):
                continue
            pref.append(x)
            gen(pref)
            pref.pop()

    gen([])
    allch.sort(reverse=True)
    state = dict(found=0)
    sums = [0] * J
    lhs = [0] * (k + 2)
    acc = []

    def rec(start):
        if state["found"] >= cap:
            return
        if sums == R:
            state["found"] += 1
            yield [list(t) for t in acc]
        for idx in range(start, len(allch)):
            t = allch[idx]
            if any(sums[j] + t[j] > R[j] for j in range(len(t))):
                continue
            for j, x in enumerate(t):
                sums[j] += x
                for s in range(1, x + 1):
                    lhs[s] += 1 + (j == 0)
            if all(lhs[s] <= n - s for s in range(1, k + 1)):
                acc.append(t)
                yield from rec(idx)
                acc.pop()
            for j, x in enumerate(t):
                sums[j] -= x
                for s in range(1, x + 1):
                    lhs[s] -= 1 + (j == 0)

    yield from rec(0)


# ================================================================ espacios lineales reales
def with_two_lines(n, big):
    used = set()
    for L in big:
        used.update(itertools.combinations(sorted(L), 2))
    return [tuple(sorted(L)) for L in big] + [p for p in itertools.combinations(range(n), 2) if p not in used]


def pg2_cyclic(q, p):
    """PG(2, q) con q = p^e, por un conjunto de diferencias perfecto fijo por el multiplicador p."""
    v = q * q + q + 1
    orbits = []
    seen = set()
    for x in range(v):
        if x in seen:
            continue
        o = []
        y = x
        while y not in o:
            o.append(y)
            y = y * p % v
        seen.update(o)
        orbits.append(o)

    def is_pds(D):
        ds = [(a - b) % v for a in D for b in D if a != b]
        return len(set(ds)) == len(ds) == v - 1

    def rec(i, cur, size):
        if size == q + 1:
            return list(cur) if is_pds(cur) else None
        for j in range(i, len(orbits)):
            if size + len(orbits[j]) <= q + 1:
                r = rec(j + 1, cur + orbits[j], size + len(orbits[j]))
                if r:
                    return r
        return None

    D = rec(0, [], 0)
    assert D is not None
    lines = [tuple(sorted((d + i) % v for d in D)) for i in range(v)]
    assert is_linear_space(v, lines)
    return v, lines


def restrict(n, lines, keep):
    ren = {p: i for i, p in enumerate(sorted(keep))}
    out = []
    for L in lines:
        R = tuple(ren[p] for p in L if p in ren)
        if len(R) >= 2:
            out.append(R)
    return len(ren), out


def ag2_from_pg(v, lines):
    drop = set(lines[0])
    return restrict(v, lines, [p for p in range(v) if p not in drop])


def random_space(n, rng, tries, maxsize):
    big = []
    used = set()
    for _ in range(tries):
        s = rng.randint(3, max(3, min(maxsize, n - 1)))
        L = tuple(sorted(rng.sample(range(n), s)))
        ps = list(itertools.combinations(L, 2))
        if any(p in used for p in ps):
            continue
        used.update(ps)
        big.append(L)
    return with_two_lines(n, big)
