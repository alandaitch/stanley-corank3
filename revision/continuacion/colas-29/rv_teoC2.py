# Teorema C, casos borde: S' abstracto = L0' (a0 puntos) + X con bloques al azar dentro de X
# (J chico o cero), secantes por emparejamientos perfectos (u0=2, E=x) o casi. Ideal contra h.
import sys, random, time, itertools
from rv_geo import completar
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
segundos = float(sys.argv[2]) if len(sys.argv) > 2 else 60
rng = random.Random(semilla)
t0 = time.time()
st = dict(inst=0, hip=0, ok=0, falla=0, deltapos=0, u2Ex=0, u3=0, J0=0, nb_caso=0)
while time.time() - t0 < segundos:
    a0 = rng.randint(0, 9)
    x = rng.choice((4, 6, 8, 10, 12, 5, 7, 9))
    m = a0 + x
    L0p = frozenset(range(a0))
    X = list(range(a0, m))
    usados = set()
    largas = []
    if a0 >= 2:
        largas.append(L0p)
        usados |= {frozenset(c) for c in itertools.combinations(L0p, 2)}
    nbl = rng.choice((0, 0, 1, 2, 3))
    tam = rng.choice((3, 3, 4))
    for _ in range(nbl):
        for _i in range(50):
            B = frozenset(rng.sample(X, tam))
            ps = {frozenset(c) for c in itertools.combinations(B, 2)}
            if not ps & usados:
                largas.append(B)
                usados |= ps
                break
    # alguna recta por un punto de L0' y dos de X
    if a0 >= 1 and rng.random() < 0.5:
        for _i in range(50):
            B = frozenset([rng.randrange(a0)] + rng.sample(X, 2))
            ps = {frozenset(c) for c in itertools.combinations(B, 2)}
            if not ps & usados:
                largas.append(B)
                usados |= ps
                break
    LS = completar(m, [tuple(sorted(y)) for y in largas])
    if all(len(y) < 2 for y in LS) or any(len(y) == m for y in LS):
        continue
    u0 = rng.choice((2, 2, 2, 3, 3, 4))
    D = armar_N(m, LS, L0p, u0, rng, frac=1.0)
    assert es_lineal_pesos(D)
    st["inst"] += 1
    res = teorema_C(D, rng.choice(("literal", "recorte")), rng.choice(("rondas", "103", "inverso")),
                    rng.choice(("ultima_medio", "primera_medio")), "lemaS", True)
    if res["H3"] and res["H4"]:
        st["hip"] += 1
        st["deltapos"] += res["delta"] > 0
        st["u2Ex"] += (u0 == 2 and D["E"] == x)
        st["u3"] += u0 == 3
        st["J0"] += D["J"] == 0
        if res.get("criterio") and res.get("ideal"):
            st["ok"] += 1
        else:
            st["falla"] += 1
            print("FALLA", a0, x, u0, D["E"], D["Npar"], D["J"], res)
print(st)
