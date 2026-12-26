#!/usr/bin/env python3
"""Controles extra de la revision: Lemas L, E, G, procedimiento DP, contraejemplos de P2,
conteos de P2. Uso: python3 revision_HI2_extras.py <seccion> [semilla] [cantidad]
Secciones: lemas, dp, p2fam, p2exh, k5"""
import sys, time, random, itertools
from revision_HI2_lib import *


def log(*a):
    print(*a, flush=True)


def shift(F):
    out = []
    for S in F:
        T = tuple(s - 1 for s in S if s >= 2)
        if T:
            out.append(T)
    return out


def producers(F):
    return [i for i, S in enumerate(F) if 1 in S and 2 not in S]


def rand_family(rng, n, m, maxsz=4):
    F = []
    for _ in range(m):
        sz = rng.randint(1, min(n, maxsz))
        F.append(tuple(sorted(rng.sample(range(1, n + 1), sz))))
    return F


def sec_lemas(seed, total):
    rng = random.Random(seed)
    t0 = time.time()
    # Lema L
    L = dict(premisa=0, ok=0, falla=0)
    n_ = 0
    while n_ < total:
        n = rng.randint(2, 8)
        m = rng.randint(1, 7)
        F = rand_family(rng, n, m)
        if len(producers(F)) > 1:
            continue
        n_ += 1
        if fires(shift(F), n - 1):
            L['premisa'] += 1
            if fires(F, n):
                L['ok'] += 1
            else:
                L['falla'] += 1
                log("CONTRAEJEMPLO Lema L", n, F)
    log("Lema L (<=1 productor; si F' se dispara, F se dispara):", L)
    # Lema E
    E = dict(premisa=0, ok=0, falla=0)
    n_ = 0
    while n_ < total:
        n = rng.randint(2, 8)
        m = rng.randint(1, 6)
        F = rand_family(rng, n, m)
        i = rng.randrange(m)
        S = F[i]
        trs = tramos(S)
        cand = [(p, q) for (p, q) in trs if q + 2 <= n + 0 or q + 1 <= n]
        if not cand:
            continue
        p, q = rng.choice(trs)
        j = q + 1
        if j > n or j in S or (j + 1) in S:
            continue
        n_ += 1
        F2 = list(F)
        F2[i] = tuple(sorted(set(S) | {j}))
        if fires(F2, n):
            E['premisa'] += 1
            if fires(F, n):
                E['ok'] += 1
            else:
                E['falla'] += 1
                log("CONTRAEJEMPLO Lema E", n, F, i, j)
    log("Lema E (correr un final un sitio):", E)
    # Lema G
    G = dict(premisa=0, ok=0, falla=0, con_otros_conjuntos=0)
    n_ = 0
    while n_ < total:
        n = rng.randint(3, 9)
        m = rng.randint(0, 7)
        P1 = tuple(sorted({1, 3} | set(rng.sample(range(4, n + 1), rng.randint(0, min(3, n - 3))))))
        P2 = tuple(sorted({1, 3} | set(rng.sample(range(4, n + 1), rng.randint(0, min(3, n - 3))))))
        rest = []
        for _ in range(m):
            sz = rng.randint(1, min(n - 1, 4))
            rest.append(tuple(sorted(rng.sample(range(2, n + 1), sz))))
        F = [P1, P2] + rest
        n_ += 1
        Fh = [P1, tuple(sorted(set(P2) | {2}))] + rest
        if fires(shift(Fh), n - 1):
            G['premisa'] += 1
            if rest:
                G['con_otros_conjuntos'] += 1
            if fires(F, n):
                G['ok'] += 1
            else:
                G['falla'] += 1
                log("CONTRAEJEMPLO Lema G", n, F)
    log("Lema G (dos productores gemelos):", G)
    log("tiempo %.0f s" % (time.time() - t0))


# Procedimiento DP, segun el texto
def bueno(n, F, stats):
    if not F:
        return True
    if n <= 0:
        return False
    prod = producers(F)
    if len(prod) <= 1:
        stats['L'] += 1
        return bueno(n - 1, shift(F), stats)
    p3 = [i for i in prod if 3 in F[i]]
    if len(p3) <= 1:
        if n < 2:
            return False
        no3 = [i for i in prod if 3 not in F[i]]
        elecciones = [None] if p3 else list(range(len(no3)))
        for ch in elecciones:
            F2 = list(F)
            for idx, i in enumerate(no3):
                if ch is not None and idx == ch:
                    continue
                F2[i] = tuple(sorted(set(F[i]) | {2}))
            stats['E'] += len(no3) - (0 if ch is None else 1)
            if len(producers(F2)) <= 1:
                stats['L'] += 1
                if bueno(n - 1, shift(F2), stats):
                    return True
        return False
    if len(p3) == 2 and len(prod) == 2 and all(1 not in S for i, S in enumerate(F) if i not in prod):
        for a, b in ((0, 1), (1, 0)):
            F2 = list(F)
            i2 = p3[b]
            F2[i2] = tuple(sorted(set(F[i2]) | {2}))
            stats['G'] += 1
            if bueno(n - 1, shift(F2), stats):
                return True
        return False
    return False


def sec_dp(seed, total):
    rng = random.Random(seed)
    t0 = time.time()
    stats = dict(L=0, E=0, G=0)
    si = 0
    no = 0
    falso_si = 0
    no_pero_se_dispara = 0
    n_ = 0
    while n_ < total:
        n = rng.randint(2, 9)
        # familia P2: capacidad min(2, n+1-s)
        cap = [0] + [min(2, n + 1 - s) for s in range(1, n + 1)]
        use = [0] * (n + 2)
        F = []
        for _ in range(rng.randint(1, 3 * n)):
            sz = rng.randint(2, min(n, 4)) if rng.random() < 0.8 else 1
            S = tuple(sorted(rng.sample(range(1, n + 1), sz)))
            if all(use[s] + 1 <= cap[s] for s in S):
                for s in S:
                    use[s] += 1
                F.append(S)
        if not F:
            continue
        n_ += 1
        st = dict(L=0, E=0, G=0)
        r = bueno(n, F, st)
        for key in stats:
            stats[key] += st[key]
        if r:
            si += 1
            if not fires(F, n):
                falso_si += 1
                log("FALSO SI del procedimiento", n, F)
        else:
            no += 1
            if fires(F, n):
                no_pero_se_dispara += 1
    log("familias P2 al azar (n 2..9):", n_, " procedimiento dice si:", si, " dice no se:", no,
        " falsos si:", falso_si, " no se pero se dispara:", no_pero_se_dispara)
    log("usos de lemas:", stats)
    log("tiempo %.0f s" % (time.time() - t0))


def sec_p2fam():
    log("-- familias citadas en el informe")
    casos = [("multiplicidad 3, k=7", 6, [(1, 3, 5), (1, 3, 6), (2, 3, 5)], False),
             ("fuentes distintas, k=5", 4, [(2, 3), (1, 2), (1, 3), (1, 2), (1, 4)], False),
             ("{1},{1},{2}, k=3", 2, [(1,), (1,), (2,)], True),
             ("{1,4},{1,5},{2,4}, k=6", 5, [(1, 4), (1, 5), (2, 4)], True)]
    for nombre, n, F, esperado in casos:
        r = fires(F, n)
        log("  %s: se dispara = %s (informe dice %s)" % (nombre, r, esperado))
    # sitio 3 con multiplicidad 3 cumple min(3, k-s)? (cota de P con multiplicidad 3)
    log("-- 'fuentes distintas': fuentes de los tramos")
    F = [(2, 3), (1, 2), (1, 3), (1, 2), (1, 4)]
    fu = [p - 1 for S in F for (p, q) in tramos(S) if p >= 2]
    log("  fuentes:", sorted(fu), " distintas:", len(fu) == len(set(fu)))


def p2_families(n):
    cap = [0] + [min(2, n + 1 - s) for s in range(1, n + 1)]
    types = []
    for mask in range(1, 1 << n):
        types.append(tuple(s + 1 for s in range(n) if (mask >> s) & 1))
    return cap, types


def count_p2(n):
    cap, types = p2_families(n)
    # DP sobre tipos con uso por sitio
    from collections import defaultdict
    cur = {tuple([0] * (n + 1)): 1}
    for T in types:
        nxt = defaultdict(int)
        for use, c in cur.items():
            u = list(use)
            mult = 0
            while True:
                nxt[tuple(u)] += c
                mult += 1
                good = True
                for s in T:
                    u[s] += 1
                    if u[s] > cap[s]:
                        good = False
                if not good:
                    break
        cur = nxt
    return sum(cur.values())


def enum_p2(n):
    cap, types = p2_families(n)
    types.sort(key=lambda T: (len(T), T))
    use = [0] * (n + 1)
    fam = []

    def rec(i):
        if i == len(types):
            yield list(fam)
            return
        T = types[i]
        yield from rec(i + 1)
        added = 0
        while True:
            for s in T:
                use[s] += 1
            if any(use[s] > cap[s] for s in T):
                for s in T:
                    use[s] -= 1
                break
            fam.append(T)
            added += 1
            yield from rec(i + 1)
        for _ in range(added):
            fam.pop()
            for s in T:
                use[s] -= 1
    return rec(0)


def sec_p2exh(nmax):
    for n in range(2, nmax + 1):
        c = count_p2(n)
        log("n=%d (k=%d): familias que cumplen la cota de P2 (con la familia vacia): %d" % (n, n + 1, c))
    for n in range(2, min(nmax, 6) + 1):
        t0 = time.time()
        tot = 0
        bad = 0
        for F in enum_p2(n):
            tot += 1
            if F and not fires(F, n):
                bad += 1
                if bad <= 3:
                    log("  NO SE DISPARA:", n, F)
        log("n=%d: enumeradas %d, sin disparo %d, %.0f s" % (n, tot, bad, time.time() - t0))


def sec_k5():
    log("-- todos los patrones de 5 puntos (332 etiquetados) por todos los sigma: sirve (lema) o no")
    k = 5
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    pats = []

    def rec(i, places):
        if i == len(pairs):
            pats.append([list(p) for p in places])
            return
        a, b = pairs[i]
        for pl in places:
            if all(a not in e and b not in e for e in pl):
                pl.append((a, b))
                rec(i + 1, places)
                pl.pop()
        places.append([(a, b)])
        rec(i + 1, places)
        places.pop()
    rec(0, [])
    log("patrones etiquetados de 5 puntos:", len(pats))
    nbad = 0
    npat_bad = 0
    sigs = list(itertools.permutations(range(k)))
    ejemplo = None
    for pl in pats:
        b = 0
        for sg in sigs:
            Sl = stage_sets(pl, sg)
            if not serves_lemma(Sl, k):
                b += 1
        if b:
            npat_bad += 1
            nbad += b
            if ejemplo is None or len(pl) < len(ejemplo[0]):
                ejemplo = (pl, b)
        # no se pierde ningun patron: algun sigma sirve
    log("pares (patron, sigma) que no sirven:", nbad, " patrones con algun sigma invalido:", npat_bad, "de", len(pats))
    log("ejemplo:", ejemplo)
    # algun sigma sirve para cada patron? (HI para k=5)
    sin = 0
    for pl in pats:
        if not any(serves_lemma(stage_sets(pl, sg), k) for sg in sigs):
            sin += 1
    log("patrones de 5 puntos sin ningun sigma que sirva:", sin)


if __name__ == '__main__':
    sec = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    cant = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    if sec == 'lemas':
        sec_lemas(seed, cant)
    elif sec == 'dp':
        sec_dp(seed, cant)
    elif sec == 'p2fam':
        sec_p2fam()
    elif sec == 'p2exh':
        sec_p2exh(seed)
    elif sec == 'k5':
        sec_k5()
