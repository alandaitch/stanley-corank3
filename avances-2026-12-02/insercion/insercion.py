# Lema de insercion de puntos privados en el modelo de fichas (H4R, Lema de fichas).
# Posiciones: cada recta {i, j} de R tiene una posicion pos[frozenset((i, j))] (un punto de L o un fantasma).
# Una fusion es una posicion compartida por dos rectas disjuntas.
# (F): para cada transicion s -> s+1 y cada segmento inicial P de omega:  0 <= D_s(P) <= a(r_{s+1}).
import itertools, random, sys

def chequear_F(sigma, omega, pos, a):
    """Devuelve None si (sigma, omega) cumple (F) con pesos a; si no, la primera violacion."""
    k = len(sigma)
    lugar = {p: i for i, p in enumerate(omega)}
    for s in range(k - 1):
        rs, rn = sigma[s], sigma[s + 1]
        delta = [0] * (len(omega) + 1)
        for t in range(s + 1, k):
            delta[lugar[pos[frozenset((rs, sigma[t]))]]] += a[sigma[t]]
        for t in range(s + 2, k):
            delta[lugar[pos[frozenset((rn, sigma[t]))]]] -= a[sigma[t]]
        acc = 0
        for i in range(len(omega)):
            acc += delta[i]
            if acc < 0 or acc > a[rn]:
                return (s, i, acc, a[rn])
    return None

def insertar(sigma, omega, pos, e, j):
    """Inserta el punto privado e despues de sigma[j-1] (j >= 1). Devuelve (sigma, omega) nuevos.
    Las posiciones nuevas son pos[{e, x}] para x en sigma. Bloque B al principio; el resto a la izquierda de su ancla."""
    assert 1 <= j <= len(sigma)
    B = [pos[frozenset((e, sigma[i]))] for i in range(j)]
    om = list(omega)
    if j < len(sigma):
        d = sigma[j - 1]
        for t in range(j, len(sigma)):
            ancla = pos[frozenset((d, sigma[t]))]
            i = om.index(ancla)
            om.insert(i, pos[frozenset((e, sigma[t]))])
    return sigma[:j] + [e] + sigma[j:], B + om

def una_fusion(k, a, rng=None):
    """R = {0..k-1}; fusion entre las rectas {0,1} y {2,3}. Devuelve (sigma, omega, pos) segun el Teorema G1."""
    pos = {}
    for i, j in itertools.combinations(range(k), 2):
        pos[frozenset((i, j))] = ("h", i, j)
    pos[frozenset((2, 3))] = pos[frozenset((0, 1))]
    # q = el mas pesado de los cuatro fusionados; p = su pareja; r, s = la otra pareja en orden decreciente
    orden = lambda x: (-a[x], x)
    q = min(range(4), key=orden)
    p = {0: 1, 1: 0, 2: 3, 3: 2}[q]
    otros = sorted([x for x in range(4) if x not in (p, q)], key=orden)
    r, s = otros
    P = lambda x, y: pos[frozenset((x, y))]
    sigma = [p, q, r, s]
    omega = [P(p, s), P(q, s), P(p, q), P(q, r), P(p, r)]
    priv = list(range(4, k))
    if rng: rng.shuffle(priv)
    for e in priv:
        # rango de e en el orden decreciente de sigma[1:]
        j = 1
        while j < len(sigma) and orden(sigma[j]) < orden(e): j += 1
        sigma, omega = insertar(sigma, omega, pos, e, j)
    return sigma, omega, pos

if __name__ == "__main__":
    rng = random.Random(11)
    tot = 0; fallas = 0
    for it in range(4000):
        k = rng.randint(4, 12)
        modo = rng.randint(0, 3)
        if modo == 0: a = [rng.randint(1, 5) for _ in range(k)]
        elif modo == 1: a = [rng.randint(1, 100) for _ in range(k)]
        elif modo == 2: a = [rng.choice([1, 1, 2, 50, 51]) for _ in range(k)]
        else: a = [2 ** rng.randint(0, 12) for _ in range(k)]
        sigma, omega, pos = una_fusion(k, a, rng)
        assert sorted(sigma) == list(range(k)) and len(set(omega)) == len(omega) == k * (k - 1) // 2 - 1
        v = chequear_F(sigma, omega, pos, a)
        tot += 1
        if v is not None:
            fallas += 1
            if fallas <= 5: print("FALLA", k, a, sigma, v)
    print("una fusion: casos", tot, "fallas", fallas)
