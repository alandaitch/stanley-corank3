"""Experimento 9: intentos de refutar la Conjetura P.

Para cada instancia, P pide una PVE con recta final de masa maxima y borrado
decreciente. Se prueba primero la pila real (barata) para cada orden con empates;
si todas fallan, se prueba la PVE con milp.buscar_pve; cada ideal hallado se verifica;
un negativo se confirma con pve_directo2 (exhaustivo).
Registra: real falla en todos los ordenes; PVE falla en algun orden; PVE falla en todos.
Fuentes: cat6, cat7, cat8 (catalogo completo), fano (recta pesada y exteriores distintos),
palomar (soporte de siete puntos de PALOMAR_CONJETURA_C).
Uso: python3 exp_refutar_p.py fuente cantidad semilla nmax
"""
import json
import random
import sys
import time

from exp_ordenes import ordenes
from geom import Geo, catalogo, hvec_subsets
from palomar import palomar
from pilas import Buscador, verificar_ideal
from milp import buscar_pve
from pve_directo import buscar_directo2

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def instancia(fuente, rng):
    if fuente.startswith("cat"):
        m = int(fuente[3:])
        big = rng.choice(catalogo(m))
        modo = rng.random()
        if modo < 0.4:
            a = [rng.randint(1, 6) for _ in range(m)]
        elif modo < 0.7:
            a = [rng.choice([1, 1, 2, 3, 5, 8]) for _ in range(m)]
        else:
            a = [1] * m
            for i in rng.sample(range(m), rng.randint(2, m)):
                a[i] = rng.randint(2, 9)
        return m, big, a
    if fuente == "fano":
        U = rng.randint(1, 6)
        L = sorted(rng.sample(range(U, 4 * U + 3), 3))
        return 7, FANO, L + [rng.randint(1, 5) for _ in range(4)]
    if fuente == "palomar":
        m, big, _, _ = palomar(3)
        z = rng.randint(1, 4)
        x = [rng.randint(1, 3) for _ in range(3)]
        an = sorted(rng.sample(range(2, 14), 3))
        return m, big, [z] + x + an
    raise ValueError(fuente)


def main():
    fuente, cant, seed, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    est = dict(fuente=fuente, semilla=seed, instancias=0, real_falla_todos=0,
               pve_falla_alguno=0, pve_falla_todos=0, pve_verificados=0, ejemplos_real_falla=[],
               ejemplos_pve_falla=[])
    t0 = time.time()
    vistos = set()
    while est["instancias"] < cant and time.time() - t0 < 3000:
        m, big, a = instancia(fuente, rng)
        g = Geo(m, big, a)
        if g.n > nmax or (tuple(map(tuple, big)), tuple(a)) in vistos:
            continue
        vistos.add((tuple(map(tuple, big)), tuple(a)))
        est["instancias"] += 1
        ords = ordenes(g, "l0desc", rng)
        if any(Buscador(g, rc="fijo", orden=list(o)).resolver() is not None for o in ords):
            continue
        est["real_falla_todos"] += 1
        if len(est["ejemplos_real_falla"]) < 5:
            est["ejemplos_real_falla"].append(dict(big=g.big, a=a))
        h = hvec_subsets(g)
        fallas = 0
        for o in ords:
            taus = [a[j] for j in o]
            r, S = buscar_pve(h, taus, tiempo=300)
            if r == "si":
                assert verificar_ideal(S, h) == "ok"
                est["pve_verificados"] += 1
                continue
            # negativo o indeciso: segundo metodo exhaustivo sin programacion entera
            r2, _ = buscar_directo2(h, taus)
            if r2 is None:
                fallas += 1
                est["negativos_confirmados_dos_metodos"] = est.get("negativos_confirmados_dos_metodos", 0) + (r == "no")
        if fallas:
            est["pve_falla_alguno"] += 1
            if len(est["ejemplos_pve_falla"]) < 5:
                est["ejemplos_pve_falla"].append(dict(big=g.big, a=a, fallas=fallas, ordenes=len(ords)))
            print("PVE FALLA", g.big, a, flush=True)
        if fallas == len(ords):
            est["pve_falla_todos"] += 1
    est["segundos"] = round(time.time() - t0, 1)
    print(json.dumps(est, ensure_ascii=False))


if __name__ == "__main__":
    main()
