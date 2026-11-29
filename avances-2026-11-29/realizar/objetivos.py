import os
"""Objetivos: (nombre, h, n). h por conteo de bases con actividad externa (nucleo.hvec)."""
import itertools
import pickle
import random

from nucleo import hvec

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
AG23 = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (1, 5, 6), (2, 3, 7), (0, 5, 7), (1, 3, 8), (2, 4, 6)]
# cuadrilatero completo: puntos = pares de 4 rectas; rectas grandes = las 4 rectas
_P = list(itertools.combinations(range(4), 2))
CQ = [tuple(i for i, p in enumerate(_P) if r in p) for r in range(4)]


def cat(m):
    return pickle.load(open(BASE + "catalog3_8.pkl", "rb"))[m]


def ob(nombre, m, big, w):
    return (nombre, hvec(m, big, w), sum(w))


def control():
    out = []
    for m in (4, 5, 6):
        out.append(ob("U3%d" % m, m, [], [1] * m))
    out.append(ob("U35 pesos 2,1,1,1,1", 5, [], [2, 1, 1, 1, 1]))
    out.append(ob("recta3+1", 4, [(0, 1, 2)], [1] * 4))
    out.append(ob("recta3+2", 5, [(0, 1, 2)], [1] * 5))
    out.append(ob("recta3+3", 6, [(0, 1, 2)], [1] * 6))
    out.append(ob("recta4+2", 6, [(0, 1, 2, 3)], [1] * 6))
    return out


def fano():
    return [ob("Fano w=1", 7, FANO, [1] * 7)]


def fano_w():
    return [ob("Fano w=(2,1^6)", 7, FANO, [2, 1, 1, 1, 1, 1, 1]),
            ob("Fano w=(2,2,1^5)", 7, FANO, [2, 2, 1, 1, 1, 1, 1])]


def catalogo():
    out = []
    for m in (4, 5, 6, 7):
        for i, big in enumerate(cat(m)):
            out.append(ob("cat%d_%d %s" % (m, i, list(big)), m, list(big), [1] * m))
    return out


def pesos():
    rng = random.Random(7)
    out = []
    for m in (4, 5, 6):
        for i, big in enumerate(cat(m)):
            for _ in range(2 if m < 6 else 1):
                w = [rng.randint(1, 3) for _ in range(m)]
                if sum(w) > 11:
                    w = [min(x, 2) for x in w]
                out.append(ob("cat%d_%d %s w=%s" % (m, i, list(big), w), m, list(big), w))
    return out


def especiales():
    out = [ob("AG(2,3) w=1", 9, AG23, [1] * 9), ob("cuadrilatero w=1", 6, CQ, [1] * 6)]
    for w in ([2, 1, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1], [2, 1, 1, 1, 1, 2], [3, 1, 1, 1, 1, 1], [2, 2, 2, 1, 1, 1]):
        out.append(ob("cuadrilatero w=%s" % w, 6, CQ, w))
    return out


def fano_caja():
    """Lote para la cota de la seccion 4: Fano y no-Fano."""
    nf = FANO[:-1]
    return [ob("Fano w=1", 7, FANO, [1] * 7), ob("no-Fano w=1", 7, nf, [1] * 7)]


LOTES = {"control": control, "fano": fano, "fano_w": fano_w, "catalogo": catalogo,
         "pesos": pesos, "especiales": especiales, "fano_caja": fano_caja}


def catalogo8():
    return [ob("cat8_%d %s" % (i, list(big)), 8, list(big), [1] * 8) for i, big in enumerate(cat(8))]


def fijo():
    """Objetivos para el modo FIJO=1 (n rectas distintas de peso 1)."""
    return [ob("Fano w=1", 7, FANO, [1] * 7), ob("AG(2,3) w=1", 9, AG23, [1] * 9),
            ob("cuadrilatero w=1", 6, CQ, [1] * 6), ob("no-Fano w=1", 7, FANO[:-1], [1] * 7)]


LOTES["catalogo8"] = catalogo8
LOTES["fijo"] = fijo


def cat_de(archivo, m):
    return pickle.load(open(BASE + archivo, "rb"))[m]


def catalogo9():
    return [ob("cat9_%d %s" % (i, list(big)), 9, list(big), [1] * 9) for i, big in enumerate(cat_de("catalog3_9.pkl", 9))]


def pesos78():
    rng = random.Random(78)
    out = []
    for m in (7, 8):
        lista = cat(m)
        for i, big in enumerate(lista):
            if m == 8 and i % 3:
                continue
            w = [rng.randint(1, 3) for _ in range(m)]
            while sum(w) > 13:
                w[rng.randrange(m)] = 1
            out.append(ob("cat%d_%d %s w=%s" % (m, i, list(big), w), m, list(big), w))
    return out


LOTES["catalogo9"] = catalogo9
LOTES["pesos78"] = pesos78


# O-sucesiones puras que el muestreo de espectro.py no vio en arreglos (no son vectores h de matroides)
HUECOS = [(1, 3, 6, 3), (1, 3, 4, 3, 2), (1, 3, 5, 4, 3), (1, 3, 6, 5, 2), (1, 3, 6, 5, 4), (1, 3, 6, 9, 4), (1, 3, 6, 10, 5)]
LOTES["huecosA"] = lambda: [("hueco %s" % (h,), h, len(h) + 2) for h in HUECOS[:4]]
LOTES["huecosB"] = lambda: [("hueco %s" % (h,), h, len(h) + 2) for h in HUECOS[4:]]
LOTES["huecosA2"] = lambda: [("hueco %s" % (h,), h, len(h) + 2) for h in HUECOS[1:4]]


def catalogo10():
    """Muestra de 300 de las 5249 geometrias de 10 puntos, pesos 1."""
    lista = cat_de("catalog3_10.pkl", 10)
    idx = sorted(random.Random(10).sample(range(len(lista)), 300))
    return [ob("cat10_%d %s" % (i, list(lista[i])), 10, list(lista[i]), [1] * 10) for i in idx]


LOTES["catalogo10"] = catalogo10


def todosM(n):
    """Todos los vectores h distintos de (N, a) con masa n (N de 4 a n puntos, todos los pesos)."""
    from espectro import comps
    vistos = {}
    for m in range(4, n + 1):
        lista = cat(m) if m <= 8 else cat_de("catalog3_9.pkl", 9)
        for i, big in enumerate(lista):
            for w in comps(n, m):
                h = hvec(m, list(big), list(w))
                if h not in vistos:
                    vistos[h] = "M%d: cat%d_%d %s w=%s" % (n, m, i, list(big), list(w))
    return [(v, h, n) for h, v in sorted(vistos.items())]


LOTES["todosM8"] = lambda: todosM(8)
LOTES["todosM9"] = lambda: todosM(9)
