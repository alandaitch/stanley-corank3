"""Realizabilidad: que geometrias del catalogo (rectas de 3 puntos) son N_A de un arreglo en PG.
Busqueda al azar en cajas enteras + busqueda local dirigida por geometria."""
import pickle, random, itertools, sys, time
from trop import ray_intersections, on_line, is_PG

CAT = sys.argv[1] if len(sys.argv) > 1 else ''
T_RAND = float(sys.argv[2]) if len(sys.argv) > 2 else 60
T_DIR = float(sys.argv[3]) if len(sys.argv) > 3 else 3


def cross(c, d):
    for j in range(3):
        for k in range(3):
            r = ray_intersections(c, j, d, k)
            if r:
                return r[0]
    return None


def blocks3(ap):
    m = len(ap)
    X = {}
    for p, q in itertools.combinations(range(m), 2):
        X[(p, q)] = cross(ap[p], ap[q])
    B = set()
    for p, q, r in itertools.combinations(range(m), 3):
        if on_line(X[(p, q)], ap[r]):
            B.add((p, q, r))
    return B


def invariant(m, lines):
    deg = sorted(sum(1 for L in lines if p in L) for p in range(m))
    return (m, len(lines), tuple(deg))


def iso(m, A, B):
    A = [frozenset(L) for L in A]; Bs = set(frozenset(L) for L in B)
    if len(A) != len(Bs):
        return False
    degA = [sum(1 for L in A if p in L) for p in range(m)]
    degB = [sum(1 for L in Bs if p in L) for p in range(m)]
    perm = [-1] * m; used = [False] * m

    def ok(k):
        # comprueba rectas de A dentro de 0..k
        for L in A:
            if max(L) <= k:
                if frozenset(perm[x] for x in L) not in Bs:
                    return False
        return True

    def bt(k):
        if k == m:
            return True
        for v in range(m):
            if not used[v] and degA[k] == degB[v]:
                perm[k] = v; used[v] = True
                if ok(k) and bt(k + 1):
                    return True
                used[v] = False
        perm[k] = -1
        return False
    return bt(0)


def main():
    global targets, found, witness
    cat = pickle.load(open(CAT, 'rb'))
    targets = {}
    for m in range(4, 9):
        for idx, g in enumerate(cat[m]):
            if all(len(L) == 3 for L in g):
                targets[(m, idx)] = g
    print('geometrias con rectas de <=3 puntos (4..8 puntos):', len(targets))
    found = {}
    witness = {}


    def classify(m, B):
        key = invariant(m, B)
        for (mm, idx), g in targets.items():
            if mm == m and invariant(m, g) == key and iso(m, B, g):
                return (mm, idx)
        return None


    random.seed(7)
    seen = set()
    t0 = time.time()
    per_m = T_RAND / 5
    for m in range(4, 9):
        t1 = time.time()
        while time.time() - t1 < per_m:
            K = random.choice([2, 3, 4, 5, 6])
            ap = [(random.randint(-K, K), random.randint(-K, K)) for _ in range(m)]
            if len(set(ap)) < m or not is_PG(ap):
                continue
            B = frozenset(blocks3(ap))
            if (m, B) in seen:
                continue
            seen.add((m, B))
            c = classify(m, B)
            if c and c not in found:
                found[c] = 'azar'; witness[c] = ap
    print('azar: halladas', len(found), 'tiempo', round(time.time() - t0, 1))


    # dirigida: busqueda local
    def score(ap, g):
        B = blocks3(ap)
        G = set(tuple(sorted(L)) for L in g)
        return len(G & B) - len(B - G), B == G


    for key, g in targets.items():
        if key in found:
            continue
        m = key[0]
        t1 = time.time()
        done = False
        while time.time() - t1 < T_DIR and not done:
            K = 6
            ap = [(random.randint(-K, K), random.randint(-K, K)) for _ in range(m)]
            if not is_PG(ap):
                continue
            sc, eq = score(ap, g)
            for it in range(400):
                p = random.randrange(m)
                old = ap[p]
                ap[p] = (old[0] + random.randint(-3, 3), old[1] + random.randint(-3, 3))
                if not is_PG(ap):
                    ap[p] = old; continue
                s2, eq2 = score(ap, g)
                if s2 >= sc:
                    sc, eq = s2, eq2
                else:
                    ap[p] = old
                if eq:
                    break
            if eq:
                found[key] = 'dirigida'; witness[key] = list(ap); done = True

    print('total halladas', len(found), 'de', len(targets))
    bym = {}
    for (m, idx) in targets:
        bym.setdefault(m, [0, 0])
        bym[m][0] += 1
        if (m, idx) in found:
            bym[m][1] += 1
    print('por m: [total, realizadas]', bym)
    for key, g in targets.items():
        if key not in found:
            print('NO hallada', key, g)
    pickle.dump((targets, found, witness), open('realiza_out.pkl', 'wb'))


if __name__ == '__main__':
    main()
