"""Comparación con el Teorema 2 de RESULTADO.md (pila anidada por dominancia para todo orden).

1. Muestra al azar (geometría de nueve puntos, orden total). Busca pila por dominancia.
2. Los 315 representantes de recta_nueve.cert.gz sin pila S: órdenes al azar entre sus 3.024.
Cada pila hallada se verifica con pesos aleatorios compatibles con el orden (con empates).
Uso: python3 teorema2.py [muestras]
"""
import random
import sys
import time
from collections import Counter
from pathlib import Path

from nucleo import completar, construir_pila, verificar_ideal, h_por_definicion
from busqueda import buscar_pila_dominancia
from certificados import leer

AQUI = Path(__file__).parent
BASE = AQUI.parents[2] / "continuacion-ponderada" / "local"


def probar(rng, n, rs, orden, c, malos, etiqueta):
    r = buscar_pila_dominancia(n, rs, orden, tiempo=60)
    if r is None or r == "tiempo":
        c[str(r)] += 1
        malos.append((etiqueta, orden, r))
        return
    for _ in range(2):
        vals = sorted([rng.choice([1, 2, 3, 5, 9, 30]) for _ in range(n)], reverse=True)
        w = [0] * n
        for i, e in enumerate(orden):
            w[e] = vals[i]
        a = construir_pila(w, *r)
        ok, mot = verificar_ideal(a, h_por_definicion(n, rs, w))
        if not ok:
            c["IDEAL MAL"] += 1
            malos.append((etiqueta, orden, w, mot))
            return
    c["ok"] += 1


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    rng = random.Random(11)
    t0 = time.time()
    geos = [[tuple(int(x) for x in t) for t in s.split()] for s in open(AQUI / "geometrias_9.txt")]
    c = Counter()
    malos = []
    for it in range(m):
        gi = rng.randrange(len(geos))
        rs = completar(9, geos[gi])
        orden = list(range(9))
        rng.shuffle(orden)
        probar(rng, 9, rs, orden, c, malos, ("geo9", gi))
    print("muestra general n=9:", dict(c), "tiempo", round(time.time() - t0, 1), flush=True)
    c2 = Counter()
    duros = [g for g in leer(BASE / "recta_nueve.cert.gz") if not any(p["tipo"] == "S" for p in g["pilas"])]
    for g in duros:
        lineas = [[e for e in range(9) if l >> e & 1] for l in g["largas"]]
        rs = completar(9, lineas)
        for _ in range(6):
            resto = list(range(5, 9))
            orden = list(range(5)) + resto
            # intercalar al azar las clases de A entre los exteriores ordenados
            rng.shuffle(resto)
            posiciones = sorted(rng.sample(range(9), 4))
            orden = []
            ext = iter(range(5))
            ra = iter(resto)
            for i in range(9):
                orden.append(next(ra) if i in posiciones else next(ext))
            probar(rng, 9, rs, orden, c2, malos, (g["cat"], g["idx"]))
    print("representantes difíciles (315 x 6 órdenes):", dict(c2), "tiempo", round(time.time() - t0, 1))
    for x in malos[:30]:
        print("   ", x)


if __name__ == "__main__":
    main()
