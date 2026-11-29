"""Clases E1 y Em en geometrias mas grandes, con el buscador completo de casi-iguales.

E1: el bloque de un punto de peso maximo esta en una punta del primer piso. El resto del orden es al azar.
E1u: lo mismo, solo cuando el punto de peso maximo es unico.
Em: un bloque de masa maxima esta en una punta.
Para cada orden de E1 decide si esta vivo (orden de borrado libre despues).
Uso: python3 exp_e1_grande.py familia pruebas semilla [ordenes_por_centro] [modos]
Familias: cat9, cat10, ag23, sts13, sub (restricciones de 9 a 12 puntos), azar (8 a 12 puntos).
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
    cnt = {c: {"ordenes": 0, "vivos": 0, "muertos": 0, "limite": 0} for c in ("E1", "E1u", "Em")}
    malos = []
    for i in range(pruebas):
        if cat is not None:
            m, R = rng.choice(cat)
        elif familia == "ag23":
            m, R = ag23()
        elif familia == "sts13":
            m, R = sts13()
        elif familia == "sub":
            while True:
                m0, R0 = rng.choice([sts13(), sts15()])
                k = rng.randint(9, 12)
                m, R = restringir(m0, R0, rng.sample(range(m0), k))
                if rango3(m, R):
                    break
        else:
            while True:
                m = rng.randint(8, 12)
                m, R = azar_triples(m, rng, densidad=rng.choice([0.6, 1.0]))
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
            bl = B.bloques(full, p)
            pts = B.puntos(Qn)
            am = max(a[x] for x in pts)
            estrella = [b for b in bl if any(a[x] == am and b >> x & 1 for x in pts)]
            unico = sum(1 for x in pts if a[x] == am) == 1
            mm = max(B.masa(b) for b in bl)
            masivos = [b for b in bl if B.masa(b) == mm]
            for clase, cabezas in (("E1", estrella), ("Em", masivos)):
                for _ in range(por_centro):
                    g = rng.choice(cabezas)
                    resto = [b for b in bl if b != g]
                    rng.shuffle(resto)
                    orden = [g] + resto if rng.random() < 0.5 else resto + [g]
                    cortes = B.cortes([B.masa(b) for b in orden])
                    nombres = [clase] + (["E1u"] if clase == "E1" and unico else [])
                    B.nodos = 0
                    try:
                        r = B.resolver(Qn, cortes)
                        e = "muertos" if r is None else "vivos"
                    except Limite:
                        e = "limite"
                    for n in nombres:
                        cnt[n]["ordenes"] += 1
                        cnt[n][e] += 1
                    if e == "muertos" and len(malos) < 12:
                        malos.append({"clases": nombres, "m": m, "rectas": R, "a": a, "p": p,
                                      "orden": [B.puntos(b) for b in orden], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "malos": malos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "e1_grande_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:4]:
        print("MUERTO", x)


if __name__ == "__main__":
    main()
