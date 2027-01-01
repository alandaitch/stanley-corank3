# Orden LU (fichas r_k..r_{s+1}, luego clases puras de L) con todos los sigma, en instancias RL.
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from gp_ag_candidatas import GeoGen, config_al_azar, check_1axis

def pila_lu(g, a, sigma, puras="fin"):
    Q = set(g.points); st = []; pos = {r: i for i, r in enumerate(sigma)}; setR = set(g.R)
    for s, q in enumerate(sigma):
        cl = g.classes(Q, q)
        fi = [c for c in cl if c & setR]; pu = [c for c in cl if not (c & setR)]
        fi.sort(key=lambda c: -pos[next(iter(c & setR))])
        pu.sort(key=lambda c: -sum(a[x] for x in c) if puras == "fin_dec" else sum(a[x] for x in c))
        st.append((q, (pu + fi) if puras == "ini" else fi + pu)); Q.discard(q)
    return st

if __name__ == "__main__":
    seed, cnt, kmax = map(int, sys.argv[1:4]); rng = random.Random(seed)
    st = {"fin": 0, "ini": 0, "fin_dec": 0, "alguna": 0, "sigma_dec_algun_r1": 0}
    for it in range(cnt):
        k = rng.randint(4, kmax)
        g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
        G = rng.choice([2, 3, 4, 6, 10]); mu = G + 1
        a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
        for u in g.L: a[u] = rng.randint(1, G)
        al = False
        for modo in ["fin", "ini", "fin_dec"]:
            ok = any(check_1axis(g, a, pila_lu(g, a, list(sg), modo))[0] for sg in itertools.permutations(g.R))
            st[modo] += ok; al |= ok
        st["alguna"] += al
    print(cnt, st)
