"""Busqueda aleatoria con reinicios para un orden de borrado fijo.

Sirve para instancias donde la busqueda completa tarda. Solo puede confirmar que existe pila.
Uso: python3 azar_dfs.py (estudia la instancia 158 de STS(25), primeros centros 7 y 19)
"""
import json
import os
import random
import sys

from bloques import orden_r1, pila_anidada, pisos_de_orden
from exp_grandes import sts25
from nucleo import AQUI, Geo, hvec_recursivo, ideal_de_pila, verificar_ideal

sys.setrecursionlimit(100000)


def buscar_azar(m, R, a, orden, rng, reinicios=2000, presupuesto=4000):
    pisos = pisos_de_orden(m, R, orden)
    k = len(pisos)
    masas = [[sum(a[x] for x in b) for b in bl] for _, bl, _ in pisos]
    for intento in range(reinicios):
        nodos = [0]
        modo = intento % 3  # 0: azar, 1: pesados primero con ruido, 2: livianos primero con ruido

        def piso(s, prev):
            if s == k:
                return []
            j, bl, _ = pisos[s]
            tau = a[j]
            ms = masas[s]
            d = len(bl)

            def rec(usados, t, sec):
                nodos[0] += 1
                if nodos[0] > presupuesto:
                    return None
                if len(sec) == d:
                    cuts, u = [], 0
                    for i in sec[:-1]:
                        u += ms[i]
                        cuts.append(u)
                    sub = piso(s + 1, cuts)
                    if sub is None:
                        return None
                    return [(j, [bl[i] for i in sec])] + sub
                cand = [i for i in range(d) if not usados >> i & 1]
                if modo == 0:
                    rng.shuffle(cand)
                elif modo == 1:
                    cand.sort(key=lambda i: -ms[i] * rng.uniform(0.7, 1.3))
                else:
                    cand.sort(key=lambda i: ms[i] * rng.uniform(0.7, 1.3))
                for i in cand:
                    t2 = t + ms[i]
                    if len(sec) < d - 1 and prev is not None and not any(t2 <= l <= t2 + tau for l in prev):
                        continue
                    r = rec(usados | 1 << i, t2, sec + [i])
                    if r is not None:
                        return r
                    if nodos[0] > presupuesto:
                        return None
                return None

            return rec(0, 0, [])

        pila = piso(0, None)
        if pila is not None:
            return pila, intento
    return None, reinicios


def main():
    m, R = sts25()
    a = [45680, 24303, 5513, 13382, 74624, 2099, 84324, 69620, 98749, 62327, 87244, 2469, 71121, 29550, 59693,
         84850, 21784, 35343, 50404, 12671, 12720, 6406, 77589, 15487, 73332]
    rng = random.Random(1)
    out = {}
    for p in (7, 19):
        pila, intento = buscar_azar(m, R, a, orden_r1(m, R, a, p), rng)
        if pila is not None:
            assert pila_anidada(a, pila)
            out[p] = {"estado": "si", "reinicio": intento, "pila": [[j, [list(b) for b in sec]] for j, sec in pila]}
        else:
            out[p] = {"estado": "sin hallar"}
        print("primer centro", p, out[p]["estado"], out[p].get("reinicio"), flush=True)
        json.dump({"pesos": a, "resultado": out}, open(os.path.join(AQUI, "registros", "caso_sts25_azar.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
