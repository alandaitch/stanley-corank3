"""Control del Teorema U con pesos al azar (enteros de 1 a 60, con y sin empates).

Para cada vector: rango = orden por peso, desempate por numero (como en el Teorema U).
Prueba A: existe p1 tal que pi(p1, rango) admite pila real anidada (forma fuerte, Lema U2).
Prueba B (solo si A falla): cualquier orden R1, con todos los desempates.
Verifica el ideal contra h(N*) para la pila hallada.
Uso: python3 rev3_pesos.py geo N semilla
"""
import json
import random
import sys
import time

from rev3_lib import (Geo, ag23, ag23_ternas, buscar, compat_numerica, fano, orden_borrado, pisos,
                      restringir, verificar_ideal)


def geometria(nombre):
    if nombre == "fano":
        return fano()
    if nombre == "ag23":
        return ag23()
    if nombre == "ag8":  # AG(2,3) menos un punto: 8 puntos, 8 ternas
        return restringir(ag23_ternas(), [8], 9)
    if nombre == "ag7":  # AG(2,3) menos dos puntos
        return restringir(ag23_ternas(), [7, 8], 9)
    if nombre == "fano1":  # Fano mas un punto libre: 8 puntos
        f = fano()
        return Geo(8, f.ternas)
    if nombre == "p8":  # 8 puntos: dos ternas disjuntas y una que las cruza... (eleccion fija)
        return Geo(8, [(0, 1, 2), (3, 4, 5), (0, 3, 6), (1, 4, 7), (2, 5, 6)])
    raise ValueError(nombre)


def pesos(m, rnd, empates):
    if empates:
        vals = rnd.sample(range(1, 61), rnd.choice([1, 2, 3, 4]))
        return [rnd.choice(vals) for _ in range(m)]
    return rnd.sample(range(1, 61), m)


def r1_todos(g, a):
    """Todos los ordenes R1 (p1 libre, despues cualquier punto de peso maximo)."""
    def rec(Q, orden):
        if g.colineal(Q):
            yield list(orden)
            return
        if not orden:
            cand = sorted(Q)
        else:
            mx = max(a[x] for x in Q)
            cand = [x for x in sorted(Q) if a[x] == mx]
        for c in cand:
            orden.append(c)
            yield from rec(Q - {c}, orden)
            orden.pop()
    yield from rec(frozenset(range(g.m)), [])


def main():
    nombre, N, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    g = geometria(nombre)
    rnd = random.Random(sem)
    r = {"geo": nombre, "N": N, "sem": sem, "A_ok": 0, "A_falla": [], "B_ok": 0, "T3_falla": [],
         "ideal_ok": 0, "ideal_mal": [], "empates": 0}
    t0 = time.time()
    for it in range(N):
        emp = it % 2 == 1
        a = pesos(g.m, rnd, emp)
        if len(set(a)) < g.m:
            r["empates"] += 1
        rango = [0] * g.m
        for k, x in enumerate(sorted(range(g.m), key=lambda x: (-a[x], x))):
            rango[x] = k
        hall = None
        for p1 in range(g.m):
            P = pisos(g, orden_borrado(g, p1, rango))
            ords = buscar(P, compat_numerica(P, a))
            if ords is not None:
                hall = (P, ords)
                break
        if hall is not None:
            r["A_ok"] += 1
        else:
            r["A_falla"].append(a)
            for orden in r1_todos(g, a):
                P = pisos(g, orden)
                ords = buscar(P, compat_numerica(P, a))
                if ords is not None:
                    hall = (P, ords)
                    break
            if hall is not None:
                r["B_ok"] += 1
            else:
                r["T3_falla"].append(a)
                print("T3 FALLA", a, flush=True)
                continue
        ok, det = verificar_ideal(g, a, hall[0], hall[1])
        if ok:
            r["ideal_ok"] += 1
        else:
            r["ideal_mal"].append([a, det])
            print("IDEAL MAL", a, det, flush=True)
    r["seg"] = round(time.time() - t0, 1)
    out = "pesos_%s_%d.json" % (nombre, sem)
    json.dump(r, open(out, "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
