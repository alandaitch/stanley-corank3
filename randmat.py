"""Matroides lineales al azar sobre GF(q) con n elementos y rango r.
Calcula el h-vector del complejo de independencia y verifica con z3 si es
una O-sucesion pura (en corrango c = n - r variables)."""
import sys, time, random
from math import comb
from scanz import run_z3


def rank_fn(cols, q, r):
    """cols: lista de vectores (tuplas) de largo r sobre GF(q)."""
    n = len(cols)
    cache = {0: (0, [])}

    def rk(mask):
        rows = [list(cols[i]) for i in range(n) if mask >> i & 1]
        rr = 0
        for col in range(r):
            piv = None
            for i in range(rr, len(rows)):
                if rows[i][col] % q:
                    piv = i; break
            if piv is None:
                continue
            rows[rr], rows[piv] = rows[piv], rows[rr]
            inv = pow(rows[rr][col], q - 2, q)
            rows[rr] = [(x * inv) % q for x in rows[rr]]
            for i in range(len(rows)):
                if i != rr and rows[i][col] % q:
                    f = rows[i][col]
                    rows[i] = [(x - f * y) % q for x, y in zip(rows[i], rows[rr])]
            rr += 1
        return rr
    return rk


def hvector(cols, q, r):
    n = len(cols)
    rk = rank_fn(cols, q, r)
    f = [0] * (r + 1)
    # independientes: |A| == rk(A); enumerar por DFS para podar
    def dfs(start, mask, size):
        f[size] += 1
        if size == r:
            return
        for i in range(start, n):
            nm = mask | (1 << i)
            if rk(nm) == size + 1:
                dfs(i + 1, nm, size + 1)
    dfs(0, 0, 0)
    h = [0] * (r + 1)
    for i in range(r + 1):
        for k in range(r - i + 1):
            h[i + k] += f[i] * comb(r - i, k) * (-1) ** k
    return h, f


def main():
    seed = int(sys.argv[1]); q = int(sys.argv[2]); nlo = int(sys.argv[3]); nhi = int(sys.argv[4])
    clo = int(sys.argv[5]); chi = int(sys.argv[6]); tl = float(sys.argv[7]); timeout = int(sys.argv[8])
    rng = random.Random(seed)
    t0 = time.time(); stats = {}; cnt = 0
    while time.time() - t0 < tl:
        n = rng.randint(nlo, nhi)
        c = rng.randint(clo, chi)
        r = n - c
        if r < 5:
            continue
        # matriz [I_r | A] con A al azar; densidad variable
        dens = rng.choice([0.3, 0.5, 0.7])
        cols = []
        for i in range(r):
            v = [0] * r; v[i] = 1; cols.append(tuple(v))
        for j in range(c):
            while True:
                v = tuple(rng.randrange(1, q) if rng.random() < dens else 0 for _ in range(r))
                if sum(1 for x in v if x) >= 2:
                    break
            cols.append(v)
        h, f = hvector(cols, q, r)
        if h[-1] == 0 or h[1] != c:
            continue  # tiene colazos o lazos
        if h[-1] <= 5:
            continue
        res, gens = run_z3(c, h, timeout, "m%d" % seed)
        cnt += 1
        stats[res] = stats.get(res, 0) + 1
        if res != "sat":
            print(">>> NO-SAT res=%s q=%d n=%d r=%d cols=%s h=%s" % (res, q, n, r, cols, h), flush=True)
    print("semilla %d: %d instancias %s" % (seed, cnt, stats), flush=True)


if __name__ == "__main__":
    main()
