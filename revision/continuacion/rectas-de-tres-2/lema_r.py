"""Control del Lema R y del Lema D con casos al azar.

Lema R: compara el anidamiento real de cada corte superior con el criterio (a), (b), (c).
Modo 'ci': pesos con w0 = (m-2) D + 1 + extra (cumplen (CI)).
Modo 'borde': w0 = (m-2) D, sin (CI). Mide si el criterio deja de ser exacto.
Lema D: compara la dominancia por conteos en Top_r con sumas sobre vectores del cono.
Uso: python3 lema_r.py casos semilla
"""
import itertools
import json
import os
import random
import sys

from geo2 import Geo, orden_r1, pisos, cortes_de, en_ventana


def geo_azar(m, rng):
    ternas, usados = [], set()
    for _ in range(rng.randint(0, 3 * m)):
        t = tuple(sorted(rng.sample(range(m), 3)))
        pares = {(t[0], t[1]), (t[0], t[2]), (t[1], t[2])}
        if pares & usados:
            continue
        usados |= pares
        ternas.append(t)
    return Geo(m, ternas)


def criterio(S, l, pref_inf, q, eps):
    """(a), (b) o (c) del Lema R. pref_inf: tamaño -> conjunto del prefijo inferior."""
    U = pref_inf
    e = lambda X: sum(eps[x] for x in X)
    if l in U and l + 1 in U:
        return True, "a"
    if l in U and e(S) <= e(U[l]):
        return True, "b"
    if l + 1 in U and e(S) + eps[q] >= e(U[l + 1]):
        return True, "c"
    return False, "-"


def una(rng, modo, stats):
    m = rng.randint(5, 13)
    geo = geo_azar(m, rng)
    if geo.colineal(range(m)):
        return
    D = rng.randint(1, 25)
    w0 = (m - 2) * D + (1 + rng.randint(0, 3) if modo == "ci" else 0)
    eps = [rng.randint(0, D) for _ in range(m)]
    eps[rng.randrange(m)] = 0
    eps[rng.randrange(m)] = D
    if rng.random() < 0.4:  # muchos empates
        eps = [rng.choice([0, D // 2, D]) for _ in range(m)]
        eps[0], eps[-1] = 0, D
    a = [w0 + x for x in eps]
    p1 = rng.randrange(m)
    orden = orden_r1(geo, a, p1)
    P = pisos(geo, orden)
    if len(P) < 2:
        return
    obs = [rng.sample(Ps, len(Ps)) for Ps in P]
    for s in range(len(P) - 1):
        q = orden[s + 1]
        t = a[q]
        inf = obs[s]
        sup = obs[s + 1]
        ci = cortes_de([sum(a[x] for x in b) for b in inf])
        pref_inf, acc = {}, set()
        for b in inf[:-1]:
            acc = acc | set(b)
            pref_inf[len(acc)] = frozenset(acc)
        acc = set()
        for b in sup[:-1]:
            acc = acc | set(b)
            S = frozenset(acc)
            l = len(S)
            real = en_ventana(sum(a[x] for x in S), ci, t)
            cr, caso = criterio(S, l, pref_inf, q, eps)
            stats["cortes"] += 1
            stats["caso_" + caso] += 1
            if not (l in pref_inf or l + 1 in pref_inf):
                stats["falla_UoU1"] += 1
            if real != cr:
                stats["desacuerdos"] += 1
                if len(stats["ejemplos"]) < 3:
                    stats["ejemplos"].append({"m": m, "ternas": geo.ternas, "a": a, "orden": orden,
                                              "s": s, "S": sorted(S), "real": real, "criterio": cr})


def lema_d(rng, casos):
    """Dominancia por conteos contra sumas en el cono. Cuenta contradicciones."""
    malas = 0
    for _ in range(casos):
        m = rng.randint(3, 10)
        k = rng.randint(1, m)
        X = set(rng.sample(range(m), k))
        Y = set(rng.sample(range(m), k))
        # rango r: el punto r tiene rango r
        dom = all(len([x for x in X if x < r]) >= len([y for y in Y if y < r]) for r in range(m + 1))
        D = rng.randint(1, 30)
        ok_todos = True
        for _ in range(30):
            eps = sorted((rng.randint(0, D) for _ in range(m)), reverse=True)
            if sum(eps[x] for x in X) < sum(eps[y] for y in Y):
                ok_todos = False
        # vectores extremos del cono
        for r in range(m + 1):
            eps = [D if x < r else 0 for x in range(m)]
            if sum(eps[x] for x in X) < sum(eps[y] for y in Y):
                ok_todos = False
        if dom != ok_todos:
            malas += 1
    return malas


def main():
    casos, sem = int(sys.argv[1]), int(sys.argv[2])
    out = {}
    for modo in ("ci", "borde"):
        rng = random.Random(sem)
        st = {"cortes": 0, "desacuerdos": 0, "falla_UoU1": 0, "caso_a": 0, "caso_b": 0, "caso_c": 0,
              "caso_-": 0, "ejemplos": []}
        for _ in range(casos):
            una(rng, modo, st)
        out[modo] = st
        print(modo, {k: v for k, v in st.items() if k != "ejemplos"}, flush=True)
        for e in st["ejemplos"][:1]:
            print("  ejemplo:", e)
    rng = random.Random(sem)
    out["lema_d_contradicciones"] = lema_d(rng, casos)
    print("Lema D: contradicciones", out["lema_d_contradicciones"], "en", casos)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lema_r_%d.json" % sem), "w"),
              indent=1)


if __name__ == "__main__":
    main()
