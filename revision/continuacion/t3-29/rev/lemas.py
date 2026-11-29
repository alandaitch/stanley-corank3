"""Pruebas propias de los Lemas 1, 1', 2, 3a, 3b, 3c sobre transiciones reales.

Uso: python3 lemas.py transiciones semilla
"""
import itertools
import random
import sys
import rgeo


def pesos(m, rng, modo):
    if modo == "u":
        return [rng.randint(1, rng.choice([3, 9, 40, 2000])) for _ in range(m)]
    if modo == "ci":
        D = rng.choice([m, 3 * m, 20 * m])
        w0 = (m - 2) * D + 1 + rng.randint(0, 3)
        return [w0 + rng.randint(0, D) for _ in range(m)]
    if modo == "lex":
        r = list(range(m))
        rng.shuffle(r)
        w0 = (m - 2) * 2 ** (m - 1) + 1
        return [w0 + 2 ** r[x] for x in range(m)]
    raise ValueError


def ventana(S_mass, ci, tau):
    return any(S_mass <= u <= S_mass + tau for u in ci)


def main():
    n_tr, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    geos = [rgeo.fano(), rgeo.ag23(), rgeo.sts13()] + rgeo.catalogo(7) + rgeo.catalogo(8) + rgeo.catalogo(9)
    st = {k: 0 for k in ["tr", "L1", "L1f", "L1p", "L1pf", "L1p_sinhip", "L1p_sinhip_falla", "L2", "L2f",
                         "L3a", "L3af", "L3b", "L3bf", "L3c", "L3cf", "L1_qnomax"]}
    ej = []
    while st["tr"] < n_tr:
        g = rng.choice(geos)
        k = rng.randint(4, g.m)
        Q = set(rng.sample(range(g.m), k))
        if not g.rango3(Q):
            continue
        c = rng.choice(sorted(Q))
        Q1 = Q - {c}
        if not g.rango3(Q1):
            continue
        q = rng.choice(sorted(Q1))
        Q2 = Q1 - {q}
        lower = g.bloques(c, Q)
        upper = g.bloques(q, Q1)
        if len(lower) > 6 or len(upper) > 6:
            continue
        modo = rng.choice(["u", "ci", "lex"])
        a = pesos(g.m, rng, modo)
        tau = a[q]
        st["tr"] += 1
        G = [B for B in lower if q in B][0]
        pares = [B for B in lower if len(B) == 2]
        lords = [list(o) for o in itertools.permutations(lower)]
        lcuts = [rgeo.cortes(o, a) for o in lords]
        uords = [list(o) for o in itertools.permutations(upper)]

        def universal():
            for uo in uords:
                if not any(rgeo.anida(lo, uo, tau, a) for lo in lords):
                    return False, uo
            return True, None

        # Lema 1
        if len(pares) <= 1 and all(q in P for P in pares):
            st["L1"] += 1
            if a[q] < max(a[x] for x in Q1):
                st["L1_qnomax"] += 1
            u, uo = universal()
            if not u:
                st["L1f"] += 1
                ej.append(("L1", g.rectas, a, sorted(Q), c, q, uo))
        # Lema 1'
        if len(pares) == 2 and len(G) == 2:
            P1 = G
            P2 = [P for P in pares if P is not G]
            if P2:
                P2 = P2[0]
                x1 = q
                y1 = [x for x in P1 if x != q][0]
                hip = a[x1] >= max(a[P2[0]], a[P2[1]]) and a[y1] <= max(a[P2[0]], a[P2[1]])
                u, uo = universal()
                if hip:
                    st["L1p"] += 1
                    if not u:
                        st["L1pf"] += 1
                        ej.append(("L1p", g.rectas, a, sorted(Q), c, q, uo))
                else:
                    st["L1p_sinhip"] += 1
                    st["L1p_sinhip_falla"] += (not u)
        # Lema 2
        M = [P for P in pares if q not in P]
        cond1 = all(a[x] <= tau for x in Q2)
        if cond1:
            gfirst = [lo for lo in lords if lo[0] == G]
            for uo in uords:
                if len(G) == 2:
                    x0 = [x for x in G if x != q][0]
                    if tuple(uo[0]) != (x0,):
                        continue
                S = set()
                okc = True
                for B in uo[:-1]:
                    S |= set(B)
                    if sum(1 for P in M if len(set(P) & S) == 1) > 1:
                        okc = False
                        break
                if not okc:
                    continue
                st["L2"] += 1
                if not any(rgeo.anida(lo, uo, tau, a) for lo in gfirst):
                    st["L2f"] += 1
                    ej.append(("L2", g.rectas, a, sorted(Q), c, q, uo))
        # Lemas 3a, 3b, 3c con (CI)
        if modo in ("ci", "lex"):
            m = g.m
            w0 = min(a)
            eps = {x: a[x] - w0 for x in range(m)}
            qmax = all(a[q] >= a[x] for x in Q1)
            for lo in rng.sample(lords, min(6, len(lords))):
                seq = [x for B in lo for x in B]
                Usz = set()
                t = 0
                for B in lo[:-1]:
                    t += len(B)
                    Usz.add(t)
                Wk = [0]
                for x in seq:
                    Wk.append(Wk[-1] + eps[x])
                ci = rgeo.cortes(lo, a)
                X = sorted(Q1, key=lambda x: -eps[x])
                for uo in rng.sample(uords, min(6, len(uords))):
                    S = []
                    for B in uo[:-1]:
                        S = S + list(B)
                        l = len(S)
                        direct = ventana(sum(a[x] for x in S), ci, tau)
                        Uk = sum(eps[x] for x in S)
                        f3a = (l in Usz and Uk <= Wk[l]) or (l + 1 in Usz and Uk >= Wk[l + 1] - eps[q])
                        st["L3a"] += 1
                        if f3a != direct:
                            st["L3af"] += 1
                            ej.append(("L3a", g.rectas, a, sorted(Q), c, q, lo, uo, l))
                        if qmax:
                            # 3b
                            def I(kk):
                                return sum(eps[x] for x in X[:kk])
                            Xs = [x for x in X if x != q]
                            Ip = sum(eps[x] for x in Xs[:l])
                            D_ = lambda kk: I(kk) - Wk[kk]
                            Dp = Ip - Uk
                            f3b = (l + 1 in Usz and Dp <= D_(l + 1)) or \
                                  (l in Usz and D_(l) <= Dp + eps[X[0]] - eps[X[l]])
                            st["L3b"] += 1
                            if f3b != direct:
                                st["L3bf"] += 1
                                ej.append(("L3b", g.rectas, a, sorted(Q), c, q, lo, uo, l))
                        if qmax and modo == "lex":
                            def lexle(A, B):
                                A, B = set(A), set(B)
                                if A == B:
                                    return True
                                h = max(A ^ B, key=lambda x: a[x])
                                return h in B
                            T = lambda kk: seq[:kk]
                            f3c = (l in Usz and q in T(l)) or (l + 1 in Usz and q not in T(l + 1)) or \
                                  (l in Usz and q not in T(l) and lexle(S, T(l))) or \
                                  (l + 1 in Usz and q in T(l + 1) and lexle(set(T(l + 1)) - {q}, S))
                            st["L3c"] += 1
                            if f3c != direct:
                                st["L3cf"] += 1
                                ej.append(("L3c", g.rectas, a, sorted(Q), c, q, lo, uo, l))
    print(st)
    for e in ej[:6]:
        print(e)


if __name__ == "__main__":
    main()
