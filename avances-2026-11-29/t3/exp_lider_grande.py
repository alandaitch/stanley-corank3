"""Pilas de lider en geometrias grandes. Verifica el anidamiento con un chequeo independiente.

Uso: python3 exp_lider_grande.py familia pruebas semilla [centros_por_instancia]
Familias: sts13, sts15, sts19, sub (restricciones de STS), azar (espacios al azar de 8 a 18 puntos).
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, ag23, azar_triples, pesos, rango3, restringir, sts13, sts15, verificar_pila
from lider import Lider
from lider_rapido import buscar_reinicios
from nucleo import sts19


def pila_de_sigma(L, sigma):
    """Pila [(centro, composicion de masas)] de la sigma dada."""
    m, g = L.m, L.g
    out = []
    for s in range(m - 1):
        cola = list(sigma[s + 1:])
        Q = sum(1 << x for x in cola)
        if g.collinear(Q | 1 << sigma[s]):
            break
        visto = 0
        comp = []
        for x in cola:
            if visto >> x & 1:
                continue
            b = g.line_of[sigma[s]][x] & Q
            visto |= b
            comp.append(g.w(b))
        out.append((sigma[s], tuple(comp)))
    return out


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    por_inst = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = random.Random(semilla)
    t0 = time.time()
    cnt = {"si": 0, "limite": 0, "no_parcial": 0}
    verif = 0
    malos = []
    for i in range(pruebas):
        if familia in ("sts13", "sts15", "sts19"):
            m, R = {"sts13": sts13, "sts15": sts15, "sts19": sts19}[familia]()
        elif familia == "sub":
            while True:
                m0, R0 = rng.choice([sts13(), sts15(), sts19()])
                k = rng.randint(9, m0 - 1)
                m, R = restringir(m0, R0, rng.sample(range(m0), k))
                if rango3(m, R):
                    break
        else:
            while True:
                m = rng.randint(8, 18)
                m, R = azar_triples(m, rng, densidad=rng.choice([0.3, 0.6, 1.0]))
                if rango3(m, R):
                    break
        modo = rng.choice(MODOS)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        for p in rng.sample(range(m), min(por_inst, m)):
            if L.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            e, s = buscar_reinicios(L, primero=p, limite=30000, reinicios=20, semilla=rng.random())
            cnt[e] += 1
            if e == "si":
                assert s[0] == p
                r = verificar_pila(m, R, a, pila_de_sigma(L, s), modo="A")
                assert r == "ok", (r, m, R, a, s)
                verif += 1
            elif len(malos) < 10:
                malos.append({"m": m, "rectas": R, "a": a, "p": p, "modo": modo, "estado": e})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "verificadas": verif,
           "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "lider_grande_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:3]:
        print("malo", x)


if __name__ == "__main__":
    main()
