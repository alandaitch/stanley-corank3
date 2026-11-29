# Control del Teorema C de punta a punta en N al azar: subconjuntos de PG(2,q) como S', L0' una recta,
# un punto o vacía, u0 en 2..7. Cuenta instancias con (H1),(H3),(H4); verifica ideal contra h.
# Además: con (H3) sin (H4), registra si el criterio falla (no es contraejemplo, sólo alcance).
import sys, random, time
from rv_geo import pg2
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
segundos = float(sys.argv[2]) if len(sys.argv) > 2 else 120
rng = random.Random(semilla)
planos = {q: pg2(q) for q in (3, 5, 7)}
t0 = time.time()
stats = dict(inst=0, hip=0, ok=0, mal=0, crit_falla_hip=0, deltapos=0, u2Ex=0, sinH4=0, sinH4_falla=0,
             Jcero=0, a0_01=0, u0_23=0)
while time.time() - t0 < segundos:
    q = rng.choice((3, 5, 5, 7))
    pts, lines = planos[q]
    npts = len(pts)
    k = rng.randint(max(6, npts // 3), min(npts, 34))
    sub = sorted(rng.sample(range(npts), k))
    idx = {p: i for i, p in enumerate(sub)}
    LS = []
    for y in lines:
        z = frozenset(idx[p] for p in y if p in idx)
        if len(z) >= 2:
            LS.append(z)
    # rango 3
    if any(len(y) == k for y in LS):
        continue
    modo = rng.random()
    if modo < 0.6:
        big = max(len(y) for y in LS)
        cands = [y for y in LS if len(y) >= big - rng.randint(0, 3)]
        L0p = rng.choice(cands)
    elif modo < 0.8:
        L0p = frozenset([rng.randrange(k)])
    else:
        L0p = frozenset()
    u0 = rng.choice((2, 2, 3, 3, 4, 5, 6, 7))
    D = armar_N(k, LS, L0p, u0, rng, frac=rng.choice((1.0, 1.0, 0.7, 0.4)))
    if D["x"] < 2:
        continue
    assert es_lineal_pesos(D)
    stats["inst"] += 1
    var = rng.choice(("literal", "recorte"))
    orden = rng.choice(("rondas", "103", "inverso"))
    o2 = rng.choice(("ultima_medio", "primera_medio"))
    res = teorema_C(D, var, orden, o2, "lemaS", construir=True)
    if res["H3"] and res["H4"]:
        stats["hip"] += 1
        stats["deltapos"] += res["delta"] > 0
        stats["u2Ex"] += (u0 == 2 and D["E"] == D["x"])
        stats["Jcero"] += D["J"] == 0
        stats["a0_01"] += D["a0"] <= 1
        stats["u0_23"] += u0 in (2, 3)
        if not res.get("criterio"):
            stats["crit_falla_hip"] += 1
            print("CRITERIO FALLA CON HIPÓTESIS", q, k, sorted(L0p), u0, D["E"], D["Npar"], D["J"], res)
        elif res.get("ideal"):
            stats["ok"] += 1
        else:
            stats["mal"] += 1
            print("IDEAL MAL", res)
        if not res.get("c_le_v", True):
            print("c > v", res)
    elif res["H3"]:
        stats["sinH4"] += 1
        if not res.get("criterio"):
            stats["sinH4_falla"] += 1
        elif res.get("ideal") is False:
            print("IDEAL MAL sin H4", res)
print(stats)
