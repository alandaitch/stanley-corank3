"""Control propio de la construcción del Lema T en transiciones aisladas al azar.
Uso: python3 lema_t.py N semilla
"""
import random
import sys
from comun import Geo, anidada
from teo_b import geo_tres, STS, pesos


def construir(geo, a, Qs, ps, rng):
    Q1 = [x for x in Qs if x != ps]
    q = rng.choice([x for x in Q1 if a[x] == max(a[y] for y in Q1)])
    inf = geo.bloques(ps, Qs)
    sup = geo.bloques(q, Q1)
    G = [B for B in inf if q in B][0]
    x0 = [x for x in G if x != q]
    x0 = x0[0] if x0 else None
    Qpp = [x for x in Q1 if x != q]
    adjM = {x: None for x in Qpp}
    adjMp = {x: None for x in Qpp}
    for B in inf:
        if len(B) == 2 and q not in B:
            u, v = tuple(B)
            adjM[u], adjM[v] = v, u
    for B in sup:
        if len(B) == 2:
            u, v = tuple(B)
            adjMp[u], adjMp[v] = v, u
    vis = set()
    comps = []
    if x0 is not None:
        assert adjM[x0] is None and adjMp[x0] is None
        vis.add(x0)
    for x in Qpp:
        if x in vis:
            continue
        # recorrer la componente
        comp = {x}
        pila = [x]
        while pila:
            y = pila.pop()
            for z in (adjM[y], adjMp[y]):
                if z is not None and z not in comp:
                    comp.add(z)
                    pila.append(z)
        vis |= comp
        ext = [y for y in comp if (adjM[y] is None) or (adjMp[y] is None)]
        if ext:
            ini = rng.choice(ext)
            orden = [ini]
            prev = None
            while True:
                cur = orden[-1]
                nxt = [z for z in (adjM[cur], adjMp[cur]) if z is not None and z != prev and z not in orden]
                if not nxt:
                    break
                prev = cur
                orden.append(nxt[0])
            assert len(orden) == len(comp)
            comps.append(("camino", orden))
        else:
            y1 = min(comp, key=lambda y: (a[y], rng.random()))
            orden = [y1, adjM[y1]]
            while len(orden) < len(comp):
                cur = orden[-1]
                orden.append(adjMp[cur] if len(orden) % 2 == 0 else adjM[cur])
            assert adjMp[orden[-1]] == y1
            comps.append(("ciclo", orden))
    rng.shuffle(comps)
    pos = {}
    lista = ([x0] if x0 is not None else []) + [y for _, o in comps for y in o]
    for i, y in enumerate(lista):
        pos[y] = i
    excep = {}
    for tipo, o in comps:
        if tipo == "ciclo":
            excep[frozenset((o[-1], o[0]))] = pos[o[-2]] + 0.5
    oinf = [G] + sorted([B for B in inf if B != G], key=lambda B: min(pos[y] for y in B))
    osup = sorted(sup, key=lambda B: excep.get(B, min(pos[y] for y in B)))
    ci = tuple(sum(a[x] for x in B) for B in oinf)
    cs = tuple(sum(a[x] for x in B) for B in osup)
    return anidada([ci, cs], [a[ps], a[q]])


def main(N, sem):
    rng = random.Random(sem)
    tot = ok = 0
    for _ in range(N):
        if rng.random() < .4:
            v = rng.choice([7, 9, 13])
            geo = Geo(v, STS(v))
        else:
            m = rng.randint(6, 14)
            geo = Geo(m, geo_tres(m, rng))
        m = geo.m
        a = pesos(m, rng.choice(["unif", "ancho", "geo", "pocos", "casi"]), rng)
        Qs = rng.sample(range(m), rng.randint(4, m))
        if geo.colineal(Qs):
            continue
        ps = rng.choice(Qs)
        if geo.colineal([x for x in Qs if x != ps]):
            continue
        tot += 1
        ok += construir(geo, a, Qs, ps, rng)
    print("transiciones", tot, "anidadas", ok)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
