# Lema S y cuenta de restos del Teorema C, con datos numéricos al azar (exhaustivo en x chico).
import random, itertools
from rv_pesos import lema_S
rng = random.Random(1); casos = fallas = 0
for it in range(200000):
    x = rng.randint(1, 8)
    phi = [rng.randint(0, 9) for _ in range(x)]
    S = sum(phi)
    delta = rng.randint(0, min(S, x + 2))
    Z = rng.randint(0, S - delta) if S - delta >= 0 else None
    if Z is None: continue
    beta = rng.choice((1, 2))
    c = lema_S(phi, Z, beta)
    nb = sum(1 for v in c if v % 3 == beta)
    casos += 1
    if not (nb <= x - delta or nb <= 1):
        fallas += 1; print("FALLA", phi, Z, delta, beta, c)
# cuenta de restos: u0 in {2,3}, t=1; E con delta = E-(u0-2)x > 0, E <= u0*floor(x/2); Z = E + x
cr = fr = 0
for it in range(200000):
    x = rng.randint(2, 9); u0 = rng.choice((2, 3)); eps = u0 - 2
    E = rng.randint(max(0, (u0 - 2) * x + 1), u0 * (x // 2)) if u0 * (x // 2) >= (u0 - 2) * x + 1 else None
    if E is None: continue
    delta = E - (u0 - 2) * x; Z = E + x
    phi = [rng.randint(0, 12) for _ in range(x)]
    if sum(phi) < Z + delta: continue
    c = lema_S(phi, Z, 1 if eps == 0 else 2)
    cr += 1
    if sum((2 * v + eps) // 3 for v in c) < E:
        fr += 1; print("FALLA restos", x, u0, E, phi, c)
print("Lema S:", casos, "casos,", fallas, "fallas; capacidad de treses:", cr, "casos,", fr, "fallas")
