# N = L_1 ∪ L_2 ∪ {z}: L_1 = rectas horizontales (haz al este), L_2 = rectas verticales (haz al norte),
# o = L_1 ∩ L_2 = recta tropical de apice (X, Y) (esquina), z = una recta tropical comun de apice (0, 0).
# Pares emparejados por z: la horizontal de altura i y la vertical de abscisa i (i > 0) se cruzan sobre el rayo noreste de z.
import sys, os, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-29", "arreglos"))
import arreglo

def armar(hs, xs, con_o, X, Y):
    """Devuelve apices y rectas grandes esperadas. Indices: 0 = z; luego horizontales; luego verticales; luego o."""
    ap = [(0, 0)] + [(X, h) for h in hs] + [(x, Y) for x in xs]
    iz = 0; ih = {h: 1 + i for i, h in enumerate(hs)}; ix = {x: 1 + len(hs) + i for i, x in enumerate(xs)}
    io = None
    if con_o:
        io = len(ap); ap.append((X, Y))
    big = []
    L1 = [ih[h] for h in hs] + ([io] if con_o else [])
    L2 = [ix[x] for x in xs] + ([io] if con_o else [])
    if len(L1) >= 3: big.append(tuple(sorted(L1)))
    if len(L2) >= 3: big.append(tuple(sorted(L2)))
    for h in hs:
        if h > 0 and h in ix: big.append(tuple(sorted((iz, ih[h], ix[h]))))
    return ap, sorted(big)

if __name__ == "__main__":
    rng = random.Random(5)
    tot = 0; fallas = 0; ideales = 0
    for it in range(400):
        nh = rng.randint(1, 5); nx = rng.randint(1, 5)
        hs = sorted(rng.sample([v for v in range(-4, 7) if v != 0], nh), reverse=True)
        xs = sorted(rng.sample([v for v in range(-4, 7) if v != 0], nx), reverse=True)
        con_o = rng.random() < 0.6
        if nh + nx + 1 + (1 if con_o else 0) < 4: continue
        X = 20 + rng.randint(0, 3); Y = 20 + rng.randint(4, 9)   # hace falta X != Y para posicion general con z
        if rng.random() < 0.5: X, Y = Y, X
        ap, exp = armar(hs, xs, con_o, X, Y)
        cel = arreglo.celdas(ap)
        phi, nc = arreglo.suma_formal(cel)
        big = arreglo.matroide_de(phi, len(ap))
        tot += 1
        if big != exp:
            fallas += 1
            if fallas <= 6: print("FALLA", hs, xs, con_o, X, Y, big, exp)
            continue
        if rng.random() < 0.2:
            m = len(ap); pesos = [rng.randint(1, 3) for _ in range(m)]
            while sum(pesos) > 20:
                i = rng.randrange(m)
                if pesos[i] > 1: pesos[i] -= 1
            r = arreglo.analizar(ap, pesos); ideales += 1
            if not (r["puro"] and r["artiniano"] and r.get("ok_h")):
                fallas += 1; print("FALLA ideal", hs, xs, con_o, pesos)
    print("casos", tot, "ideales", ideales, "fallas", fallas)
