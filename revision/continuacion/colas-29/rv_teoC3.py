# Teorema C con (H4) justa: X con muchas rectas de 3 o 4 puntos (sistemas parciales de ternas) y una
# recta larga opcional, a0 chico, u0 en {2,3,4}. Busca instancias con (H3),(H4) y holgura mínima en (H4).
import sys, random, time, itertools
from math import comb
from rv_geo import completar
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
seg = float(sys.argv[2]) if len(sys.argv) > 2 else 60
t0 = time.time()
st = dict(inst=0, hip=0, ok=0, falla=0, holgura0=0, deltapos=0, Wpos=0)
while time.time() - t0 < seg:
    a0 = rng.randint(0, 6)
    x = rng.randint(6, 16)
    m = a0 + x
    L0 = frozenset(range(a0))
    X = list(range(a0, m))
    us = {frozenset(c) for c in itertools.combinations(L0, 2)}
    largas = [L0] if a0 >= 2 else []
    if rng.random() < 0.4:  # recta larga en X
        tl = rng.randint(3, min(x, a0 + 2 if a0 + 2 >= 3 else 3))
        B = frozenset(rng.sample(X, tl))
        largas.append(B)
        us |= {frozenset(c) for c in itertools.combinations(B, 2)}
    tam = rng.choice((3, 3, 4))
    for _ in range(rng.randint(0, 40)):
        B = frozenset(rng.sample(X, tam) if rng.random() < 0.8 or a0 == 0 else rng.sample(X, tam - 1) + [rng.randrange(a0)])
        ps = {frozenset(c) for c in itertools.combinations(B, 2)}
        if not ps & us:
            largas.append(B)
            us |= ps
    LS = completar(m, [tuple(sorted(y)) for y in largas])
    if any(len(y) == m for y in LS):
        continue
    u0 = rng.choice((2, 2, 3, 3, 4))
    D = armar_N(m, LS, L0, u0, rng, frac=rng.choice((1.0, 1.0, 0.8)))
    assert es_lineal_pesos(D)
    st["inst"] += 1
    res = teorema_C(D, rng.choice(("literal", "recorte")), rng.choice(("rondas", "103", "inverso")),
                    rng.choice(("ultima_medio", "primera_medio")), "lemaS", True)
    if res["H3"] and res["H4"]:
        st["hip"] += 1
        J = D["J"]
        hol = D["Npar"] - ((x // 2 + comb(J + 1, 2) + res["delta"]) if J > 0 else res["delta"])
        st["holgura0"] += hol == 0
        st["deltapos"] += res["delta"] > 0
        st["Wpos"] += res.get("W", 0) > 0
        if res.get("criterio") and res.get("ideal"):
            st["ok"] += 1
        else:
            st["falla"] += 1
            print("FALLA", a0, x, u0, D["E"], D["Npar"], D["J"], res, flush=True)
print(st)
