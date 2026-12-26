# ingenuo.py -- segunda implementacion, por fuerza bruta, desde las definiciones.
# No comparte codigo con rev.cpp. Sin poda ni memoria: prueba toda permutacion.
# Uso: python3 -I ingenuo.py 8
import sys, itertools

def gale_le(X, Y):
    # X <= Y: para todo umbral t, #{x>=t} <= #{y>=t}
    for t in range(0, 20):
        if sum(1 for x in X if x >= t) > sum(1 for y in Y if y >= t):
            return False
    return True

def prefixes(disp):
    out = []; cur = frozenset()
    for b in disp:
        cur = cur | frozenset(b); out.append(cur)
    return out  # incluye el total

def transition(D, E, g):
    pd = prefixes(D)[:-1]          # propios y no vacios
    pe = prefixes(E)[:-1]
    for P in pd:
        ok = False
        for V in pe:
            if len(V) == len(P) and gale_le(P, V): ok = True; break
            if len(V) == len(P) + 1 and gale_le(V, P | {g}): ok = True; break
        if not ok: return False
    return True

def blocks(L, pairs):
    used = set(a for pr in pairs for a in pr)
    return [tuple(pr) for pr in pairs] + [(i,) for i in range(L) if i not in used]

def matchings(letters, maxp):
    letters = list(letters)
    if not letters: yield []; return
    a = letters[0]; rest = letters[1:]
    for m in matchings(rest, maxp): yield m
    if maxp > 0:
        for i, b in enumerate(rest):
            for m in matchings(rest[:i] + rest[i+1:], maxp - 1): yield [(a, b)] + m

def alpha_features(C, p, h, m):
    # C: lista de bloques (tuplas). Devuelve None si m no esta entre p y h; si no, conjunto de rasgos.
    bi = {}
    for i, b in enumerate(C):
        for l in b: bi[l] = i
    if not (bi[p] < bi[m] < bi[h] or bi[h] < bi[m] < bi[p]): return None
    e1 = p if bi[p] < bi[m] else h
    e = h if e1 == p else p
    letters = list(bi.keys())
    F = set()
    for q, b in enumerate(C):
        if len(b) != 2 or not q < bi[m]: continue
        if q <= bi[e1]: F.add(1)
        if q > bi[e1] and any(bi[w] >= q and w > e1 and w != m and w != e for w in letters): F.add(2)
        if any(bi[e1] < bi[z] < q and z < e for z in letters): F.add(3)
        if e1 < e and any(bi[z] < bi[e1] and e1 < z < e for z in letters): F.add(4)
        if e < e1 and any(bi[w] < bi[z] < bi[e1] and e < w < e1 and z < e for w in letters for z in letters): F.add(5)
    return F

def main(c):
    m, n, g = c - 3, c - 2, c - 1
    tot = dict(disp=0, fuera=0, fuera_cad=0, entre=0, cont=0, cad=0, rasgo=0, err=0, conts=0)
    fin = dict(vent=0, eval=0, sin=0, err=0)   # casos finales k=0
    for h in range(4, c - 3):
        for (u, v, x, y) in itertools.combinations(range(h), 4):
            for p in range(h):
                w1 = [(p, h), (m, n)]; w2 = [(u, v), (x, y)]
                B_all = [list(pm) for pm in itertools.permutations(blocks(c - 1, w1))]
                E_all = [list(pm) for pm in itertools.permutations(blocks(c, w2))]
                viva = [any(transition(B, E, g) for E in E_all) for B in B_all]
                special = {u, v, x, y, p, h}
                for w0 in matchings(range(c - 3), 3):
                    bl = blocks(c - 2, w0)
                    final0 = (len(w0) == 1 and all((l in special or l in w0[0]) for l in range(c - 3)) and tuple(sorted(w0[0])) != (p, h))
                    if final0: fin['vent'] += 1
                    for pm in itertools.permutations(bl):
                        C = list(pm)
                        tot['disp'] += 1
                        conts = [i for i, B in enumerate(B_all) if transition(C, B, n)]
                        hc = len(conts) > 0
                        ch = any(viva[i] for i in conts)
                        fa = alpha_features(C, p, h, m)
                        if fa is None:
                            tot['fuera'] += 1
                            if ch: tot['fuera_cad'] += 1
                            else: tot['err'] += 1
                            continue
                        fb = alpha_features(C[::-1], p, h, m)
                        feat = bool(fa) or bool(fb)
                        tot['entre'] += 1; tot['cont'] += hc; tot['cad'] += ch; tot['rasgo'] += feat; tot['conts'] += len(conts)
                        if not (hc == ch == feat): tot['err'] += 1
                        if final0:
                            bi = {l: i for i, b in enumerate(C) for l in b}
                            if bi[w0[0][0]] < bi[m]:
                                fin['eval'] += 1
                                if not fa:
                                    fin['sin'] += 1
                                    if hc: fin['err'] += 1
                                elif not ch: fin['err'] += 1
    print('c =', c, tot)
    print('casos finales k=0:', fin)

if __name__ == '__main__':
    main(int(sys.argv[1]))
