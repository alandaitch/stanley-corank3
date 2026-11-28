"""Regla voraz sin retroceso para los ordenes de bloques.

Cada piso se arma de izquierda a derecha. En cada paso entra el bloque elegido por la prioridad
entre los que dejan el corte en una ventana del piso anterior. Si ninguno sirve, la regla falla.
Uso: python3 voraz.py pruebas semilla
"""
import json
import os
import random
import sys

from bloques import orden_r1, pila_anidada, pisos_de_orden, tabla_rectas
from nucleo import AQUI, MODOS, ag23, azar_triples, fano, pesos, rango3, sts13, sts15, sts19


def voraz(m, R, a, orden, prioridad):
    pisos = pisos_de_orden(m, R, orden)
    if pisos is None:
        return None
    prev = None
    pila = []
    for s, (j, bl, _) in enumerate(pisos):
        tau = a[j]
        q = pisos[s + 1][0] if s + 1 < len(pisos) else None
        masa = {b: sum(a[x] for x in b) for b in bl}
        if prioridad == "pesado":
            cola = sorted(bl, key=lambda b: (-masa[b], b))
        elif prioridad == "liviano":
            cola = sorted(bl, key=lambda b: (masa[b], b))
        elif prioridad == "G_pesado":  # primero el bloque del centro siguiente, despues por masa decreciente
            cola = sorted(bl, key=lambda b: (0 if q in b else 1, -masa[b], b))
        elif prioridad == "G_liviano":
            cola = sorted(bl, key=lambda b: (0 if q in b else 1, masa[b], b))
        else:
            raise ValueError(prioridad)
        sec, t = [], 0
        resto = list(cola)
        while resto:
            puesto = False
            for b in resto:
                t2 = t + masa[b]
                if len(resto) == 1 or prev is None or any(t2 <= l <= t2 + tau for l in prev):
                    sec.append(b)
                    resto.remove(b)
                    t = t2
                    puesto = True
                    break
            if not puesto:
                return None
        cuts, t = [], 0
        for b in sec[:-1]:
            t += masa[b]
            cuts.append(t)
        prev = cuts
        pila.append((j, sec))
    return pila


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    PRI = ["pesado", "liviano", "G_pesado", "G_liviano"]
    out = {}
    for nombre, gen in (("fano", lambda: fano()), ("ag23", lambda: ag23()), ("sts13", lambda: sts13()),
                        ("sts15", lambda: sts15()), ("sts19", lambda: sts19()),
                        ("azar", lambda: azar_triples(rng.randint(8, 16), rng))):
        falla = {p: [0, 0] for p in PRI}
        tot = 0
        for i in range(pruebas):
            m, R = gen()
            if not rango3(m, R):
                continue
            a = pesos(m, rng, rng.choice(MODOS))
            otros = tabla_rectas(m, R)
            r = sorted(range(m), key=lambda x: (-a[x], x))
            pa = otros[r[0]][r[1]][0] if otros[r[0]][r[1]] else r[0]
            tot += 1
            for pr in PRI:
                alguno = okpa = False
                for p in range(m):
                    pila = voraz(m, R, a, orden_r1(m, R, a, p), pr)
                    if pila is not None:
                        assert pila_anidada(a, pila)
                        alguno = True
                        if p == pa:
                            okpa = True
                falla[pr][0] += not okpa
                falla[pr][1] += not alguno
        out[nombre] = {"total": tot, "fallas_Pa_y_todo_primero": falla}
        print(nombre, tot, "fallas [Pa, todo primero]:", falla, flush=True)
    json.dump(out, open(os.path.join(AQUI, "registros", "voraz_%d.json" % semilla), "w"), indent=1)


if __name__ == "__main__":
    main()
