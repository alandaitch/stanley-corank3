"""Herramientas generales: matroide simple S de rango rho dada por un oraculo
de rango; M = (S engrosada con clases a)*; h-vector por formula; barrido."""
import itertools, subprocess, sys, time
from math import comb


def rank_mod_p(vectors, p):
    """Devuelve funcion rank(mask) para vectores sobre GF(p)."""
    m = len(vectors)
    cache = {}

    def rk(mask):
        if mask in cache:
            return cache[mask]
        rows = [[int(x) for x in vectors[i]] for i in range(m) if mask >> i & 1]
        r = 0
        ncol = len(vectors[0])
        for col in range(ncol):
            piv = None
            for i in range(r, len(rows)):
                if rows[i][col] % p:
                    piv = i; break
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            inv = pow(rows[r][col], p - 2, p)
            rows[r] = [(x * inv) % p for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col] % p:
                    f = rows[i][col]
                    rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
            r += 1
        cache[mask] = r
        return r
    return rk


def rank_sparse_paving(m, rho, circuit_hyperplanes):
    ch = {sum(1 << x for x in C) for C in circuit_hyperplanes}

    def rk(mask):
        k = bin(mask).count("1")
        if k < rho:
            return k
        if k == rho and mask in ch:
            return rho - 1
        return rho
    return rk


def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def spanning_masks(m, rho, rk):
    return [mask for mask in range(1 << m) if bin(mask).count("1") >= rho and rk(mask) == rho]


def hvec(m, rho, span, a):
    n = sum(a)
    num = [0] * (n + 1)
    fac = []
    for j in range(m):
        f = [0] * (a[j] + 1)
        f[0] = -1; f[a[j]] = 1
        fac.append(f)
    for mask in span:
        p = [1]
        for j in range(m):
            if mask >> j & 1:
                p = polymul(p, fac[j])
        for i, c in enumerate(p):
            num[i] += c
    for _ in range(rho):
        q = [0] * (len(num) - 1)
        carry = 0
        for i in range(len(num) - 1, 0, -1):
            carry = num[i] + carry
            q[i - 1] = carry
        assert num[0] + carry == 0
        num = q
    return num[::-1]


def hvec_bruteforce(m, rho, rk, a):
    """h-vector de M = N* por enumeracion de bases (para validar)."""
    elems = []
    for j in range(m):
        elems += [j] * a[j]
    n = len(elems)
    r = n - rho
    basesM = []
    for B in itertools.combinations(range(n), rho):
        pts = {elems[i] for i in B}
        if len(pts) < rho:
            continue
        mask = sum(1 << q for q in pts)
        if rk(mask) == rho:
            basesM.append(frozenset(range(n)) - frozenset(B))
    indep = set()
    for B in basesM:
        Bl = sorted(B)
        for k in range(r + 1):
            for sub in itertools.combinations(Bl, k):
                indep.add(sub)
    f = [0] * (r + 1)
    for s in indep:
        f[len(s)] += 1
    h = [0] * (r + 1)
    for i in range(r + 1):
        for k in range(r - i + 1):
            h[i + k] += f[i] * comb(r - i, k) * (-1) ** k
    return h


def solve(k, h, limit):
    r = len(h) - 1
    out = subprocess.run(["./purek", str(k), str(r)] + [str(x) for x in h] + [str(limit)], capture_output=True, text=True).stdout.strip()
    return out


def automorphisms(m, rho, rk):
    """Permutaciones que preservan el conjunto de subconjuntos generadores minimales (bases)."""
    bases = {mask for mask in range(1 << m) if bin(mask).count("1") == rho and rk(mask) == rho}
    res = []
    for p in itertools.permutations(range(m)):
        ok = True
        for b in bases:
            nb = 0
            for i in range(m):
                if b >> i & 1:
                    nb |= 1 << p[i]
            if nb not in bases:
                ok = False; break
        if ok:
            res.append(p)
    return res


def tuples_sum(n, m):
    def rec(k, rem):
        if k == m - 1:
            if rem >= 1:
                yield (rem,)
            return
        for v in range(1, rem - (m - k - 1) + 1):
            for rest in rec(k + 1, rem - v):
                yield (v,) + rest
    return rec(0, n)


def scan(name, m, rho, rk, nmin, nmax, limit, use_autos=True):
    span = spanning_masks(m, rho, rk)
    autos = automorphisms(m, rho, rk) if (use_autos and m <= 9) else [tuple(range(m))]
    # tipo = |mu| (h del caso a = 1)
    print("matroide %s: puntos=%d rango=%d generadores=%d automorfismos=%d h(a=1)=%s" % (name, m, rho, len(span), len(autos), hvec(m, rho, span, [1] * m)), flush=True)
    for n in range(max(nmin, m), nmax + 1):
        seen = set()
        stats = {}
        t0 = time.time()
        for a in tuples_sum(n, m):
            ca = min(tuple(a[p[i]] for i in range(m)) for p in autos)
            if ca in seen:
                continue
            seen.add(ca)
            h = hvec(m, rho, span, list(ca))
            out = solve(rho, h, limit)
            key = out.split()[0]
            stats[key] = stats.get(key, 0) + 1
            if key != "SAT":
                print("  n=%d a=%s h=%s -> %s" % (n, ca, h, out), flush=True)
        print("  n=%d clases=%d %s tiempo=%.1fs" % (n, len(seen), stats, time.time() - t0), flush=True)


VAMOS_CH = [(0, 1, 2, 3), (0, 1, 4, 5), (0, 1, 6, 7), (2, 3, 4, 5), (2, 3, 6, 7)]
# AG(3,2): planos = 4-subconjuntos de F_2^3 con suma cero
AG32_CH = [c for c in itertools.combinations(range(8), 4) if (c[0] ^ c[1] ^ c[2] ^ c[3]) == 0]
# cubo real R8: 6 caras + 6 planos diagonales
R8_CH = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 4, 5), (2, 3, 6, 7), (0, 2, 4, 6), (1, 3, 5, 7),
         (0, 1, 6, 7), (2, 3, 4, 5), (0, 2, 5, 7), (1, 3, 4, 6), (0, 4, 3, 7), (1, 5, 2, 6)]


def get(name):
    if name == "VAMOS":
        return 8, 4, rank_sparse_paving(8, 4, VAMOS_CH)
    if name == "AG32":
        return 8, 4, rank_sparse_paving(8, 4, AG32_CH)
    if name == "R8":
        return 8, 4, rank_sparse_paving(8, 4, R8_CH)
    if name.startswith("U"):
        rho, m = int(name[1]), int(name[2:])
        return m, rho, (lambda mask, rho=rho: min(rho, bin(mask).count("1")))
    if name == "K33dual":
        # M*(K_{3,3}): rango 4, 9 elementos; representacion binaria [I_4 | A]
        # ciclos de K33: matriz de ciclos fundamentales
        import itertools as it
        edges = [(u, v) for u in range(3) for v in range(3, 6)]
        # matriz de incidencia mod 2 (5 filas independientes) -> M(K33) rango 5
        inc = [[1 if (x in e) else 0 for e in edges] for x in range(5)]
        # dual: espacio nulo
        import numpy as np
        A = np.array(inc) % 2
        # resolver espacio nulo sobre GF(2)
        rows = [[int(x) for x in r] for r in A]
        ncol = 9
        piv_cols = []
        r = 0
        for col in range(ncol):
            piv = None
            for i in range(r, len(rows)):
                if rows[i][col]:
                    piv = i; break
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            for i in range(len(rows)):
                if i != r and rows[i][col]:
                    rows[i] = [(x ^ y) for x, y in zip(rows[i], rows[r])]
            piv_cols.append(col); r += 1
        free = [c for c in range(ncol) if c not in piv_cols]
        null = []
        for f in free:
            v = [0] * ncol
            v[f] = 1
            for i, pc in enumerate(piv_cols):
                v[pc] = rows[i][f]
            null.append(v)
        vectors = [tuple(null[i][e] for i in range(len(null))) for e in range(ncol)]
        return 9, 4, rank_mod_p(vectors, 2)
    if name == "FANO":
        vecs = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
        return 7, 3, rank_mod_p(vecs, 2)
    if name == "FANO+1":   # Fano suma directa con un punto: rango 4
        vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 0), (0, 0, 0, 1)]
        return 8, 4, rank_mod_p(vecs, 2)
    if name == "PG32-7":   # 8 puntos de PG(3,2): S_8-like
        vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 1)]
        return 8, 4, rank_mod_p(vecs, 2)
    raise KeyError(name)


if __name__ == "__main__":
    name = sys.argv[1]
    if name == "test":
        for nm, a in (("VAMOS", [2, 1, 1, 1, 1, 1, 1, 1]), ("AG32", [1] * 8), ("K33dual", [1] * 9), ("FANO", [2, 1, 1, 1, 1, 1, 2]), ("U45", [2, 1, 2, 1, 1])):
            m, rho, rk = get(nm)
            span = spanning_masks(m, rho, rk)
            hf = hvec(m, rho, span, a)
            hb = hvec_bruteforce(m, rho, rk, a)
            print(nm, a, hf, "OK" if hf == hb else ("DIF", hb))
        sys.exit(0)
    m, rho, rk = get(name)
    scan(name, m, rho, rk, int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 3000000)
