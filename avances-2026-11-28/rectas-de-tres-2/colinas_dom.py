"""Experimento E2: busqueda de contraejemplos a T3 casi igual por ascenso de colinas sobre los rangos.

Holgura de un orden de rangos: numero de primeros centros con pila anidada por dominancia.
El ascenso intercambia dos rangos y acepta si la holgura no sube.
Si la holgura llega a 0, prueba pesos numericos del cono con todos los primeros centros.
Un peso sin pila para ningun primer centro es un candidato a contraejemplo de T3.
Uso: python3 colinas_dom.py familia arranques pasos semilla
Familias: cat10, azar, sts13, sub13, sub15, fanoext.
"""
import json
import os
import random
import sys
import time

from dominio import AQUI, Limite, orden_r1_rangos, pila_dom, pisos_de_orden
from vivos import LimiteNum, geometrias, pila_num
from tipo_comun import eps_con_rangos
from nucleo import rango3, azar_triples, es_lineal  # noqa: E402
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402

TOPE = 100000


def fano_ext(rng):
    """Plano de Fano en 0..6 mas 2 a 6 puntos nuevos con algunas rectas de 3 puntos."""
    base = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    k = rng.randint(2, 6)
    m = 7 + k
    rectas = list(base)
    pares = set()
    for L in rectas:
        pares.update((min(x, y), max(x, y)) for x in L for y in L if x != y)
    cand = [(x, y, z) for x in range(m) for y in range(x + 1, m) for z in range(max(y + 1, 7), m)]
    rng.shuffle(cand)
    for L in cand[:rng.randint(0, 3 * k)]:
        ps = [(L[0], L[1]), (L[0], L[2]), (L[1], L[2])]
        if any(p in pares for p in ps):
            continue
        pares.update(ps)
        rectas.append(L)
    return m, rectas


def geometria(fam, rng, cat10):
    if fam == "cat10":
        return 10, rng.choice(cat10)
    if fam == "azar":
        while True:
            m, R = azar_triples(rng.randint(10, 13), rng, densidad=rng.choice([0.3, 0.6, 1.0]))
            if rango3(m, R):
                return m, R
    if fam == "fanoext":
        return fano_ext(rng)
    return geometrias(fam, rng)


def holgura(m, R, rango, corte=None):
    """Lista de primeros centros con pila por dominancia. Los centros que agotan el tope cuentan como buenos."""
    buenos = []
    for p1 in sorted(range(m), key=lambda x: -rango[x]):
        try:
            ok = pila_dom(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, TOPE) is not None
        except Limite:
            ok = True
        if ok:
            buenos.append(p1)
            if corte is not None and len(buenos) > corte:
                return buenos
    return buenos


def numerico(m, R, rango, rng, n=8):
    """Muestras del cono con (CI). Devuelve la lista de (pesos, primeros centros con pila o 'limite')."""
    out = []
    for _ in range(n):
        e = None
        while e is None:
            e = eps_con_rangos([m - 1 - r for r in rango], rng)
        e = [v - min(e) for v in e]
        D = max(e)
        a = [(m - 2) * D + 1 + v for v in e]
        buenos = []
        for p1 in range(m):
            try:
                if pila_num(a, pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), 10 ** 6) is not None:
                    buenos.append(p1)
                    break
            except LimiteNum:
                buenos.append("limite")
        out.append((a, buenos))
    return out


def main():
    fam, arr, pasos, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(sem)
    cat10 = []
    if fam == "cat10":
        cat10 = [[tuple(L) for L in b] for b in catalogo(10) if all(len(L) <= 3 for L in b) and rango3(10, b)]
    r = {"familia": fam, "arranques": 0, "evaluaciones": 0, "minimos": {}, "holgura_cero": [], "candidatos": []}
    nombre = os.path.join(AQUI, "registros", "colinas_dom_%s_%d.json" % (fam, sem))
    t0 = time.time()
    for it in range(arr):
        m, R = geometria(fam, rng, cat10)
        rango = list(range(m))
        rng.shuffle(rango)
        h = len(holgura(m, R, rango))
        r["evaluaciones"] += 1
        for _ in range(pasos):
            if h == 0:
                break
            i, j = rng.sample(range(m), 2)
            nuevo = list(rango)
            nuevo[i], nuevo[j] = nuevo[j], nuevo[i]
            h2 = len(holgura(m, R, nuevo, corte=h))
            r["evaluaciones"] += 1
            if h2 <= h:
                rango, h = nuevo, h2
        r["arranques"] += 1
        r["minimos"][str(h)] = r["minimos"].get(str(h), 0) + 1
        if h == 0:
            caso = {"m": m, "rectas": R, "rango": rango}
            r["holgura_cero"].append(caso)
            print("HOLGURA 0", m, R, rango, flush=True)
            num = numerico(m, R, rango, rng)
            for a, b in num:
                if not b:
                    r["candidatos"].append({"m": m, "rectas": R, "pesos": a})
                    print("CANDIDATO", m, R, a, flush=True)
            caso["numerico"] = num
        r["seg"] = round(time.time() - t0, 1)
        json.dump(r, open(nombre, "w"), indent=1)
    print(fam, {k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
