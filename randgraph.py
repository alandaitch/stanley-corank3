"""Matroides graficas al azar (grafos 2-conexos de corrango c chico).
h-vector por enumeracion de bosques; prueba de O-sucesion pura con z3."""
import sys, time, random
from math import comb
from scanz import run_z3


def hvector_graph(nv, edges):
    m = len(edges)
    r = nv - 1
    f = [0] * (r + 1)
    parent = list(range(nv))

    def find(p, x):
        while p[x] != x:
            x = p[x]
        return x

    def dfs(start, p, size):
        f[size] += 1
        if size == r:
            return
        for i in range(start, m):
            u, v = edges[i]
            ru, rv = find(p, u), find(p, v)
            if ru != rv:
                q = p[:]
                q[ru] = rv
                dfs(i + 1, q, size + 1)
    dfs(0, parent, 0)
    h = [0] * (r + 1)
    for i in range(r + 1):
        for k in range(r - i + 1):
            h[i + k] += f[i] * comb(r - i, k) * (-1) ** k
    return h


def connected_2(nv, edges):
    # 2-conexo por aristas: sin puentes y conexo (alcanza para evitar colazos)
    def conn(skip):
        adj = [[] for _ in range(nv)]
        for i, (u, v) in enumerate(edges):
            if i != skip:
                adj[u].append(v); adj[v].append(u)
        seen = {0}; st = [0]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        return len(seen) == nv
    if not conn(-1):
        return False
    return all(conn(i) for i in range(len(edges)))


def main():
    seed = int(sys.argv[1]); vlo = int(sys.argv[2]); vhi = int(sys.argv[3]); clo = int(sys.argv[4]); chi = int(sys.argv[5])
    tl = float(sys.argv[6]); timeout = int(sys.argv[7])
    rng = random.Random(seed)
    t0 = time.time(); stats = {}; cnt = 0
    while time.time() - t0 < tl:
        nv = rng.randint(vlo, vhi)
        c = rng.randint(clo, chi)
        m = nv - 1 + c
        allp = [(u, v) for u in range(nv) for v in range(u + 1, nv)]
        if m > len(allp):
            continue
        edges = rng.sample(allp, m)
        deg = [0] * nv
        for u, v in edges:
            deg[u] += 1; deg[v] += 1
        if min(deg) < 3:
            continue
        if not connected_2(nv, edges):
            continue
        h = hvector_graph(nv, edges)
        if h[-1] <= 5:
            continue
        res, gens = run_z3(c, h, timeout, "g%d" % seed)
        cnt += 1
        stats[res] = stats.get(res, 0) + 1
        if res != "sat":
            print(">>> NO-SAT res=%s nv=%d edges=%s h=%s" % (res, nv, edges, h), flush=True)
    print("semilla %d: %d grafos %s" % (seed, cnt, stats), flush=True)


if __name__ == "__main__":
    main()
