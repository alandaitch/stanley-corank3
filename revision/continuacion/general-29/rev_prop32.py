"""Control de la Proposición 3.2 con el orden corregido por el revisor.

Orden: dos primeros puntos de la recta final (según pi_k), el último centro j_k, el resto de la
recta final (cada clase junta; las copias del primer punto van después del segundo), las demás
copias de j_k, y luego j_{k-1}, ..., j_1 con todas sus copias.
Para cada prefijo arma la pila real restringida y controla:
 (1) su función de Hilbert es h del prefijo;
 (2) el conjunto nuevo de caras es T_viejo + e_c (c constante) más caras nuevas;
 (3) las caras nuevas cumplen la regla de la recta; un elemento paralelo no agrega caras.
"""
import itertools
import random
from rev_geom import pg2, geometria, rango, hvec
from rev_criterio import bloques, cortes


def ideal_pila(floors, a):
    """floors: lista (j, orden de bloques) de abajo hacia arriba. Devuelve el ideal."""
    G = set()
    c = 0
    for j, orden in floors:
        orden = [B for B in orden if B]
        W = sum(a[p] for B in orden for p in B)
        cs = cortes(orden, a)
        for z in range(c, c + a[j]):
            for l in cs:
                for x in range(W - l):
                    for y in range(l):
                        G.add((x, y, z))
        c += a[j]
    return G


def hilb(G):
    d = max(sum(m) for m in G)
    h = [0] * (d + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def maximos(G):
    return {m for m in G if not any(tuple(m[k] + (k == i) for k in range(3)) in G for i in range(3))}


def buscar_pila(P, rectas, a, rng):
    """Una pila real anidada al azar (orden de borrado y de bloques), o None."""
    for _ in range(300):
        Q = set(P)
        borr = []
        while rango(Q, rectas) == 3:
            j = rng.choice(sorted(Q))
            if len(Q) - 1 < 2:
                break
            borr.append(j)
            Q.discard(j)
        if rango(Q, rectas) == 3:
            continue
        floors = []
        Q = set(P)
        for j in borr:
            Q.discard(j)
            bl = bloques(j, sorted(Q), rectas)
            rng.shuffle(bl)
            floors.append((j, bl))
        G = ideal_pila(floors, a)
        if hilb(G) == hvec((len(P), rectas), [a[p] for p in P]):
            return borr, floors, sorted(Q)
    return None


def main():
    rng = random.Random(5)
    casos = fallas = 0
    usoc = [0, 0, 0]
    pasos_nuevos = 0
    ej = None
    for _ in range(400):
        q = rng.choice([3, 5])
        pts = pg2(q)
        k = rng.randint(4, 6)
        while True:
            S = rng.sample(pts, k)
            m, rectas = geometria(S, q)
            if rango(range(k), rectas) == 3:
                break
        P = list(range(m))
        a = {p: rng.randint(1, 3) for p in P}
        r = buscar_pila(P, rectas, a, rng)
        if r is None:
            continue
        borr, floors, L = r
        jk, blk = floors[-1]
        Lord = [next(iter(B)) for B in blk]  # bloques en j_k sobre la recta final: un punto cada uno
        u, v = Lord[0], Lord[1]
        word = [u, v, jk] + [u] * (a[u] - 1) + [v] * (a[v] - 1)
        for p in Lord[2:]:
            word += [p] * a[p]
        word += [jk] * (a[jk] - 1)
        for j in reversed(borr[:-1]):
            word += [j] * a[j]
        casos += 1
        Tv = None
        ok = True
        for t in range(3, len(word) + 1):
            pre = word[:t]
            b = {p: pre.count(p) for p in set(pre)}
            presentes = set(pre)
            fl = []
            for j, bl in floors:
                if j in presentes:
                    fl.append((j, [frozenset(x for x in B if x in presentes) for B in bl]))
            G = ideal_pila(fl, b)
            pres = sorted(presentes)
            idx = {p: i for i, p in enumerate(pres)}
            sub = [frozenset(idx[x] for x in Lr if x in presentes) for Lr in rectas]
            sub = [s for s in sub if len(s) >= 2]
            sub = list(set(sub))
            hv = hvec((len(pres), sub), [b[p] for p in pres])
            if hilb(G) != hv:
                ok = False
                break
            Tn = maximos(G)
            if Tv is not None:
                nuevo = word[t - 1] not in word[:t - 1]
                bueno = False
                for c in range(3):
                    img = {tuple(x[i] + (i == c) for i in range(3)) for x in Tv}
                    if img <= Tn:
                        resto = Tn - img
                        if not nuevo and resto:
                            continue
                        if all(not (tn[c] - 1 >= x[c] and all(tn[i] <= x[i] for i in range(3) if i != c))
                               for tn in resto for x in Tv):
                            bueno = True
                            usoc[c] += 1
                            pasos_nuevos += bool(resto)
                            break
                if not bueno:
                    ok = False
                    break
            Tv = Tn
        if not ok:
            fallas += 1
            if ej is None:
                ej = (borr, word, t)
    print('Prop 3.2: pilas probadas', casos, 'fallas', fallas, ej)
    print('pasos por eje x,y,z:', usoc, 'pasos con caras nuevas:', pasos_nuevos)


if __name__ == '__main__':
    main()
