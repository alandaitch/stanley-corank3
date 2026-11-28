"""Experimento 9: regla Pa con primer centro determinado.

Pa: h1 y h2 son los dos puntos mas pesados. Si la recta h1 h2 tiene un tercer punto p, el primer centro es p.
Si no lo tiene, el primer centro es h1 (variante A) o h2 (variante B).
Despues se borra siempre un punto de peso maximo. Ordenes de partes libres.
Uso: python3 exp_pa.py familia pruebas semilla
"""
import json
import os
import random
import sys
import time

from bloques import tabla_rectas
from exp_r1 import casos
from nucleo import AQUI, MODOS, anidada, buscar_r1, pesos, verificar_pila


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    gen = casos(familia, rng, 3)
    cuenta = {"tercero": {"si": 0, "no": 0, "limite": 0}, "A": {"si": 0, "no": 0, "limite": 0},
              "B": {"si": 0, "no": 0, "limite": 0}}
    fallas = []
    verificadas = 0
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "pa_%s_%d.json" % (familia, semilla))
    for i in range(pruebas):
        m, R = next(gen)
        a = pesos(m, rng, rng.choice(MODOS))
        otros = tabla_rectas(m, R)
        r = sorted(range(m), key=lambda x: (-a[x], x))
        h1, h2 = r[0], r[1]
        if otros[h1][h2]:
            variantes = [("tercero", otros[h1][h2][0])]
        else:
            variantes = [("A", h1), ("B", h2)]
        for nom, p in variantes:
            e, pila = buscar_r1(m, R, a, limite=400000, primero=p)
            cuenta[nom][e] += 1
            if e == "si":
                assert anidada(pila, a)
                if sum(a) <= 150 and verificadas < 300:
                    assert verificar_pila(m, R, a, pila) == "ok"
                    verificadas += 1
            if e == "no":
                fallas.append({"m": m, "rectas": R, "pesos": a, "variante": nom, "primero": p})
                print("FALLA", nom, m, R, a, p, flush=True)
        if i % 100 == 99 or i == pruebas - 1:
            json.dump({"familia": familia, "hechas": i + 1, "cuenta": cuenta, "verificadas_contra_h": verificadas,
                       "fallas": fallas[:30], "seg": round(time.time() - t0, 1)}, open(nombre, "w"), indent=1)
    print(familia, cuenta, "verificadas", verificadas, "fallas", len(fallas), "seg %.1f" % (time.time() - t0))


if __name__ == "__main__":
    main()
