# Busqueda exhaustiva en una grilla chica: 5 apices de R (sin pedir posicion general)
# mas una recta horizontal por cada altura de cruce. Calcula Phi_A exacto (arreglo.py)
# y registra que clases (estructura de R, patron de fusiones, todos los anfitriones presentes) salen.
# Uso: python3 buscar_lr.py G [k]
import sys, os, itertools, json, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-29", "arreglos"))
import arreglo

def altura_par(c, d):
    """Altura natural de la recta por dos apices: cruce si el par es generico; b comun si comparten altura."""
    (a1, b1), (a2, b2) = c, d
    if b1 == b2: return b1
    if a1 == a2: return "BAJA"          # haz sur: sirve una recta por debajo de todo
    if b1 - a1 == b2 - a2: return "ALTA"  # haz noreste: sirve una recta por encima de todo
    be1, be2 = b1 - a1, b2 - a2
    return max(a1, a2) + min(be1, be2)

def canon(k, lines_R, hosts):
    """Forma canonica de (rectas de R, grupos por anfitrion) bajo permutaciones de R."""
    best = None
    for pm in itertools.permutations(range(k)):
        ls = sorted(tuple(sorted(pm[x] for x in l)) for l in lines_R)
        gs = sorted(tuple(sorted(tuple(sorted(pm[x] for x in l)) for l in g)) for g in hosts)
        key = (tuple(ls), tuple(gs))
        if best is None or key < best: best = key
    return best

def evaluar(apR):
    k = len(apR)
    hs = set()
    bs = [b for a, b in apR]
    for c, d in itertools.combinations(apR, 2):
        h = altura_par(c, d)
        if h == "BAJA": h = min(bs) - 1
        elif h == "ALTA": h = max(bs) + 1
        hs.add(h)
    hs = sorted(hs, reverse=True)
    if len(hs) < 2: return None
    bmin = min(b for a, b in apR); amax = max(a for a, b in apR)
    X0 = amax + (max(hs) - bmin) + 2
    ap = list(apR) + [(X0, h) for h in hs]
    cel = arreglo.celdas(ap)
    phi, nc = arreglo.suma_formal(cel)
    m = len(ap)
    big = arreglo.matroide_de(phi, m)
    if big is None: return None
    # rectas de N: grandes y pares
    Rset = set(range(k))
    par_en = {}
    for L in big:
        for pr in itertools.combinations(L, 2): par_en[pr] = L
    lines_R = set(); host_of = {}
    for p, q in itertools.combinations(range(k), 2):
        L = par_en.get((p, q))
        if L is None:
            return None  # alguna recta de R sin anfitrion: no es el caso de todos presentes
        lr = tuple(x for x in L if x < k); us = [x for x in L if x >= k]
        if len(us) != 1: return None
        lines_R.add(lr); host_of[lr] = us[0]
    # todas las rectas del haz deben ser anfitrionas
    usados = set(host_of.values())
    if len(usados) != len(hs): return None
    grupos = {}
    for lr, u in host_of.items(): grupos.setdefault(u, []).append(lr)
    hosts = [g for g in grupos.values()]
    return canon(k, lines_R, hosts), ap

if __name__ == "__main__":
    G = int(sys.argv[1]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    pts = [(x, y) for x in range(G + 1) for y in range(G + 1)]
    vistos = {}
    t0 = time.time(); n = 0
    for apR in itertools.combinations(pts, k):
        if min(a for a, b in apR) != 0 or min(b for a, b in apR) != 0: continue
        n += 1
        r = evaluar(apR)
        if r is None: continue
        key, ap = r
        if key not in vistos:
            vistos[key] = ap
            nf = sum(1 for g in key[1] if len(g) >= 2)
            tri = [l for l in key[0] if len(l) >= 3]
            print("NUEVA clase: ternas %s fusiones %d grupos %s apices %s" % (tri, nf, [g for g in key[1] if len(g) >= 2], ap)); sys.stdout.flush()
        if n % 50000 == 0:
            print("... %d configuraciones, %d clases, %.0f s" % (n, len(vistos), time.time() - t0)); sys.stdout.flush()
    print("FIN G=%d k=%d: %d configuraciones, %d clases, %.0f s" % (G, k, n, len(vistos), time.time() - t0))
    json.dump([{"rectas_R": [list(l) for l in key[0]], "grupos": [[list(l) for l in g] for g in key[1]], "apices": ap} for key, ap in vistos.items()],
              open(os.path.join(AQUI, "busqueda_G%d_k%d.json" % (G, k)), "w"), indent=1)
