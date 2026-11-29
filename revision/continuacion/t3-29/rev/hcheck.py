"""Ideal de la pila del Teorema 7 contra h(N*) calculado por Tutte.

Uso: python3 hcheck.py m instancias semilla
m = 5 o 6 (catalogo), 7 (Fano).
"""
import random
import sys
import rgeo
import t7


def main():
    m, n_inst, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    geos = [rgeo.fano()] if m == 7 else rgeo.catalogo(m)
    ok = bad = neg_ok = neg_tot = 0
    for _ in range(n_inst):
        g = rng.choice(geos)
        a = t7.pesos_lex(g.m, rng, base=(g.m - 2) * 2 ** (g.m - 1) + 1)
        h = rgeo.h_tutte(g, a)
        for p in range(g.m):
            if not g.rango3(set(range(g.m)) - {p}):
                continue
            cen = t7.pila_r1(g, p, a)
            ts = t7.ternas(g, cen, a)
            ords = t7.ordenes_regla(g, cen, a, rng, "medio")
            an, _ = rgeo.pila_anidada(g, cen, ords, a)
            es_id, puro, cnt = rgeo.ideal_pila(g, cen, ords, a)
            if not any(d for _, d in ts):
                if an and es_id and puro and cnt == h:
                    ok += 1
                else:
                    bad += 1
                    print("FALLA", g.rectas, a, p, an, es_id, puro)
            elif not an:
                neg_tot += 1
                neg_ok += (not es_id)
    print("m", m, "pilas T7 verificadas contra h:", ok, "fallas:", bad,
          "| control: pilas no anidadas", neg_tot, "detectadas como no ideal", neg_ok)


if __name__ == "__main__":
    main()
