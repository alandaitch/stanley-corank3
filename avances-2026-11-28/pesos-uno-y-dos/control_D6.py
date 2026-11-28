# Control de la variante D6: cada doble en a lo sumo una recta de masa >= 6,
# con un doble inicial p* cuyas otras rectas tienen a lo sumo dos unidades.
import random, sys
from nucleo import *
from insercion import build
import control_teoremas_UD as C
def hyp6(pts, lines, w):
    Ls = C.lines_w(pts, lines, w)
    return all(sum(1 for L in Ls if p in L and sum(w[x] for x in L) >= 6) <= 1
               for p in pts if w[p] == 2)
def start(G, dbl):
    heavy = sorted([L for L in G.lines if G.wl(L) >= 6 and any(p in dbl for p in L)], key=lambda L: -G.wl(L))
    cands = []
    if heavy:
        top = G.wl(heavy[0])
        for L in heavy:
            if G.wl(L) != top: break
            for p in L:
                if p in dbl and all(sum(1 for x in M if G.w[x] == 1) <= 2 for M in G.lines if p in M and M != L):
                    cands.append((p, L))
    else:
        for p in dbl:
            Ms = sorted([M for M in G.lines if p in M], key=lambda M: -sum(G.w[x] for x in M if x != p and G.w[x] == 1))
            if all(sum(1 for x in M if G.w[x] == 1) <= 2 for M in Ms[1:]):
                cands.append((p, Ms[0]))
    return cands, heavy
seed, N = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed); done = fails = skipped = 0; mass5 = 0
while done < N:
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    allp = list(range(len(P))); rng.shuffle(allp)
    nu = rng.randint(6, 16); U = allp[:nu]
    if not C.rank3(U, lines): continue
    w = {p: 1 for p in U}; dbl = []
    target = rng.randint(3, 12)
    for p in allp[nu:]:
        if len(dbl) >= target: break
        w2 = dict(w); w2[p] = 2
        if hyp6(U + dbl + [p], lines, w2):
            dbl.append(p); w = w2
    pts = U + dbl
    G = Geo(pts, C.lines_w(pts, lines, w), w)
    cands, heavy = start(G, set(dbl))
    if not cands: skipped += 1; continue
    p0, L0 = cands[0]
    order = [p0]
    for L in ([L0] + [L for L in heavy if L != L0]):
        for p in sorted(L):
            if p in dbl and p not in order: order.append(p)
    order += [p for p in dbl if p not in order]
    if any(G.wl(L) == 5 and any(G.w[p] == 2 for p in L) and sum(1 for p in L if G.w[p] == 1) == 3 for L in G.lines):
        mass5 += 1
    cert, why = build(G, U, order, "dprime")
    if cert is None or not check_ideal(cert.mons, target_h(G))[0]:
        fails += 1; print("FALLA", why, q, pts, w); continue
    done += 1
print("D6 verificados", done, "fallas", fails, "sin arranque", skipped, "con recta {doble,3 unidades}", mass5)
