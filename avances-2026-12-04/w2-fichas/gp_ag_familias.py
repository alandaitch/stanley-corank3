# Busqueda hacia atras restringida a familias de ordenes. Bajo RL, con sigma al azar.
# Familia "rev": clases con ficha en orden r_k, ..., r_{s+1}; clases puras de L intercaladas libremente.
# Familia "dir": clases con ficha en orden r_{s+1}, ..., r_k; puras libres.
# Familia "libre": cualquier orden (busqueda completa, como control).
import random, sys, os, itertools, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_buscar import stage_classes
from gp5_4_ag_lib import check_1axis

def cortes(seq):
    out, s = [], 0
    for w in seq[:-1]: s += w; out.append(s)
    return out

def ordenes(cls, a, setR, sigma, s, fam):
    """Genera ordenes (listas de clases) de la etapa s segun la familia."""
    pos = {r: i for i, r in enumerate(sigma)}
    fi = [c for c in cls if c & setR]; pu = [c for c in cls if not (c & setR)]
    if fam == "libre":
        vistos = set()
        for p in itertools.permutations(cls):
            w = tuple(sum(a[x] for x in c) for c in p)
            if w in vistos: continue
            vistos.add(w); yield list(p)
        return
    fi.sort(key=lambda c: -pos[next(iter(c & setR))] if fam == "rev" else pos[next(iter(c & setR))])
    n = len(fi) + len(pu); vistos = set()
    for lugares in itertools.combinations(range(n), len(pu)):
        for pp in itertools.permutations(pu):
            out = []; it_f = iter(fi); it_p = iter(pp)
            for i in range(n): out.append(next(it_p) if i in lugares else next(it_f))
            w = tuple(sum(a[x] for x in c) for c in out)
            if w in vistos: continue
            vistos.add(w); yield out

def buscar(g, a, sigma, fam):
    cls = stage_classes(g, sigma); k = len(sigma); setR = set(g.R); fail = set()
    def rec(s, nxt):  # nxt: orden de la etapa s+1 (o None si s = k-1)
        need = cortes([sum(a[x] for x in c) for c in nxt]) if nxt is not None else []
        key = (s, frozenset(need))
        if key in fail: return None
        d = a[sigma[s + 1]] if nxt is not None else 0
        for o in ordenes(cls[s], a, setR, sigma, s, fam):
            C = set(cortes([sum(a[x] for x in c) for c in o]))
            if all(any(l in C for l in range(lp, lp + d + 1)) for lp in need):
                if s == 0: return [o]
                r = rec(s - 1, o)
                if r is not None: return r + [o]
        fail.add(key); return None
    # etapa k-1 (indice) libre: probar sus ordenes
    r = rec(k - 1, None)
    return None if r is None else [(q, o) for q, o in zip(sigma, r)]

class Tope(Exception): pass
def _al(s, f): raise Tope()

if __name__ == "__main__":
    signal.signal(signal.SIGALRM, _al)
    seed, cnt, kmax = map(int, sys.argv[1:4]); fams = sys.argv[4].split(",") if len(sys.argv) > 4 else ["rev", "dir"]
    rng = random.Random(seed); st = {f: [0, 0, 0] for f in fams}; ej = {f: [] for f in fams}
    for it in range(cnt):
        k = rng.randint(4, kmax)
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        G = rng.choice([2, 3, 4, 6]); mu = G + 1
        a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
        for u in g.L: a[u] = rng.randint(1, G)
        sigma = g.R[:]; rng.shuffle(sigma)
        for f in fams:
            try:
                signal.alarm(20); r = buscar(g, a, sigma, f); signal.alarm(0)
            except Tope:
                st[f][2] += 1; continue
            if r is not None:
                ok, msg = check_1axis(g, a, r); assert ok, msg
                st[f][0] += 1
            else:
                st[f][1] += 1
                if len(ej[f]) < 3: ej[f].append((pos, sigma, a))
    print("familia: [con pila, sin pila, tope]", st)
    for f in fams:
        for e in ej[f]: print(f, e)
