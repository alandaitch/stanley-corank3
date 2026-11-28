"""Prueba forzada de los cambios de eje: registros P (recta_nueve_prolongable, con f) y X (cinco anclas).

Para cada registro elige órdenes donde el registro vale, pone pesos compatibles (con empates
a veces), construye el ideal de diez clases y lo verifica por definición.
Uso: python3 rev_ejes.py
"""
import random
import numpy as np
from certificados import leer, rectas_de, validar_estructura, Conos
from nucleo import completar, h_por_definicion, construir_pila, verificar_ideal, paso_transversal
from rev_cinco_anclas import BASE, masks_rows, wmask, ventanas_laterales


def pesos_orden(rng, orden, n):
    vals = sorted([rng.choice([1, 2, 3, 4, 6, 9, 15, 40]) for _ in range(n)], reverse=True)
    w = [0] * n
    for i, e in enumerate(orden):
        w[e] = vals[i]
    return w


def main():
    rng = random.Random(17)
    # P con f
    conos = Conos(9, 5)
    cnt = mal = 0
    for g in leer(BASE / "recta_nueve_prolongable.cert.gz"):
        ps = [r for r in g["pilas"] if r["tipo"] == "P"]
        if not ps:
            continue
        rs = rectas_de(g["largas"], 9)
        for rec in ps:
            datos, usados, vent = validar_estructura(rec, rs, 9)
            rec["datos"] = datos
            ok = conos.ventanas_ok(vent) & conos.ventanas_ok(ventanas_laterales(rec, rec["lateral"]))
            idx = np.nonzero(ok)[0]
            for k in rng.sample(list(idx), min(5, len(idx))):
                w9 = pesos_orden(rng, conos.ords[k], 9)
                w = w9 + [rng.choice([1, 2, 7, 30])]
                sem, filas = masks_rows(rec, 9)
                a = construir_pila(w, sem, filas)
                a = paso_transversal(a, w[9], [wmask(d, w) for d in rec["lateral"]], sum(w9))
                lineas = [[e for e in range(9) if l >> e & 1] + ([9] if l == 480 else []) for l in g["largas"]]
                h = h_por_definicion(10, completar(10, lineas), w)
                r, mot = verificar_ideal(a, h)
                cnt += 1
                if not r:
                    mal += 1
                    print("P MAL", g["cat"], g["idx"], w, mot)
    print("registros P con f: ideales", cnt, "incorrectos", mal, flush=True)
    # X en cinco anclas
    conos = Conos(10, 5)
    cnt = mal = 0
    for g in leer(BASE / "cinco_anclas_prolongables.cert.gz"):
        xs = [r for r in g["pilas"] if r["tipo"] == "X"]
        if not xs:
            continue
        rs = rectas_de(g["largas"], 10)
        for rec in xs:
            q = rec["lateral"][0]
            n_rs = list({l & ~(1 << q) for l in rs if bin(l & ~(1 << q)).count("1") >= 2})
            datos, usados, vent = validar_estructura(rec, n_rs, 10)
            rec["datos"] = datos
            ok = conos.ventanas_ok(vent) & conos.ventanas_ok(ventanas_laterales(rec, rec["lateral"][1:]))
            idx = np.nonzero(ok)[0]
            for k in rng.sample(list(idx), min(3, len(idx))):
                w = pesos_orden(rng, conos.ords[k], 10)
                sem, filas = masks_rows(rec, 10)
                a = construir_pila(w, sem, filas)
                a = paso_transversal(a, w[q], [wmask(d, w) for d in rec["lateral"][1:]], sum(w) - w[q])
                lineas = [[e for e in range(10) if l >> e & 1] for l in g["largas"]]
                h = h_por_definicion(10, completar(10, lineas), w)
                r, mot = verificar_ideal(a, h)
                cnt += 1
                if not r:
                    mal += 1
                    print("X MAL", g["idx"], w, mot)
        if len(conos.cache) > 20000:
            conos.cache.clear()
            conos.prefc.clear()
    print("registros X: ideales", cnt, "incorrectos", mal)


if __name__ == "__main__":
    main()
