# Sistema de pistas hallado a mano para una falla de la regla voraz (semilla 3, x=12, u0=12, a0=0).
# R^U = (52, 13, 1). Pistas: (8,6,1), (9,7), (2), (3), (4), (5), (10), (11) y cuatro vacías.
# Se arma la pila del Teorema P y se verifica contra h.
import sys, random, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from haz import pisos_finos, anidan, verificar
rng = random.Random(3); c0 = 0
while c0 < 1500:
    q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(2, min(len(resto), 24)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    c0 += 1
    if q == 11 and len(X) == 12 and nu == 12 and len(C[0]) == 12:
        L0g = C[0]
        haces = [[len(L) - 1 for L in G.lines if u in L and L != L0g] for u in U]
        RU = [sum(max(0, m - c) for h in haces for m in h) for c in range(1, 4)]
        pistas = [[8, 6, 1], [9, 7], [2], [3], [4], [5], [10], [11], [], [], [], []]
        assert RU == [sum(t[c] for t in pistas if len(t) > c) for c in range(3)], RU
        pf, why = pisos_finos(len(G.pts), 12, [], pistas)
        pisos = [(2, [2*x - (1 if t == 'e' else 0) for x, t, i in piso]) for piso in pf]
        assert all(anidan(a[1], b[1], 2) for a, b in zip(pisos, pisos[1:]))
        r = {"n": G.n, "K": K, "RU": RU, "verificador": verificar(G, pisos)[1], "pisos": [c for _, c in pisos]}
        print(json.dumps(r)); open("pistas_a_mano.log", "w").write(json.dumps(r) + "\n"); break
