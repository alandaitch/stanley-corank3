"""Tubería para un caso sin pila real (falla de A_L o de A).

Uso: python3 candidato.py <archivo.json>   (claves m, R, a)
Pasos:
  1. Buscador completo sin plazo, modos L y A.
  2. Segundo programa (fuerza bruta por órdenes) en modo L, si los puntos fuera de cada recta son pocos.
  3. Vector h por dos métodos: hvec_subsets y hvec_recursivo.
  4. MILP: pila virtual con espesores libres (clase secz) e ideal puro general (clase puro).
  5. Verificación de cada ideal hallado: cierre, pureza y conteo por grado.
"""
import json
import os
import sys
import time

from nucleo import BASE, Busca, Geo, comprobar
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "casi-iguales"))
import segundo  # noqa: E402
from geom import hvec_recursivo, hvec_subsets  # noqa: E402
from milp import buscar as milp_buscar  # noqa: E402
from pilas import verificar_ideal  # noqa: E402


def main():
    d = json.load(open(sys.argv[1]))
    m, R, a = d["m"], [tuple(L) for L in d["R"]], d["a"]
    out = {"m": m, "R": R, "a": a}
    for md in ("L", "A"):
        t = time.time()
        B = Busca(m, R, a, md)
        e, p = B.buscar()
        out["buscador_" + md] = {"estado": e, "segundos": round(time.time() - t, 1),
                                 "verificacion": comprobar(m, R, a, p, md) if p else None}
        print(md, out["buscador_" + md], flush=True)
    g = Geo(m, R, a)
    fuera_max = max(m - bin(L).count("1") for L in set(g.lmask))
    if fuera_max <= 9:
        t = time.time()
        ok, test = segundo.decidir(m, R, a)
        out["segundo_L"] = {"pila": ok, "testigo": test, "segundos": round(time.time() - t, 1)}
    else:
        out["segundo_L"] = "omitido: %d puntos fuera de una recta" % fuera_max
    print("segundo", out["segundo_L"], flush=True)
    h1 = hvec_subsets(g)
    h2 = hvec_recursivo(g)
    out["h"] = h1
    out["h_coinciden"] = h1 == h2
    print("h", h1, h1 == h2, flush=True)
    for clase in ("secz", "puro"):
        t = time.time()
        r, S = milp_buscar(h1, clase, tiempo=int(os.environ.get("TIEMPO", "1800")))
        out["milp_" + clase] = {"estado": r, "segundos": round(time.time() - t, 1),
                                "verificacion": verificar_ideal(S, h1) if S else None}
        print(clase, out["milp_" + clase], flush=True)
    json.dump(out, open(sys.argv[1].replace(".json", "_tuberia.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
