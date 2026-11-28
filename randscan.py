"""Barrido aleatorio: matroides representables sobre GF(q) de rango rho con
puntos al azar (o subconjuntos de PG), clases gruesas al azar. Chequea si
h(M) es O-sucesion pura con z3."""
import sys, time, random, itertools
from gen import rank_mod_p, spanning_masks, hvec
from scanz import run_z3


def proj_points(rho, q):
    pts = []
    for v in itertools.product(range(q), repeat=rho):
        if any(v):
            # normalizar: primer no nulo = 1
            first = next(x for x in v if x)
            if first == 1:
                pts.append(v)
    return pts


def main():
    seed = int(sys.argv[1]); rho = int(sys.argv[2]); q = int(sys.argv[3])
    mmin = int(sys.argv[4]); mmax = int(sys.argv[5]); nmax = int(sys.argv[6])
    tl = float(sys.argv[7]); timeout = int(sys.argv[8]) if len(sys.argv) > 8 else 120
    rng = random.Random(seed)
    allpts = proj_points(rho, q)
    t0 = time.time()
    stats = {}
    cnt = 0
    while time.time() - t0 < tl:
        m = rng.randint(mmin, min(mmax, len(allpts)))
        pts = rng.sample(allpts, m)
        rk = rank_mod_p(pts, q)
        if rk((1 << m) - 1) < rho:
            continue
        # sin colazos: cada punto debe estar en la clausura del resto
        if any(rk(((1 << m) - 1) & ~(1 << i)) < rho for i in range(m)):
            continue
        span = spanning_masks(m, rho, rk)
        for rep in range(4):
            extra = rng.randint(0, max(0, nmax - m))
            a = [1] * m
            for _ in range(extra):
                if rng.random() < 0.5:
                    a[rng.randrange(m)] += 1
                else:
                    a[rng.randrange(min(m, 3))] += 1
            h = hvec(m, rho, span, a)
            if h[-1] <= 5:
                continue
            res, gens = run_z3(rho, h, timeout, "r%d" % seed)
            cnt += 1
            stats[res] = stats.get(res, 0) + 1
            if res != "sat":
                print(">>> NO-SAT res=%s q=%d rho=%d pts=%s a=%s h=%s" % (res, q, rho, pts, a, h), flush=True)
    print("semilla %d: %d instancias %s" % (seed, cnt, stats), flush=True)


if __name__ == "__main__":
    main()
