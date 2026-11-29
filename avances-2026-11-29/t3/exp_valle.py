"""Clases de valle en el primer piso, con el buscador completo.

E2m: los dos bloques de mayor masa estan en las dos puntas. El medio es al azar.
Valle: las masas bajan desde las dos puntas hacia el medio (orden unimodal al azar).
Uso: python3 exp_valle.py familia pruebas semilla [ordenes_por_centro] [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, Busca, ag23, azar_triples, catalogo3, pesos, rango3, restringir, sts13, sts15
from buscador import Limite


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    por_centro = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    modos = sys.argv[5].split(",") if len(sys.argv) > 5 else MODOS
    rng = random.Random(semilla)
    cat = {"cat9": catalogo3(9, 9), "cat10": catalogo3(10, 10)}.get(familia)
    t0 = time.time()
    cnt = {c: {"ordenes": 0, "vivos": 0, "muertos": 0, "limite": 0} for c in ("E2m", "Valle")}
    malos = []
    for i in range(pruebas):
        if cat is not None:
            m, R = rng.choice(cat)
        elif familia == "ag23":
            m, R = ag23()
        elif familia == "sts13":
            m, R = sts13()
        else:
            while True:
                m0, R0 = rng.choice([sts13(), sts15()])
                k = rng.randint(9, 12)
                m, R = restringir(m0, R0, rng.sample(range(m0), k))
                if rango3(m, R):
                    break
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        B = Busca(m, R, a, modo="A", limite=400000)
        full = (1 << m) - 1
        for p in range(m):
            Qn = full & ~(1 << p)
            if B.g.collinear(Qn):
                continue
            bl = sorted(B.bloques(full, p), key=lambda b: -B.masa(b))
            if len(bl) < 3:
                continue
            for _ in range(por_centro):
                medio = bl[2:]
                rng.shuffle(medio)
                o1 = [bl[0]] + medio + [bl[1]]
                izq, der = [], []
                for b in bl:
                    (izq if rng.random() < 0.5 else der).append(b)
                o2 = izq + der[::-1]
                for clase, orden in (("E2m", o1), ("Valle", o2)):
                    cortes = B.cortes([B.masa(b) for b in orden])
                    B.nodos = 0
                    try:
                        r = B.resolver(Qn, cortes)
                        e = "muertos" if r is None else "vivos"
                    except Limite:
                        e = "limite"
                    cnt[clase]["ordenes"] += 1
                    cnt[clase][e] += 1
                    if e == "muertos" and len(malos) < 12:
                        malos.append({"clase": clase, "m": m, "rectas": R, "a": a, "p": p,
                                      "orden": [B.puntos(b) for b in orden], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "malos": malos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "valle_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:4]:
        print("MUERTO", x)


if __name__ == "__main__":
    main()
