"""Verifica contra h los ideales de una muestra de pilas de lider.

Para cada instancia busca una sigma buena, arma la pila y su multicomplejo.
Comprueba cierre por divisores, pureza y conteo por grado contra el vector h.
Uso: python3 verif_h.py pruebas semilla
"""
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "avances-2026-11-28", "estrategia"))
from base import AQUI, Geo, ag23, catalogo3, fano, hvec_recursivo, verificar_pila  # noqa: E402
from exp_lider_grande import pila_de_sigma  # noqa: E402
from lider import Lider  # noqa: E402
from pilas import ideal_de_pila, verificar_ideal  # noqa: E402


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    geos = catalogo3(5, 8) + [fano()] * 10 + [ag23()] * 4
    t0 = time.time()
    cnt = {"instancias": 0, "ok": 0, "otros": []}
    for i in range(pruebas):
        m, R = rng.choice(geos)
        tope = 3 if m >= 9 else 5
        a = [rng.randint(1, tope) for _ in range(m)]
        if rng.random() < 0.3:  # casi iguales chicos
            base = rng.randint(3, 4)
            a = [base + rng.randint(0, 1) for _ in range(m)]
        L = Lider(m, R, a)
        p = rng.randrange(m)
        s = L.buscar(primero=p) or L.buscar()
        assert s is not None, (m, R, a)
        pila = pila_de_sigma(L, s)
        assert verificar_pila(m, R, a, pila, modo="A") == "ok"
        g = Geo(m, R, a)
        h = hvec_recursivo(g)
        r = verificar_ideal(ideal_de_pila(g, pila), h)
        cnt["instancias"] += 1
        if r == "ok":
            cnt["ok"] += 1
        else:
            cnt["otros"].append({"m": m, "rectas": R, "a": a, "sigma": list(s), "res": r})
    cnt["seg"] = round(time.time() - t0, 1)
    json.dump(cnt, open(os.path.join(AQUI, "registros", "verif_h_%d.json" % semilla), "w"), indent=1)
    print(cnt)


if __name__ == "__main__":
    main()
