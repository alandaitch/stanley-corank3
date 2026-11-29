"""Hipotesis UC: nivel minimo k >= 1 de una cadena universal o que termina. Calculo propio.

Uso: python3 uc.py familia instancias semilla [kmax]
"""
import itertools
import random
import sys
import rgeo
import lemas


def cuts_of(o, a):
    return tuple(rgeo.cortes(o, a))


def anida_c(ci, cs, tau):
    for l in cs:
        ok = False
        for u in ci:
            if l <= u <= l + tau:
                ok = True
                break
        if not ok:
            return False
    return True


def nivel(g, a, p, kmax):
    """Menor k (1..kmax) con cadena (p, ..., p_(k+1)) universal o que termina. None si no hay."""
    N0 = set(range(g.m))
    Q2 = N0 - {p}
    bl = g.bloques(p, N0)
    S1 = {cuts_of(list(o), a) for o in itertools.permutations(bl)}
    best = [None]

    def rec(Q, S, depth):
        # Q = puntos del piso actual (sin su centro); S = cortes sostenidos del piso actual
        # depth = cantidad de centros ya puestos
        if not g.rango3(Q):
            return
        for q in sorted(Q):
            blq = g.bloques(q, Q)
            todos = {cuts_of(list(o), a) for o in itertools.permutations(blq)}
            Sp = set()
            for cs in todos:
                for ci in S:
                    if anida_c(ci, cs, a[q]):
                        Sp.add(cs)
                        break
            k = depth  # la cadena tiene depth + 1 centros: nivel k = depth
            Q3 = Q - {q}
            if Sp and (Sp == todos or not g.rango3(Q3)):
                if best[0] is None or k < best[0]:
                    best[0] = k
            if Sp and depth + 1 <= kmax and (best[0] is None or depth + 1 < best[0]):
                rec(Q3, Sp, depth + 1)

    # iterative deepening sobre kmax
    for K in range(1, kmax + 1):
        best[0] = None
        kk = K

        def rec2(Q, S, depth):
            if not g.rango3(Q):
                return False
            for q in sorted(Q):
                blq = g.bloques(q, Q)
                todos = {cuts_of(list(o), a) for o in itertools.permutations(blq)}
                Sp = set()
                for cs in todos:
                    for ci in S:
                        if anida_c(ci, cs, a[q]):
                            Sp.add(cs)
                            break
                Q3 = Q - {q}
                if Sp and (Sp == todos or not g.rango3(Q3)):
                    return True
                if Sp and depth + 1 <= kk:
                    if rec2(Q3, Sp, depth + 1):
                        return True
            return False
        if rec2(Q2, S1, 1):
            return K
    return None


def main():
    fam, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = random.Random(seed)
    geos = {"fano": [rgeo.fano()], "ag23": [rgeo.ag23()], "cat9": rgeo.catalogo(9), "cat8": rgeo.catalogo(8)}[fam]
    hist = {}
    malos = []
    for _ in range(n):
        g = rng.choice(geos)
        modo = rng.choice(["u", "ci", "lex", "perm"])
        if modo == "perm":
            a = rng.sample(range(1, 3 * g.m), g.m)
        else:
            a = lemas.pesos(g.m, rng, modo)
        p = rng.randrange(g.m)
        if not g.rango3(set(range(g.m)) - {p}):
            continue
        k = nivel(g, a, p, kmax)
        hist[k] = hist.get(k, 0) + 1
        if k is None or k >= 2:
            malos.append((k, g.rectas if fam.startswith("cat") else fam, a, p))
    print(fam, "niveles:", hist)
    for x in malos[:4]:
        print(x)


if __name__ == "__main__":
    main()
