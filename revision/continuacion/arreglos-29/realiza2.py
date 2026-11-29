"""Construccion dirigida: coloca apices uno a uno. Si p cierra un bloque {p,q,r} con q,r colocados,
c_p esta en el rayo libre X + t e_j del cruce X de L_q y L_r. Reinicios al azar.
Uso: python3 realiza2.py catalogo.pkl segundos_por_geometria"""
import pickle, random, itertools, sys, time
from fractions import Fraction as Fr
from realiza import blocks3, cross, iso
from trop import is_PG, on_line

E = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}  # e_j en coordenadas (x,y,0)


def ray_dir_at(X, c):
    """j tal que c = X + t e_j, t>0 (X en rayo j de L_c)."""
    for j in range(3):
        dx, dy = E[j]
        t = Fr(c[0] - X[0], 1) / dx if dx else Fr(c[1] - X[1], 1) / dy
        if t > 0 and (X[0] + t * dx, X[1] + t * dy) == tuple(c):
            return j
    return None


def build(m, G, rng):
    G = [tuple(sorted(L)) for L in G]
    order = list(range(m)); rng.shuffle(order)
    # orden voraz: siguiente = el que cierra mas bloques
    placed = {}
    rest = set(range(m))
    while rest:
        def closes(p):
            return sum(1 for L in G if p in L and all(x in placed for x in L if x != p))
        best = max(closes(p) for p in rest)
        p = rng.choice([q for q in rest if closes(q) == best])
        cons = []
        for L in G:
            if p in L and all(x in placed for x in L if x != p):
                q, r = [x for x in L if x != p]
                X = cross(placed[q], placed[r])
                jq, jr = ray_dir_at(X, placed[q]), ray_dir_at(X, placed[r])
                if jq is None or jr is None or jq == jr:
                    return None
                j = 3 - jq - jr
                cons.append((X, j))
        if not cons:
            K = 3 * m
            c = (rng.randint(-K, K), rng.randint(-K, K))
        elif len(cons) == 1:
            X, j = cons[0]; t = rng.randint(1, 3 * m)
            c = (X[0] + t * E[j][0], X[1] + t * E[j][1])
        else:
            # interseccion de los rayos abiertos X + t e_j
            (X, j), (Y, k) = cons[0], cons[1]
            if j == k:
                return None
            (ax, ay), (bx, by) = E[j], E[k]
            det = ax * (-by) - (-bx) * ay
            rx, ry = Y[0] - X[0], Y[1] - X[1]
            t = Fr(rx * (-by) - (-bx) * ry, det); u = Fr(ax * ry - ay * rx, det)
            if t <= 0 or u <= 0:
                return None
            c = (X[0] + t * ax, X[1] + t * ay)
            for (Z, l) in cons[2:]:
                if ray_dir_at(Z, c) != l:
                    return None
        placed[p] = c
        rest.discard(p)
        ap = [placed[i] for i in sorted(placed)]
        if len(set(ap)) < len(ap) or not is_PG(ap):
            return None
        idx = sorted(placed)
        B = set(tuple(idx[i] for i in T) for T in blocks3(ap))
        want = set(L for L in G if all(x in placed for x in L))
        if B != want:
            return None
    return [placed[i] for i in range(m)]


if __name__ == '__main__':
    targets, found, witness = pickle.load(open('realiza_out.pkl', 'rb'))
    TL = float(sys.argv[1]) if len(sys.argv) > 1 else 3
    rng = random.Random(13)
    nuevos = {}
    for key, g in targets.items():
        if key in found:
            continue
        t1 = time.time(); tries = 0
        while time.time() - t1 < TL:
            tries += 1
            ap = build(key[0], g, rng)
            if ap is not None:
                assert set(blocks3(ap)) == set(tuple(sorted(L)) for L in g)
                found[key] = 'dirigida2'; witness[key] = ap; nuevos[key] = tries
                break
        print(key, 'SI' if key in found else 'NO', tries, flush=True)
    bym = {}
    for (m, idx) in targets:
        bym.setdefault(m, [0, 0]); bym[m][0] += 1
        if (m, idx) in found: bym[m][1] += 1
    print('total halladas', len(found), 'de', len(targets), bym)
    pickle.dump((targets, found, witness), open('realiza_out2.pkl', 'wb'))
