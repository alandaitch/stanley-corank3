"""Variantes restringidas de pila, con orden de borrado libre.

V2: el centro siguiente esta siempre en el primer bloque del piso.
V3: el centro siguiente esta siempre en el primer o en el ultimo bloque.
V4: el centro siguiente es siempre un punto de peso maximo (R1) y esta en el primer bloque.
Mide: instancias con pila, y pares (instancia, primer centro) con pila.
Uso: python3 exp_variantes.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


class Variante:
    def __init__(self, P, tipo):
        self.P, self.tipo = P, tipo
        self.memo = {}

    def candidatos(self, Qn, orden):
        P = self.P
        if self.tipo == "V2":
            return P.puntos(orden[0])
        if self.tipo == "V3":
            return P.puntos(orden[0] | orden[-1])
        if self.tipo == "V4":
            pts = P.puntos(Qn)
            am = max(P.a[x] for x in pts)
            return [x for x in P.puntos(orden[0]) if P.a[x] == am]
        raise ValueError

    def vivo(self, Qn, orden):
        """El orden (de bloques de Qn) admite una pila de la variante."""
        P = self.P
        key = (Qn, orden)
        r = self.memo.get(key)
        if r is not None:
            return r
        c = P.cortes([P.masa(b) for b in orden])
        res = False
        for q in self.candidatos(Qn, orden):
            Q2 = Qn & ~(1 << q)
            fin = P.g.collinear(Q2)
            for o2 in P.ordenes_anidados(Qn, q, c):
                if fin or self.vivo(Q2, o2):
                    res = True
                    break
            if res:
                break
        self.memo[key] = res
        return res


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tipos = ["V2", "V3", "V4"]
    inst = 0
    pares = 0
    ok_inst = {t: 0 for t in tipos}
    ok_par = {t: 0 for t in tipos}
    ejemplos = {t: [] for t in tipos}
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        inst += 1
        alguna = {t: False for t in tipos}
        V = {t: Variante(P, t) for t in tipos}
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            pares += 1
            ords = list(P.ordenes_anidados(Q, p, None))
            for t in tipos:
                if any(V[t].vivo(Qn, o) for o in ords):
                    ok_par[t] += 1
                    alguna[t] = True
                elif len(ejemplos[t]) < 5:
                    ejemplos[t].append({"m": m, "rectas": R, "a": a, "p": p, "modo": modo})
        for t in tipos:
            ok_inst[t] += alguna[t]
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "pares": pares,
           "instancias_con_pila": ok_inst, "pares_con_pila": ok_par, "ejemplos": ejemplos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "variantes_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})


if __name__ == "__main__":
    main()
