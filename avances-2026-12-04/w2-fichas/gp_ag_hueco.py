# Instancias del hueco (CW falla): ¿cubre RS1? ¿que fraccion de ordenes sigma tiene pila (P1)?
# Uso: python3 gp_ag_hueco.py SEMILLA CANTIDAD K MAXR MAXL [TOPE]
import random, sys, os, itertools, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW
from gp5_4_ag_buscar import search_sigma
from gp_ag_rs1 import hipotesis, pila_rs1
from gp5_4_ag_lib import check_1axis
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)

def rs1_aplica(g, a):
    for r1 in g.R:
        resto = [r for r in g.R if r != r1]
        # desempates: todas las permutaciones que respetan el orden decreciente (tope 50)
        bloques = {}
        for r in resto: bloques.setdefault(a[r], []).append(r)
        pesos = sorted(bloques, reverse=True)
        cnt = 0
        for combo in itertools.product(*[itertools.permutations(bloques[p]) for p in pesos]):
            cnt += 1
            if cnt > 50: break
            sigma = [r1] + [x for b in combo for x in b]
            for h in [None] + g.L:
                if hipotesis(g, a, sigma, h):
                    assert check_1axis(g, a, pila_rs1(g, a, sigma, h))[0]
                    return True
    return False

if __name__ == "__main__":
    seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); tope = int(sys.argv[6]) if len(sys.argv) > 6 else 60
    rng = random.Random(seed); n = 0; rs1 = 0; frac = []; sinpila = 0; topes = 0; t0 = time.time()
    while n < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        if CW.certificado_cw(g, a) is not None: continue
        n += 1
        rs1 += rs1_aplica(g, a)
        sigs = list(itertools.permutations(g.R)); rng.shuffle(sigs); sigs = sigs[:24]
        try:
            signal.alarm(tope); fail = set()
            res = [search_sigma(g, a, s, fail) is not None for s in sigs]; signal.alarm(0)
            frac.append(sum(res) / len(res))
            if not any(res): sinpila += 1; print("SIN PILA en 24 sigmas", pos, a, flush=True)
        except Tope:
            topes += 1
    print("hueco k=%d R 1..%d L 2..%d: instancias %d, RS1 aplica %d, sin pila en los sigma probados %d, tope %d" % (k, maxr, maxl, n, rs1, sinpila, topes))
    if frac:
        print("   fraccion de sigma con pila: minimo %.2f, media %.3f, instancias con todos los sigma %d de %d  (%.0f s)" % (min(frac), sum(frac)/len(frac), sum(1 for f in frac if f == 1), len(frac), time.time() - t0))
