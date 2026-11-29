"""Experimento E9: ascenso de colinas contra T3 general.

Holgura: numero de primeros centros con certificado de una hoja (uniforme.py).
Si la holgura llega a 0, busca un arbol de subconos (cono.py). Si tampoco hay, prueba pesos numericos generales
del cono con todos los primeros centros (buscar_r1). Un peso sin pila es candidato a contraejemplo de T3.
Uso: python3 colinas_unif.py familia arranques pasos semilla   (familias de colinas_dom.py)
"""
import json
import os
import random
import sys
import time

from colinas_dom import geometria
from cono import certificar
from dominio import AQUI, orden_r1_rangos, pisos_de_orden
from uniforme import pila_uniforme
from tipo_general import valores
from nucleo import buscar_r1, rango3  # noqa: F401
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402


def holgura(m, R, rango, corte=None):
    """Centros con certificado de una hoja. Un tope de nodos cortado cuenta como falla."""
    from dominio import Limite
    n = 0
    for p1 in sorted(range(m), key=lambda x: -rango[x]):
        try:
            ok = pila_uniforme(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, tope=20000) is not None
        except Limite:
            ok = False
        if ok:
            n += 1
            if corte is not None and n > corte:
                return n
    return n


def main():
    fam, arr, pasos, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(sem)
    cat10 = [[tuple(L) for L in b] for b in catalogo(10) if all(len(L) <= 3 for L in b) and rango3(10, b)] if fam == "cat10" else []
    r = {"familia": fam, "arranques": 0, "evaluaciones": 0, "minimos": {}, "holgura_cero": [], "sin_arbol": [], "candidatos": []}
    nombre = os.path.join(AQUI, "registros", "colinas_unif_%s_%d.json" % (fam, sem))
    t0 = time.time()
    for it in range(arr):
        m, R = geometria(fam, rng, cat10)
        rango = list(range(m))
        rng.shuffle(rango)
        h = holgura(m, R, rango)
        r["evaluaciones"] += 1
        for _ in range(pasos):
            if h == 0:
                break
            i, j = rng.sample(range(m), 2)
            nuevo = list(rango)
            nuevo[i], nuevo[j] = nuevo[j], nuevo[i]
            h2 = holgura(m, R, nuevo, corte=h)
            r["evaluaciones"] += 1
            if h2 <= h:
                rango, h = nuevo, h2
        r["arranques"] += 1
        clave = "%d de %d" % (h, m)
        r["minimos"][clave] = r["minimos"].get(clave, 0) + 1
        if h == 0:
            r["holgura_cero"].append({"m": m, "rectas": R, "rango": rango})
            if certificar(m, R, rango, prof=4) is None:
                r["sin_arbol"].append({"m": m, "rectas": R, "rango": rango})
                print("SIN ARBOL", m, R, rango, flush=True)
                por = sorted(range(m), key=lambda x: rango[x])
                for _ in range(10):
                    v = valores(m, rng)[0]
                    a = [0] * m
                    for k, x in enumerate(por):
                        a[x] = v[k]
                    if not any(buscar_r1(m, R, a, primero=p, limite=10 ** 6)[0] == "si" for p in range(m)):
                        r["candidatos"].append({"m": m, "rectas": R, "pesos": a})
                        print("CANDIDATO", m, R, a, flush=True)
        r["seg"] = round(time.time() - t0, 1)
        json.dump(r, open(nombre, "w"), indent=1)
    print(fam, {k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
