# Corolario C1 en sus bordes: elige L0' y u0 para que valga exactamente una condición de C1
# (a0 = J+1 con u0 en {4,5}; a0 = 2J+3 con u0 = 3; a0 = 3J+4 con u0 = 2, o cerca), y comprueba
# (H3), (H4) y el ideal contra h. Una (H3) o (H4) falsa refutaría la prueba de C1.
import sys, random, time, itertools
from rv_geo import pg2, completar
from rv_pesos import armar_N, es_lineal_pesos, teorema_C

semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
segundos = float(sys.argv[2]) if len(sys.argv) > 2 else 60
rng = random.Random(semilla)
planos = {q: pg2(q) for q in (3, 5, 7)}
t0 = time.time()
st = dict(inst=0, ok=0, hipfalla=0, idealfalla=0, borde=0, u4=0, u3=0, u2=0)
while time.time() - t0 < segundos:
    if rng.random() < 0.5:
        q = rng.choice((3, 5, 7))
        pts, lines = planos[q]
        k = rng.randint(8, min(len(pts), 40))
        sub = sorted(rng.sample(range(len(pts)), k))
        idx = {p: i for i, p in enumerate(sub)}
        LS = [frozenset(idx[p] for p in y if p in idx) for y in lines]
        LS = [y for y in LS if len(y) >= 2]
        m = k
        L0 = None
    else:  # abstracto: L0' grande y X con pocos bloques
        a0 = rng.randint(1, 16 if len(sys.argv) <= 3 else 30)
        x = rng.randint(2, 12)
        m = a0 + x
        L0 = frozenset(range(a0))
        X = list(range(a0, m))
        largas = [L0] if a0 >= 2 else []
        us = {frozenset(c) for c in itertools.combinations(L0, 2)}
        for _ in range(rng.randint(0, 3)):
            tam = rng.choice((3, 3, 4, 5))
            if tam > x:
                continue
            for _i in range(30):
                B = frozenset(rng.sample(X, tam - 1) + ([rng.randrange(a0)] if rng.random() < 0.4 else [rng.choice(X)]))
                if len(B) < 3:
                    continue
                ps = {frozenset(c) for c in itertools.combinations(B, 2)}
                if not ps & us:
                    largas.append(B)
                    us |= ps
                    break
        LS = completar(m, [tuple(sorted(y)) for y in largas])
    if any(len(y) == m for y in LS):
        continue
    if "L0" in dir() and L0 is not None and len(L0) >= 2 and rng.random() < 0.8:
        L0p = L0
    elif rng.random() < 0.7:
        L0p = rng.choice([y for y in LS])
    else:
        L0p = frozenset([rng.randrange(m)])
    X = [p for p in range(m) if p not in L0p]
    if len(X) < 2:
        continue
    a0 = len(L0p)
    J = max([len(y) - 2 for y in LS if y != L0p] + [0])
    opciones = []
    if a0 >= J + 1 and a0 >= 1:
        opciones += [4, 5]
    if a0 >= 2 * J + 3:
        opciones.append(3)
    if a0 >= 3 * J + 4:
        opciones.append(2)
    if not opciones:
        continue
    u0 = min(opciones) if (len(sys.argv) > 3 and rng.random() < 0.8) else rng.choice(opciones)
    D = armar_N(m, LS, L0p, u0, rng, frac=1.0)
    assert es_lineal_pesos(D)
    st["inst"] += 1
    st["u%d" % min(u0, 4)] += 1
    st["borde"] += (a0 == J + 1 and u0 >= 4) or (a0 == 2 * J + 3 and u0 == 3) or (a0 == 3 * J + 4 and u0 == 2)
    res = teorema_C(D, rng.choice(("literal", "recorte")), rng.choice(("rondas", "103", "inverso")),
                    "ultima_medio", "lemaS", True)
    if not (res["H3"] and res["H4"]):
        st["hipfalla"] += 1
        print("HIPÓTESIS FALSA bajo C1", a0, J, u0, D["E"], D["Npar"], D["x"], res)
        continue
    if res.get("criterio") and res.get("ideal"):
        st["ok"] += 1
    else:
        st["idealfalla"] += 1
        print("FALLA", res)
print(st)
