"""Verificacion independiente de los certificados.

Para cada matroide del archivo de certificados:
  1. Revisa cada tipo: secuencia de borrado, clases = rectas por el punto, resto colineal.
  2. Reconstruye la formula con codigo propio y pide a z3 'unsat' en enteros y en reales.
  3. Sortea pesos, busca un tipo valido de la lista, arma el multicomplejo y lo verifica
     contra el h-vector calculado por definicion (fuerza bruta) cuando el tamano lo permite.
No usa las funciones de cegar.py ni de nested.py.
"""
import itertools
import json
import random
import subprocess
import sys
from math import comb


def lines_of(m, big):
    cov = set()
    for H in big:
        cov.update(itertools.combinations(sorted(H), 2))
    return [tuple(H) for H in big] + [p for p in itertools.combinations(range(m), 2) if p not in cov]


def line_of_pair(lines):
    d = {}
    for i, H in enumerate(lines):
        for p, q in itertools.permutations(H, 2):
            assert (p, q) not in d, "dos rectas comparten dos puntos"
            d[(p, q)] = i
    return d


def is_collinear(Q, lp):
    Q = sorted(Q)
    return len(Q) <= 2 or all(lp[(Q[0], q)] == lp[(Q[0], Q[1])] for q in Q[2:])


def check_type(m, lp, T):
    """Valida la estructura de un tipo de pila."""
    Q = set(range(m))
    for j, cls in T:
        assert j in Q and not is_collinear(Q, lp), "etapa invalida"
        rest = Q - {j}
        groups = {}
        for p in rest:
            groups.setdefault(lp[(j, p)], set()).add(p)
        got = sorted(tuple(sorted(c)) for c in cls)
        want = sorted(tuple(sorted(g)) for g in groups.values())
        assert got == want, "las clases no son las rectas por el punto"
        Q = rest
    assert is_collinear(Q, lp), "el resto final no es colineal"


def lower_sets(cls):
    out, low = [], []
    for c in cls[:-1]:
        low = low + list(c)
        out.append(list(low))
    return out


def term(pts):
    if not pts:
        return "0"
    return "(+ 0 " + " ".join("a%d" % p for p in pts) + ")"


def type_valid_formula(T):
    """Formula: el tipo ES valido para a."""
    conj = []
    for s in range(len(T) - 1):
        prev = lower_sets(T[s][1])
        jn = T[s + 1][0]
        for Lp in lower_sets(T[s + 1][1]):
            alts = ["(and (<= %s %s) (<= %s (+ %s a%d)))" % (term(Lp), term(L), term(L), term(Lp), jn) for L in prev]
            conj.append("(or false " + " ".join(alts) + ")")
    return "(and true " + " ".join(conj) + ")"


def z3_check(m, types, sort):
    s = ["(set-logic %s)" % ("QF_LIA" if sort == "Int" else "QF_LRA")]
    for i in range(m):
        s.append("(declare-const a%d %s)" % (i, sort))
        s.append("(assert (>= a%d 1))" % i)
    for T in types:
        s.append("(assert (not %s))" % type_valid_formula(T))
    s.append("(check-sat)")
    r = subprocess.run(["z3", "-in"], input="\n".join(s), capture_output=True, text=True)
    return r.stdout.strip()


def valid_at(T, a):
    for s in range(len(T) - 1):
        prev = [sum(a[p] for p in L) for L in lower_sets(T[s][1])]
        jn = T[s + 1][0]
        for Lp in lower_sets(T[s + 1][1]):
            lp_ = sum(a[p] for p in Lp)
            if not any(lp_ <= l <= lp_ + a[jn] for l in prev):
                return False
    return True


def hvec_def(m, lines, a):
    """h-vector de N* por definicion: suma sobre conjuntos generadores."""
    n = sum(a)
    cl = []
    for p in range(m):
        cl += [p] * a[p]
    ls = [set(H) for H in lines]
    poly = [0] * (n + 1)
    for mask in range(1 << n):
        pts = {cl[e] for e in range(n) if mask >> e & 1}
        if len(pts) >= 3 and not any(pts <= H for H in ls):
            poly[bin(mask).count("1") - 3] += 1
    r = n - 3
    coef = [0] * (r + 1)
    for k, c in enumerate(poly):
        if c:
            for i in range(k + 1):
                coef[i] += c * comb(k, i) * (-1) ** (k - i)
    return coef[::-1]


def gamma_of(T, a):
    cells, z0 = set(), 0
    for j, cls in T:
        ws = [sum(a[p] for p in c) for c in cls]
        W, low = sum(ws), 0
        st = set()
        for w in ws[:-1]:
            low += w
            st.update((x, y) for x in range(W - low) for y in range(low))
        cells.update((x, y, z) for (x, y) in st for z in range(z0, z0 + a[j]))
        z0 += a[j]
    return cells


def check_gamma(cells, h, n):
    for (x, y, z) in cells:
        assert (x == 0 or (x - 1, y, z) in cells) and (y == 0 or (x, y - 1, z) in cells) and (z == 0 or (x, y, z - 1) in cells), "no es ideal de orden"
        if x + y + z < n - 3:
            assert (x + 1, y, z) in cells or (x, y + 1, z) in cells or (x, y, z + 1) in cells, "no es puro"
    hil = [0] * (n - 2)
    for c in cells:
        hil[sum(c)] += 1
    assert hil == h, "funcion de Hilbert distinta"


if __name__ == "__main__":
    rng = random.Random(11)
    tot = brute = 0
    seen_by_m = {}
    for path in sys.argv[1:]:
        data = json.load(open(path))
        for rec in data:
            m, big = rec["m"], [tuple(H) for H in rec["big"]]
            assert rec["status"] == "PROBADO", "matroide sin probar"
            seen_by_m.setdefault(m, []).append(tuple(sorted(big)))
            lines = lines_of(m, big)
            lp = line_of_pair(lines)
            types = [[(j, [tuple(c) for c in cls]) for j, cls in T] for T in rec["types"]]
            for T in types:
                check_type(m, lp, T)
            assert z3_check(m, types, "Int") == "unsat", "z3 enteros no confirma"
            assert z3_check(m, types, "Real") == "unsat", "z3 reales no confirma"
            for _ in range(20):
                a = [rng.randint(1, 9) for _ in range(m)]
                assert any(valid_at(T, a) for T in types), "peso sin tipo valido"
            for _ in range(2):
                a = [rng.randint(1, 2) for _ in range(m)]
                if sum(a) <= 13:
                    T = next(T for T in types if valid_at(T, a))
                    check_gamma(gamma_of(T, a), hvec_def(m, lines, a), sum(a))
                    brute += 1
            tot += 1
        print(path, "ok", flush=True)
    # cobertura: los certificados de cada m deben cubrir el catalogo completo de ese m
    from catalog3 import load_catalog
    for mm in sorted(seen_by_m):
        want = sorted(tuple(sorted(tuple(H) for H in big)) for big in load_catalog(mm))
        got = sorted(seen_by_m[mm])
        if got == want:
            print("m =", mm, "cubre el catalogo completo:", len(got), "matroides")
        else:
            print("m =", mm, "NO cubre el catalogo:", len(got), "de", len(want))
    print("matroides verificadas:", tot, "multicomplejos verificados por fuerza bruta:", brute)
