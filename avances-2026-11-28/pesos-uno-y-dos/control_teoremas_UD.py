# Control de los teoremas U y D sobre subconjuntos aleatorios de PG(2,q), q en {3,5,7}.
# Se construye el ideal por inserción y se compara con el vector por la fórmula de soportes.
import random, sys
from nucleo import *
from insercion import build

def lines_w(pts, lines, w):
    S = set(pts)
    return [[p for p in L if p in S] for L in lines if sum(1 for p in L if p in S) >= 2]

def rank3(pts, lines):
    S = set(pts)
    return len(S) >= 3 and not any(S <= set(L) for L in lines)

def hyp_U(pts, lines, w):
    """Cada unidad está en a lo sumo una recta de masa >= 4."""
    Ls = lines_w(pts, lines, w)
    for p in pts:
        if w[p] == 1:
            if sum(1 for L in Ls if p in L and sum(w[x] for x in L) >= 4) > 1:
                return False
    return True

def hyp_D(pts, lines, w):
    """Cada doble está en a lo sumo una recta de masa >= 5."""
    Ls = lines_w(pts, lines, w)
    for p in pts:
        if w[p] == 2:
            if sum(1 for L in Ls if p in L and sum(w[x] for x in L) >= 5) > 1:
                return False
    return True

def order_by_heavy(G, cls, thr):
    """Orden de inserción: rectas pesadas (masa >= thr) por masa decreciente; luego livianos."""
    heavy = sorted([L for L in G.lines if G.wl(L) >= thr and any(p in cls for p in L)],
                   key=lambda L: -G.wl(L))
    order, seen = [], set()
    for L in heavy:
        for p in sorted(L):
            if p in cls and p not in seen:
                order.append(p); seen.add(p)
    order += [p for p in sorted(cls) if p not in seen]
    return order

def run(kind, seed, N):
    rng = random.Random(seed)
    done = fails = 0
    while done < N:
        q = rng.choice([3, 5, 7])
        P, lines = pg_lines(q)
        allp = list(range(len(P)))
        rng.shuffle(allp)
        nmaj = rng.randint(4, min(12, len(allp)))
        maj = allp[:nmaj]
        w = {p: (2 if kind == "U" else 1) for p in maj}
        minor = []
        for p in allp[nmaj:]:
            if len(minor) >= rng.randint(1, 10):
                break
            w2 = dict(w); w2[p] = (1 if kind == "U" else 2)
            pts = maj + minor + [p]
            if (hyp_U if kind == "U" else hyp_D)(pts, lines, w2):
                minor.append(p); w = w2
        pts = maj + minor
        if not minor or not rank3(pts, lines):
            continue
        G = Geo(pts, lines_w(pts, lines, w), w)
        majset = [p for p in pts if w[p] == (2 if kind == "U" else 1)]
        mincls = set(p for p in pts if p not in majset)
        if rank3(majset, lines):
            base = majset
            bk = "dilated" if kind == "U" else "dprime"
            order = order_by_heavy(G, mincls, 4 if kind == "U" else 5)
        else:
            continue  # los casos degenerados se tratan en otro control
        cert, why = build(G, base, order, bk)
        if cert is None:
            fails += 1
            print("FALLA", kind, q, pts, w, why); continue
        ok, msg = check_ideal(cert.mons, target_h(G))
        if not ok:
            fails += 1
            print("FALLA HILBERT", kind, q, pts, w, msg); continue
        done += 1
    print(kind, "verificados", done, "fallas", fails)

if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
