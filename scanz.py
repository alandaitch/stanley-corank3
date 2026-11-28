"""Barrido con z3: matroide S (rango rho) engrosada, M = N*, h(M) puro?"""
import sys, time, itertools, os, subprocess, tempfile
from gen import get, spanning_masks, automorphisms, hvec, tuples_sum
from smt import make_smt


def hilbert_of_generators(gens, k):
    r = sum(gens[0])
    cur = set(gens)
    h = [0] * (r + 1)
    h[r] = len(cur)
    for d in range(r - 1, -1, -1):
        nxt = set()
        for u in cur:
            for i in range(k):
                if u[i] > 0:
                    v = list(u); v[i] -= 1
                    nxt.add(tuple(v))
        cur = nxt
        h[d] = len(cur)
    return h


def run_z3(k, h, timeout, tag):
    smt = make_smt(k, h)
    fn = os.path.join(tempfile.gettempdir(), "stz_%s_%d.smt2" % (tag, os.getpid()))
    open(fn, "w").write(smt)
    try:
        out = subprocess.run(["z3", "-T:%d" % timeout, fn], capture_output=True, text=True, timeout=timeout + 60).stdout
    except subprocess.TimeoutExpired:
        return "timeout", None
    finally:
        try:
            os.remove(fn)
        except OSError:
            pass
    first = out.strip().split("\n")[0] if out.strip() else "?"
    gens = None
    if first == "sat":
        r = len(h) - 1
        gens = []
        toks = out.replace("(", " ( ").replace(")", " ) ").split()
        for i, tk in enumerate(toks):
            if tk == "define-fun" and toks[i + 1].startswith("m_"):
                u = tuple(int(x) for x in toks[i + 1].split("_")[1:])
                if sum(u) == r and toks[i + 5] == "true":
                    gens.append(u)
        assert hilbert_of_generators(gens, k) == list(h), "modelo invalido"
    return first, gens


if __name__ == "__main__":
    name = sys.argv[1]
    nmin = int(sys.argv[2]); nmax = int(sys.argv[3])
    timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    m, rho, rk = get(name)
    span = spanning_masks(m, rho, rk)
    autos = automorphisms(m, rho, rk) if m <= 9 else [tuple(range(m))]
    print("matroide %s puntos=%d rango=%d autos=%d h(a=1)=%s" % (name, m, rho, len(autos), hvec(m, rho, span, [1] * m)), flush=True)
    for n in range(max(nmin, m), nmax + 1):
        seen = set(); stats = {}
        t0 = time.time()
        for a in tuples_sum(n, m):
            ca = min(tuple(a[p[i]] for i in range(m)) for p in autos)
            if ca in seen:
                continue
            seen.add(ca)
            h = hvec(m, rho, span, list(ca))
            res, gens = run_z3(rho, h, timeout, name)
            stats[res] = stats.get(res, 0) + 1
            if res != "sat":
                print("  >>> n=%d a=%s h=%s -> %s" % (n, ca, h, res), flush=True)
        print("  n=%d clases=%d %s tiempo=%.1fs" % (n, len(seen), stats, time.time() - t0), flush=True)
