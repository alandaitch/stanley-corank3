"""Realizabilidad: que geometrias de los catalogos salen de un arreglo tropical.

Uso: python3 realizar.py m segundos semilla [salida.pkl]
Muestrea apices enteros en cajas chicas, con tres modos: generico, libre (coordenadas repetidas)
y haces (apices sobre rectas comunes). Un arreglo realiza S si Phi_A = Phi_S (criterio del Teorema B').
Guarda, por geometria del catalogo, un arreglo generico (si lo hay) y uno cualquiera.
"""
import itertools
import pickle
import random
import sys
import time
from arreglo import celdas, suma_formal, matroide_de, generico, geom


def invariante(m, big):
    """Invariante de isomorfismo por refinamiento de colores (puntos y rectas grandes)."""
    col = [0] * m
    for _ in range(4):
        lcol = [tuple(sorted(col[p] for p in L)) for L in big]
        nuevo = []
        for p in range(m):
            nuevo.append((col[p], tuple(sorted(lcol[i] for i, L in enumerate(big) if p in L))))
        orden = {c: i for i, c in enumerate(sorted(set(nuevo)))}
        col = [orden[c] for c in nuevo]
    lcol = sorted(tuple(sorted(col[p] for p in L)) for L in big)
    return (tuple(sorted(col)), tuple(lcol))


def canon(m, big):
    """Forma canonica exacta (minimo sobre permutaciones); solo para desempatar."""
    mejor = None
    for perm in itertools.permutations(range(m)):
        k = tuple(sorted(tuple(sorted(perm[p] for p in L)) for L in big))
        if mejor is None or k < mejor:
            mejor = k
    return mejor


def muestra(m, rng):
    modo = rng.random()
    B = rng.randint(m - 1, 2 * m + 2)
    if modo < 0.45:
        while True:
            xs = rng.sample(range(B + 1), m)
            ys = rng.sample(range(B + 1), m)
            ap = list(zip(xs, ys))
            if len(set(x - y for x, y in ap)) == m:
                return ap
    if modo < 0.7:
        while True:
            ap = [(rng.randrange(B), rng.randrange(B)) for _ in range(m)]
            if len(set(ap)) == m:
                return ap
    # haces: uno o dos grupos de apices sobre rectas comunes
    while True:
        ap = []
        resto = m
        for _g in range(rng.randint(1, 2)):
            if resto < 2:
                break
            k = rng.randint(2, resto)
            dire = rng.choice([(1, 0), (0, 1), (1, 1)])
            base = (rng.randrange(B), rng.randrange(B))
            for t in rng.sample(range(-B, B + 1), k):
                ap.append((base[0] + t * dire[0], base[1] + t * dire[1]))
            resto -= k
        while len(ap) < m:
            ap.append((rng.randrange(-B, 2 * B), rng.randrange(-B, 2 * B)))
        if len(set(ap)) == m:
            return ap


if __name__ == "__main__":
    m = int(sys.argv[1])
    seg = float(sys.argv[2])
    rng = random.Random(int(sys.argv[3]))
    sal = sys.argv[4] if len(sys.argv) > 4 else None
    cat = geom.catalogo(m)
    inv = {}
    for gi, big in enumerate(cat):
        inv.setdefault(invariante(m, big), []).append(gi)
    choques = {k: v for k, v in inv.items() if len(v) > 1}
    print("m", m, "geometrias", len(cat), "invariantes distintos", len(inv), "choques", len(choques), flush=True)
    canones = {}
    if choques:
        for k, v in choques.items():
            for gi in v:
                canones[canon(m, cat[gi])] = gi
    hallado = {}      # gi -> (apices, generico)
    hallado_gen = {}  # gi -> apices genericos
    t0 = time.time()
    n = mat = 0
    while time.time() - t0 < seg:
        ap = muestra(m, rng)
        n += 1
        phi, _ = suma_formal(celdas(ap))
        big = matroide_de(phi, m)
        if big is None:
            continue
        mat += 1
        k = invariante(m, big)
        if k not in inv:
            print("fuera del catalogo?", ap, big, flush=True)
            continue
        if len(inv[k]) == 1:
            gi = inv[k][0]
        else:
            gi = canones[canon(m, big)]
        g = generico(ap)
        if gi not in hallado:
            hallado[gi] = (ap, g)
        if g and gi not in hallado_gen:
            hallado_gen[gi] = ap
    print("muestras", n, "matroidales", mat, "realizadas", len(hallado), "de", len(cat),
          "con arreglo generico", len(hallado_gen), flush=True)
    for gi, big in enumerate(cat):
        tam = sorted(len(L) for L in big)
        est = "GEN" if gi in hallado_gen else ("DEG" if gi in hallado else "no")
        ap = hallado_gen.get(gi) or (hallado[gi][0] if gi in hallado else None)
        print(m, gi, est, "rectas", tam, big, "apices", ap, flush=True)
    if sal:
        pickle.dump({"m": m, "hallado": hallado, "hallado_gen": hallado_gen}, open(sal, "wb"))
