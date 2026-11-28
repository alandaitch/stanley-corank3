"""Construccion por coloreo para duales de matroides de pavimentacion (todo corrango).

N: matroide de pavimentacion de rango c sobre n puntos. Sus hiperplanos grandes tienen c o c+1 puntos.
M = N*: rango r = n - c. Variables x_1..x_c. Funcional phi(m) = sum (i-1) e_i mod (c+1).
Gamma = todos los monomios de grado <= r-2, mas A (grado r-1), mas B (grado r), con:
  R = rho monomios de grado r-1 con phi = 0 (uno por hiperplano de c+1 puntos), A = resto.
  Lam = lam monomios de grado r con phi en {1..c-1}, fuera del ideal de R (uno por hiperplano de c puntos).
  B = monomios de grado r fuera del ideal de R y fuera de Lam.
El script arma matroides al azar de ese tipo, calcula el h-vector de M por definicion y verifica Gamma.
Prueba todos los residuos t. Falla si ninguno sirve.
Uso: python3 copaving.py pruebas semilla
"""
import itertools
import random
import sys
from math import comb


def monomials(c, d):
    """Todos los vectores de exponentes de grado d en c variables."""
    if c == 1:
        return [(d,)]
    out = []
    for e in range(d + 1):
        for rest in monomials(c - 1, d - e):
            out.append((e,) + rest)
    return out


def phi(m, c):
    return sum(i * e for i, e in enumerate(m)) % (c + 1)


def up(m, l):
    return m[:l] + (m[l] + 1,) + m[l + 1:]


def down(m, k):
    return m[:k] + (m[k] - 1,) + m[k + 1:]


def build_gamma(c, r, rho, lam, rng=None, t=0):
    """Devuelve (A, B) para el residuo t, o None si los conteos no alcanzan con ese t."""
    q = c + 1
    M1 = monomials(c, r - 1)
    Mr = monomials(c, r)
    cls0 = [m for m in M1 if phi(m, c) == t]
    if len(cls0) < rho:
        return None
    if rng:
        rng.shuffle(cls0)
    R = set(cls0[:rho])
    ideal = {up(m, l) for m in R for l in range(c)}
    assert len(ideal) == c * rho, "sombras superiores no disjuntas"
    cand = [m for m in Mr if 1 <= (phi(m, c) - t) % q <= c - 1 and m not in ideal]
    if len(cand) < lam:
        return None
    if rng:
        rng.shuffle(cand)
    Lam = set(cand[:lam])
    A = set(M1) - R
    B = set(Mr) - ideal - Lam
    return A, B


def check_gamma(c, r, A, B, h):
    """Chequea ideal de orden, pureza y funcion de Hilbert contra h."""
    assert len(A) == h[r - 1] and len(B) == h[r], ("tamanos", len(A), len(B), h[r - 1], h[r])
    for d in range(r - 1):
        assert h[d] == comb(c + d - 1, d)
    for b in B:
        for k in range(c):
            if b[k]:
                assert down(b, k) in A, "B no cae en A"
    for a in A:
        assert any(up(a, l) in B for l in range(c)), "elemento de A sin multiplo en B"
    if r >= 2:
        for u in monomials(c, r - 2):
            assert any(up(u, l) in A for l in range(c)), "grado r-2 sin multiplo en A"
    return True


def random_paving_dual(n, c, rng, tries):
    """Hiperplanos grandes al azar: conjuntos de c+1 y de c puntos que comparten a lo sumo c-2 puntos."""
    big = []
    used = set()
    for _ in range(tries):
        k = rng.choice([c + 1, c + 1, c])
        H = tuple(sorted(rng.sample(range(n), k)))
        subs = set(itertools.combinations(H, c - 1))
        if subs & used:
            continue
        used |= subs
        big.append(H)
    return big


def hvec_dual_brute(n, c, big):
    """h-vector de M = N* por definicion: caras de M = complementos de generadores de N."""
    r = n - c
    bigsets = [set(H) for H in big]

    def spanning(S):
        # S genera N (rango c) si contiene c puntos independientes: no cabe en ningun hiperplano
        if len(S) < c:
            return False
        if len(S) == c - 1:
            return False
        S = set(S)
        return not any(S <= H for H in bigsets) and len(S) >= c

    f = [0] * (r + 1)
    for k in range(r + 1):
        cnt = 0
        for comp in itertools.combinations(range(n), n - k):
            if spanning(comp):
                cnt += 1
        f[k] = cnt
    # h a partir de f
    h = [0] * (r + 1)
    for j in range(r + 1):
        h[j] = sum((-1) ** (j - i) * comb(r - i, j - i) * f[i] for i in range(j + 1))
    return h


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    done = 0
    stats = {}
    while done < trials:
        c = rng.choice([3, 4, 5])
        n = rng.randint(c + 1, {3: 13, 4: 12, 5: 12}[c])
        big = random_paving_dual(n, c, rng, rng.choice([rng.randint(0, 60), 3000]))
        rho = sum(1 for H in big if len(H) == c + 1)
        lam = sum(1 for H in big if len(H) == c)
        r = n - c
        h = hvec_dual_brute(n, c, big)
        assert h[r - 1] == comb(c + r - 2, r - 1) - rho and h[r] == comb(c + r - 1, r) - c * rho - lam, (h, rho, lam)
        good = 0
        for t in range(c + 1):
            g = build_gamma(c, r, rho, lam, rng, t)
            if g is None:
                continue
            check_gamma(c, r, g[0], g[1], h)
            good += 1
        # el Lema 9 con las cotas duales garantiza algun residuo t para c <= 12
        assert good >= 1, ("sin residuo t", c, n, rho, lam)
        stats[(c, "verificado")] = stats.get((c, "verificado"), 0) + 1
        stats[(c, "residuos validos")] = stats.get((c, "residuos validos"), 0) + good
        done += 1
    print("pruebas:", done, "| detalle:", sorted(stats.items()))
