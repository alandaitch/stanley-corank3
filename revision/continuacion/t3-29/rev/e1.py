"""Contraejemplos E1 y Em en AG(2,3), busqueda propia. Control del ideal con pilas halladas."""
import itertools
import random
import rgeo
from vivo import Buscador


def examinar(nombre, a, p, orden):
    g = rgeo.ag23()
    Q1 = set(range(9)) - {p}
    bl = sorted(g.bloques(p, set(range(9))))
    assert sorted(tuple(sorted(B)) for B in orden) == bl, (bl, orden)
    orden = [tuple(sorted(B)) for B in orden]
    b = Buscador(g, a)
    r = b.vivo(Q1, orden)
    vivos = 0
    tot = 0
    for o in itertools.permutations(bl):
        tot += 1
        if b.vivo(Q1, list(o)) is not None:
            vivos += 1
    masas = [sum(a[x] for x in B) for B in orden]
    print(nombre, "pesos", a, "centro", p, "orden", orden, "masas", masas,
          "vivo:", r is not None, "| ordenes vivos del piso:", vivos, "de", tot)
    return r is None


def control(n, seed):
    """Pilas halladas con pesos al azar: ideal contra h de Tutte. Y pilas no anidadas al azar."""
    rng = random.Random(seed)
    ok = bad = neg = negdet = 0
    for _ in range(n):
        g = rng.choice([rgeo.fano(), rgeo.ag23()] + rgeo.catalogo(6))
        a = [rng.randint(1, 9) for _ in range(g.m)]
        h = rgeo.h_tutte(g, a)
        b = Buscador(g, a)
        p = rng.randrange(g.m)
        if not g.rango3(set(range(g.m)) - {p}):
            continue
        pila = b.pila_con_primer_centro(p)
        if pila is None:
            print("SIN PILA", g.rectas, a, p)
            continue
        cen = [c for c, _ in pila]
        ords = [o for _, o in pila]
        an, why = rgeo.pila_anidada(g, cen, ords, a)
        e, pu, cnt = rgeo.ideal_pila(g, cen, ords, a)
        if an and e and pu and cnt == h:
            ok += 1
        else:
            bad += 1
            print("MAL", an, why, e, pu)
        # control negativo: barajar los ordenes
        ords2 = [list(o) for o in ords]
        for o in ords2:
            rng.shuffle(o)
        an2, _ = rgeo.pila_anidada(g, cen, ords2, a)
        if not an2:
            neg += 1
            e2, pu2, cnt2 = rgeo.ideal_pila(g, cen, ords2, a)
            negdet += (not e2) or (not pu2) or cnt2 != h
    print("control: pilas halladas", ok, "malas", bad, "| no anidadas", neg, "detectadas", negdet)


if __name__ == "__main__":
    examinar("E1", [72, 1328, 584, 1384, 351, 43, 1080, 1672, 138], 8, [(6, 7), (1, 3), (0, 4), (2, 5)])
    examinar("Em", [3, 25, 15, 1, 23, 8, 6, 26, 19], 0, [(3, 6), (5, 7), (1, 2), (4, 8)])
    control(150, 1)
