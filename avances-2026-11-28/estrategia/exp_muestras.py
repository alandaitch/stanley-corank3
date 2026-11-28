"""Experimento 3: reglas de pila sobre muestras mayores (9 a 13 puntos).

Uso: python3 exp_muestras.py fuente cantidad semilla [variantes separadas por coma]
Cada instancia: geometria al azar de la fuente y pesos de un modo al azar.
Cuenta fallas por variante y agotamientos del limite de nodos.
"""
import json
import random
import sys
import time

from exp_adversario import geometria
from geom import Geo, hvec_subsets, pesos_azar
from pilas import Buscador, ideal_de_pila, verificar_ideal

TODAS = {
    "A": dict(),
    "grupos_desc": dict(rg="desc"),
    "grupos_asc": dict(rg="asc"),
    "centro_desc_1libre": dict(rc="desc1"),
    "centro_desc": dict(rc="desc"),
    "final_masa_max": dict(rf="max"),
}


def main():
    fuente, cant, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    nombres = sys.argv[4].split(",") if len(sys.argv) > 4 else list(TODAS)
    rng = random.Random(seed)
    fallas = {k: 0 for k in nombres}
    agot = {k: 0 for k in nombres}
    ejemplos = {}
    porvez = {}
    verif = 0
    t0 = time.time()
    for it in range(cant):
        m, big = geometria(fuente, rng)
        modo = rng.choice(["u3", "u5", "u9", "geo", "pocos"])
        a = pesos_azar(m, rng, modo)
        g = Geo(m, big, a)
        for k in nombres:
            try:
                p = Buscador(g, limite=300000, **TODAS[k]).resolver()
            except TimeoutError:
                agot[k] += 1
                continue
            if p is None:
                fallas[k] += 1
                porvez.setdefault(k, {}).setdefault(modo, 0)
                porvez[k][modo] += 1
                ejemplos.setdefault(k, dict(m=m, big=big, a=a))
                if k == "A":
                    print("FALLA A", m, big, a, flush=True)
            elif k == "A" and it % 10 == 0 and g.n <= 40:
                assert verificar_ideal(ideal_de_pila(g, p), hvec_subsets(g)) == "ok"
                verif += 1
    print(json.dumps(dict(fuente=fuente, semilla=seed, instancias=cant, fallas=fallas,
                          agotadas=agot, fallas_por_modo=porvez, ideales_verificados=verif,
                          primer_ejemplo=ejemplos, segundos=round(time.time() - t0, 1)),
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
