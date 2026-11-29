"""Teorema D9: muestra de ordenes de rangos en 9 puntos, criterio de pila D propio.
Catalogo propio (rev3_catalogo.py). Para cada orden: Pa, y todos los primeros centros.
Control numerico: pesos casi iguales del cono con la pila D hallada (Corolario R1) e ideal contra h.
Uso: python3 rev3_d9.py N semilla
"""
import json
import random
import sys
import time

from rev3_lib import Geo, buscar, buscar_dom2, compat_dom, compat_numerica, orden_borrado, pisos, prefijos, verificar_ideal


def anidada(P, ords, a):
    fac = compat_numerica(P, a)
    for s in range(len(P) - 1):
        ok = fac(s, ords[s])
        if not all(ok(S) for S in prefijos(P[s + 1][1], ords[s + 1])):
            return False
    return True


def main():
    N, sem = int(sys.argv[1]), int(sys.argv[2])
    cat = json.load(open("catalogo_pts_9.json"))
    rnd = random.Random(sem)
    r = {"N": N, "sem": sem, "pa_ok": 0, "pa_falla": [], "sin_centro": [], "holgura_min": 99,
         "hist_holgura": {}, "num_ok": 0, "num_mal": [], "ideal_ok": 0, "ideal_mal": []}
    t0 = time.time()
    for it in range(N):
        gi = rnd.randrange(len(cat))
        g = Geo(9, [tuple(t) for t in cat[gi]])
        perm = list(range(9))
        rnd.shuffle(perm)
        rango = perm  # rango[x]
        pr = sorted(range(9), key=lambda x: rango[x])
        h1, h2 = pr[0], pr[1]
        z = g.tercero[h1][h2]
        pa = [z] if z is not None else [h1, h2]
        sirven = {}
        for p1 in range(9):
            P = pisos(g, orden_borrado(g, p1, rango))
            d = buscar_dom2(P, rango)
            if d is not None:
                sirven[p1] = (P, d)
        hol = len(sirven)
        if it % 250 == 0:
            print("it", it, round(time.time() - t0, 1), flush=True)
        r["hist_holgura"][hol] = r["hist_holgura"].get(hol, 0) + 1
        r["holgura_min"] = min(r["holgura_min"], hol)
        if any(p in sirven for p in pa):
            r["pa_ok"] += 1
        else:
            r["pa_falla"].append([gi, rango, sorted(sirven)])
        if not sirven:
            r["sin_centro"].append([gi, rango])
            print("SIN CENTRO", gi, rango, flush=True)
            continue
        if it % 10 == 0:
            # pesos casi iguales en el cono: w0 grande, eps estrictamente decreciente por rango
            p1 = rnd.choice(sorted(sirven))
            P, d = sirven[p1]
            D = rnd.choice([1, 2, 3, 5, 20])
            eps = sorted(rnd.sample(range(0, 9 * D + 1), 9), reverse=True)
            eps = [e - eps[-1] for e in eps]
            Dm = eps[0]
            w0 = 7 * Dm + 1 + rnd.randrange(3)
            a = [0] * 9
            for k, x in enumerate(pr):
                a[x] = w0 + eps[k]
            if anidada(P, d, a):
                r["num_ok"] += 1
                if sum(a) <= 3000:
                    ok, det = verificar_ideal(g, a, P, d, explicito_hasta=0)
                    if ok:
                        r["ideal_ok"] += 1
                    else:
                        r["ideal_mal"].append([gi, rango, a, det])
            else:
                r["num_mal"].append([gi, rango, a, p1])
                print("NUM MAL", gi, rango, a, flush=True)
    r["seg"] = round(time.time() - t0, 1)
    json.dump(r, open("d9_%d.json" % sem, "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
