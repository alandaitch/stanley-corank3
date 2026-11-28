"""Lema SK, Proposicion S2, Lema F4, Teoremas B*, E y A* sobre espacios lineales reales.

Uso: python3 prueba_espacios.py semilla segundos
Familias: subconjuntos de PG(2,q) (q = 2, 3, 5, 7, 11), uniones de rectas de PG(2,q) con o sin
puntos extra, planos menos puntos, casi-lapices, rectas en posicion general (abstractas) y
espacios lineales abstractos al azar (bloques que se cortan en a lo sumo un punto, completados
con rectas de 2 puntos).
"""
import random
import sys
import time
from math import comb
from collections import Counter
from motor import datos, S2, S1star_j, S1star, phi_ok, corrida, pg_lineas, restringir, tamanos_desde_bloques, Falla
from virtual_d import algo_d

PG = {q: pg_lineas(q) for q in (2, 3, 5, 7, 11)}


def gen_pg(rng):
    q = rng.choice([2, 3, 5, 5, 7, 7, 11, 11])
    v, L = PG[q]
    modo = rng.random()
    if modo < 0.3:
        dens = rng.choice([0.3, 0.5, 0.7, 0.85, 0.95, 1.0])
        sub = [i for i in range(v) if rng.random() < dens]
    elif modo < 0.65:
        c = rng.randint(2, min(q + 1, 7))
        if rng.random() < 0.5:
            P = rng.randrange(v)
            cand = [l for l in L if P in l]
        else:
            cand = list(L)
        ls = rng.sample(cand, c)
        sub = set().union(*ls)
        sub = {x for x in sub if rng.random() < rng.choice([1.0, 1.0, 0.9, 0.7])}
        extra = rng.choice([0, 0, 1, 2, 3, q])
        sub |= set(rng.sample(range(v), extra))
        sub = list(sub)
    elif modo < 0.85:
        # plano menos s puntos, o plano afin menos puntos
        sub = set(range(v))
        if rng.random() < 0.5:
            sub -= set(rng.choice(L))
        s = rng.randint(0, v // 3)
        sub -= set(rng.sample(sorted(sub), min(s, len(sub) - 4)))
        sub = list(sub)
    else:
        # casi-lapiz dentro del plano: una recta mas un punto y algo mas
        l = rng.choice(L)
        sub = set(l) | set(rng.sample(range(v), rng.randint(1, 4)))
        sub = list(sub)
    bl = restringir(L, sub)
    return len(sub), bl, "PG(2,%d)" % q


def gen_abstracto(rng):
    modo = rng.random()
    if modo < 0.3:
        # c rectas de tamano K en posicion general, mas puntos propios
        c = rng.randint(3, 8)
        K = rng.randint(max(c - 1, 4), 14)
        pts = 0
        rectas = [set() for _ in range(c)]
        for a in range(c):
            for b_ in range(a + 1, c):
                rectas[a].add(pts)
                rectas[b_].add(pts)
                pts += 1
        for a in range(c):
            while len(rectas[a]) < K:
                rectas[a].add(pts)
                pts += 1
        n = pts
        bl = [frozenset(r) for r in rectas]
        # algunas rectas extra de 3 puntos entre puntos propios
        par = set()
        for B in bl:
            for x in B:
                for y in B:
                    if x < y:
                        par.add((x, y))
        for _ in range(rng.randint(0, 3 * n)):
            T = rng.sample(range(n), rng.choice([3, 3, 4]))
            ps = [(min(x, y), max(x, y)) for i, x in enumerate(T) for y in T[i + 1:]]
            if not any(p in par for p in ps):
                par.update(ps)
                bl.append(frozenset(T))
        return n, bl, "general"
    n = rng.randint(7, 45)
    smax = rng.randint(3, max(3, n // 2))
    par = set()
    bl = []
    for _ in range(rng.randint(1, 6 * n)):
        s = rng.randint(3, smax) if rng.random() < 0.5 else 3
        if s > n:
            continue
        T = rng.sample(range(n), s)
        ps = [(min(x, y), max(x, y)) for i, x in enumerate(T) for y in T[i + 1:]]
        if not any(p in par for p in ps):
            par.update(ps)
            bl.append(frozenset(T))
    return n, bl, "azar"


def main(semilla, seg):
    rng = random.Random(semilla)
    cnt = Counter()
    t0 = time.time()
    while time.time() - t0 < seg:
        n, bl, fam = gen_pg(rng) if rng.random() < 0.6 else gen_abstracto(rng)
        if not bl:
            continue
        K, k, big, b_real = tamanos_desde_bloques(n, bl)
        if k < 1 or not big or max(big) < 3:
            continue
        # chequeo: el espacio es lineal (bloques se cortan en <= 1 punto)
        J, b, beta, R = datos(K, k, big)
        assert b == b_real
        cnt["espacios"] += 1
        cnt[fam] += 1
        assert J <= K - 2 and J <= k - 1, "F3"
        # Lema SK y (F2)
        if not b * (K + k - 1) >= K * K * k:
            print("SK FALLA", fam, n, K, big)
            cnt["SKfalla"] += 1
        if not b >= n - 1:
            print("F2 FALLA", fam, n, K, big)
            cnt["F2falla"] += 1
        if b * (K + k - 1) - K * K * k < K + k - 1:
            cnt["SKjusta"] += 1
        # Proposicion S2
        if not S2(k, J, b):
            print("S2 FALLA", fam, n, K, big)
            cnt["S2falla"] += 1
        # Lema F4
        for j in range(0, J):
            u = beta[j + 1] - j - 1
            cota = k + (comb(u, 2) if u >= 2 else 0)
            if R[j + 1] > cota:
                print("F4 FALLA", fam, n, K, big, j)
                cnt["F4falla"] += 1
            if R[j + 1] == cota:
                cnt["F4igual"] += 1
        # Teorema E
        for j in range(1, J):
            if 2 * j >= J - 2 and not S1star_j(K, k, J, beta, R, j):
                print("E FALLA", fam, n, K, big, j)
                cnt["Efalla"] += 1
        # Teorema B*
        if phi_ok(k, J):
            cnt["ralo"] += 1
            if not S1star(K, k, J, beta, R):
                print("B* FALLA", fam, n, K, big)
                cnt["Bfalla"] += 1
        if 6 * n >= 7 * K * K - 41 * K + 79 and not phi_ok(k, J):
            print("B* aritmetica FALLA", n, K, J)
            cnt["Baritm"] += 1
        # Teorema A*
        h = S1star(K, k, J, beta, R)
        try:
            ch, _ = corrida(K, k, big, hip=h and S2(k, J, b))
        except Falla as e:
            print("FALLA DE LEMA", fam, n, K, big, e)
            cnt["lema"] += 1
            continue
        assert ch == algo_d(K, k, big)
        if h:
            cnt["S1*"] += 1
            if ch is None:
                print("CONTRAEJEMPLO A*", fam, n, K, big)
                cnt["contra"] += 1
        else:
            cnt["sinS1*"] += 1
            if ch is None:
                cnt["DfallaSinS1*"] += 1
                print("D falla (sin S1*):", fam, n, K, sorted(big, reverse=True))
        if J <= 4:
            cnt["J<=4"] += 1
        cnt["Jmax"] = max(cnt["Jmax"], J)
    print("semilla %d: %s" % (semilla, dict(cnt)), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]))
