# Teorema RP (recta pesada), caso R en posicion general: borrar primero los puntos de L y despues R.
# Construye la pila y la controla con el verificador de otra IA (gp5_4_ag_lib.py): clases, Lema 4, y Gamma completo.
# Geometria de prueba: la de gp5 4 y sus subcasos (puntos de L presentes o ausentes, puntos libres).
# Uso: python3 recta_pesada.py SEMILLA CANTIDAD
import random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, check_1axis, full_check_1axis

def pila_rp(geo, a, orden_L):
    """orden_L: puntos de L en el orden de borrado. Devuelve la pila [(punto, clases ordenadas)]."""
    R = list(geo.R)
    j1 = max(R, key=lambda r: a[r])
    Q = set(geo.points); stages = []
    def rayos_ordenados(Q, u):
        cl = geo.classes(Q, u)
        Lc = [c for c in cl if not (c <= set(R))]           # la clase de L (resto de L), si queda
        Rc = [c for c in cl if c <= set(R)]
        prim = [c for c in Rc if j1 in c]; otros = [c for c in Rc if j1 not in c]
        return prim + otros, Lc
    # orden de borrado de R: j1, despues su companero en el rayo de u_m, despues cada rayo de u_m (liviano primero)
    um = orden_L[-1]
    Qm = set(R) | {um}
    Rc, _ = rayos_ordenados(Qm, um)
    ordR = [j1] + [x for x in Rc[0] if x != j1]
    for c in Rc[1:]: ordR += sorted(c, key=lambda r: a[r])
    for i, u in enumerate(orden_L):
        Rc, Lc = rayos_ordenados(Q, u)
        if all(len(c) == 1 for c in Rc):      # punto libre: sus rayos refinan el orden de la etapa siguiente
            sig = next((y for y in orden_L[i + 1:] if y[0] != "f"), None)   # primer punto no libre posterior
            if sig is None: orden = ordR
            else:
                Rs, _ = rayos_ordenados(set(R) | {sig}, sig)
                orden = [x for c in Rs for x in sorted(c, key=lambda r: (r != j1, a[r]))]
            Rc = [frozenset([x]) for x in orden]
        stages.append((u, Rc + Lc)); Q.discard(u)
    for i in range(len(ordR) - 2):
        r = ordR[i]
        stages.append((r, [frozenset([x]) for x in ordR[i + 1:]])); Q.discard(r)
    return stages

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = mal = neg_falla = neg_total = gamma_ok = 0
    for it in range(cnt):
        pres = set(x for x in ["A", "B", "C", "h1", "h2", "h3", "h4"] if rng.random() < 0.7)
        nfree = rng.randint(0, 2)
        g = Geo(pres, nfree)
        if len(g.L) < 2: continue
        a = {r: rng.randint(1, 5) for r in g.R}
        aR = sum(a[r] for r in g.R); mx = max(a[r] for r in g.R)
        libres = [x for x in g.L if x[0] == "f"]; nolibres = [x for x in g.L if x[0] != "f"]
        rng.shuffle(nolibres); rng.shuffle(libres)
        orden_L = libres + nolibres                       # libres primero; despues u_1 (peso libre) y los pesados
        for x in libres: a[x] = rng.randint(1, 9)
        for i, x in enumerate(nolibres):
            a[x] = rng.randint(1, 9) if i == 0 else aR - mx + rng.randint(0, 3)
        st = pila_rp(g, a, orden_L)
        r, msg = check_1axis(g, a, st)
        if not r: mal += 1; print("FALLA", pres, nfree, a, msg); continue
        ok += 1
        if sum(a.values()) <= 70:
            r2, msg2 = full_check_1axis(g, a, st)
            if not r2: mal += 1; print("FALLA Gamma", pres, nfree, a, msg2)
            else: gamma_ok += 1
        # control negativo: un punto no libre (no el primero) pasa a ser liviano
        if len(nolibres) >= 2:
            b = dict(a); x = rng.choice(nolibres[1:]); b[x] = rng.randint(1, max(1, (aR - mx) // 3))
            neg_total += 1
            if not check_1axis(g, b, pila_rp(g, b, orden_L))[0]: neg_falla += 1
    print("recta pesada: pilas correctas %d, fallas %d, Gamma completo correcto %d; control negativo: %d fallan de %d" % (ok, mal, gamma_ok, neg_falla, neg_total))
