# Prueba reglas deterministas candidatas para la Conjetura RL (L liviano: todo peso de L < todo peso de R).
# Uso: python3 gp_ag_candidatas.py SEMILLA CANTIDAD
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import check_1axis

def pila(g, a, sigma, clave):
    Q = set(g.points); st = []; k = len(sigma); setR = set(g.R)
    for s, q in enumerate(sigma):
        cl = g.classes(Q, q)
        if s < k - 1:
            nxt = sigma[s + 1]
            last = [c for c in cl if nxt in c]
            rest = [c for c in cl if nxt not in c]
        else:
            prev = sigma[s - 1]
            # punto de L de la recta r_{k-1} r_k
            lin = [l for l in g.lines if prev in l and q in l][0]
            uu = [x for x in lin if x not in setR]
            last = [c for c in cl if uu and uu[0] in c]
            rest = [c for c in cl if not (uu and uu[0] in c)]
        rest.sort(key=lambda c: clave(c, a, setR, sigma, s))
        st.append((q, rest + last))
        Q.discard(q)
    return st

def wf(c, a, setR):
    return max([a[x] for x in c if x in setR] or [0])
CLAVES = {
 "ficha_dec": lambda c, a, R, sg, s: (-wf(c, a, R), -sum(a[x] for x in c)),
 "ficha_inc_pureL_fin": lambda c, a, R, sg, s: (wf(c, a, R) == 0, wf(c, a, R), sum(a[x] for x in c)),
 "total_dec": lambda c, a, R, sg, s: -sum(a[x] for x in c),
 "total_inc": lambda c, a, R, sg, s: sum(a[x] for x in c),
 "pureL_primero_ficha_dec": lambda c, a, R, sg, s: (wf(c, a, R) > 0, -wf(c, a, R)),
}

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    res = {n: 0 for n in CLAVES}; res["alguna"] = 0; hechas = 0
    while hechas < cnt:
        k = rng.choice([4, 5, 6])
        g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
        G = rng.choice([2, 3, 4, 6])
        a = {r: rng.randint(G + 1, G + rng.choice([2, 5, 15])) for r in g.R}
        for u in g.L: a[u] = rng.randint(1, G)
        hechas += 1
        alguna = False
        for n, cl in CLAVES.items():
            ok = False
            for r1 in g.R:
                for desempate in (0, 1):
                    resto = sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], r if desempate == 0 else ''.join(reversed(r))))
                    if desempate: resto = sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], -int(r[1:])))
                    if check_1axis(g, a, pila(g, a, [r1] + resto, cl))[0]: ok = True; break
                if ok: break
            res[n] += ok; alguna |= ok
        res["alguna"] += alguna
    print(cnt, res)
