# Control de haz.py: catálogo hasta 9 puntos y subconjuntos al azar de PG(2,q).
# Sólo instancias con todas las unidades en una recta de masa máxima.
import sys, json, pickle, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas, bprima
from haz import pila_haz, verificar
from collections import Counter

def candidatos_L0(G):
    K = max(G.wl(L) for L in G.lines)
    U = set(p for p in G.pts if G.w[p] == 1)
    return [L for L in G.lines if G.wl(L) == K and U <= L]

modo = sys.argv[1]; st = Counter(); fallas = []
if modo == "catalogo":
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, mmax + 1):
        for gi, trip in enumerate(cat[m]):
            Ls = lineas(m, trip)
            if any(len(x) == m for x in Ls): continue
            for bits in range(1 << m):
                w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                G = Geo(range(m), [set(x) for x in Ls], w)
                C = candidatos_L0(G)
                if not C: continue
                st["instancias"] += 1
                res = None
                for L0 in C:
                    pisos, why = pila_haz(G, L0)
                    if pisos is not None:
                        ok, msg = verificar(G, pisos)
                        res = (ok, msg); 
                        if ok: break
                    else:
                        res = (False, why)
                if res[0]: st["ok"] += 1
                else:
                    st["falla: " + res[1][:28]] += 1
                    if len(fallas) < 40: fallas.append((m, gi, bits, res[1][:60]))
    print(json.dumps(st)); 
    for f in fallas: print("falla", f)
else:
    seed, N = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); c0 = 0
    while c0 < N:
        q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
        L0 = lines[rng.randrange(len(lines))]
        resto = [i for i in range(len(P)) if i not in L0]
        a = rng.sample(L0, rng.randint(2, len(L0)))
        X = rng.sample(resto, rng.randint(2, min(len(resto), 24)))
        pts = a + X
        nu = rng.randint(1, len(a))
        U = a[:nu]
        w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        C = [L for L in candidatos_L0(G) if set(U) <= L]
        if not C: continue
        c0 += 1; st["instancias"] += 1
        pisos, why = pila_haz(G, C[0])
        if pisos is None:
            st["falla: " + why[:28]] += 1
            if len(fallas) < 15: fallas.append((q, sorted(pts), sorted(U), why))
            continue
        ok, msg = verificar(G, pisos)
        st["ok" if ok else "mal: " + msg[:20]] += 1
        if not ok and len(fallas) < 15: fallas.append((q, sorted(pts), sorted(U), msg[:60]))
    print(json.dumps(st))
    for f in fallas: print("falla", f)
