# Corridas del grupo 2. Modos: exh2 (PG(2,2) completo), exh3 (PG(2,3) hasta tamaño 6 completo
# y muestra de 7 a 13), azar (PG(2,5) y PG(2,7) con crecimiento que preserva cada hipótesis).
import os, sys, random, itertools, time, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rev_g2 as R
from rev_nucleo import pg, restrict, is_rank3

def informe(t0):
    print("tiempo %.0fs" % (time.time() - t0))
    for k in sorted(R.STATS):
        print("  %-40s %d" % (k, R.STATS[k]))
    print("fallas registradas:", len(R.FALLAS))
    for f in R.FALLAS[:30]:
        print("  ", f)
    sys.stdout.flush()

def exh(q, maxsize, sample_big, seed):
    rng = random.Random(seed)
    P, L = pg(q)
    t0 = time.time()
    n = 0
    for s in range(3, maxsize + 1):
        for S in itertools.combinations(P, s):
            Ls = restrict(S, L)
            if not is_rank3(S, Ls):
                continue
            for ws in itertools.product((1, 2), repeat=s):
                w = dict(zip(S, ws))
                R.evaluar("PG%d" % q, list(S), L, w, rng, all_x=True, adversario=True, material=(n % 7 == 0))
                n += 1
        print("tamaño", s, "instancias acumuladas", n, flush=True)
    for it in range(sample_big):
        s = rng.randint(maxsize + 1, len(P))
        S = rng.sample(P, s)
        w = {p: rng.choice((1, 2)) for p in S}
        R.evaluar("PG%d" % q, S, L, w, rng, all_x=True, adversario=True)
        n += 1
    print("instancias", n)
    informe(t0)

def crecer(P, L, rng, kind):
    """Crecimiento al azar que preserva la hipótesis del teorema 'kind'."""
    allp = list(P); rng.shuffle(allp)
    S, w = [], {}
    target = rng.randint(6, min(28, len(P)))
    pmaj = rng.random()
    for p in allp:
        if len(S) >= target:
            break
        for wp in ((2, 1) if rng.random() < pmaj else (1, 2)):
            w2 = dict(w); w2[p] = wp
            S2 = S + [p]
            Ls = restrict(S2, L)
            if kind == "U":
                ok = R.hyp_U(S2, Ls, w2)
            elif kind == "D":
                ok = R.hyp_D_lines(S2, Ls, w2, 5)
            else:
                ok = R.hyp_D_lines(S2, Ls, w2, 6)
            if ok:
                S, w = S2, w2
                break
    return S, w

def azar(N, seed):
    rng = random.Random(seed)
    t0 = time.time()
    for it in range(N):
        q = rng.choice((5, 7))
        P, L = pg(q)
        kind = rng.choice(("U", "D", "D6"))
        S, w = crecer(P, L, rng, kind)
        if len(S) < 3:
            continue
        R.evaluar("PG%d-%s" % (q, kind), S, L, w, rng, adversario=True, material=(it % 3 == 0))
        if it % 200 == 0:
            print("iter", it, "%.0fs" % (time.time() - t0), flush=True)
    informe(t0)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "exh2":
        exh(2, 7, 0, 1)
    elif mode == "exh3":
        exh(3, int(sys.argv[2]), int(sys.argv[3]), 2)
    elif mode == "azar":
        azar(int(sys.argv[2]), int(sys.argv[3]))
