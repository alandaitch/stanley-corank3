"""Control cruzado: trop.py contra construir.py del autor en palabras chicas.

Uso: python3 cruce_autor.py <cantidad> <semilla> <segundos totales>
Palabras de 4 a 6 puntos, pesos 1 a 3. Compara 'hay pila' en cada palabra.
El programa del autor solo se usa aquí, para comparar respuestas.
"""
import json
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(AQUI, "..", "general")
sys.path.insert(0, AQUI)
from trop import Buscador, Geometria  # noqa: E402
sys.path.insert(0, GEN)
import construir  # noqa: E402
import geom as geom_autor  # noqa: E402


def main():
    n, sem, total = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(sem)
    fin = time.time() + total
    fo = open(os.path.join(AQUI, "registros", "cruce_autor_%d.jsonl" % sem), "w")
    tab = {}
    hechas = 0
    while hechas < n and time.time() < fin:
        m = rng.choice([4, 5, 5, 6])
        R = rng.choice(geom_autor.catalogo(m))
        a = [rng.randint(1, 3 if m < 6 else 2) for _ in range(m)]
        g = Geometria(m, R)
        w = [p for p in range(m) for _ in range(a[p])]
        rng.shuffle(w)
        if len(set(w[:3])) < 3 or g.colineal(w[:3]):
            continue
        hechas += 1
        B = Buscador(g, segundos=10)
        mio, _ = B.buscar(w)
        c = construir.Constructor(m, [tuple(L) for L in R], limite=20000, rng=random.Random(1))
        T = c.construir(list(w))
        if T is not None:
            suyo = "si"
        elif c.nodos > c.limite:
            suyo = "limite"
        else:
            suyo = "no"
        k = (mio, suyo)
        tab[str(k)] = tab.get(str(k), 0) + 1
        fo.write(json.dumps({"m": m, "R": R, "a": a, "palabra": w, "mio": mio, "autor": suyo}) + "\n")
        if mio != suyo and "limite" not in (mio, suyo):
            print("DIFERENCIA", m, R, a, w, mio, suyo, flush=True)
    res = {"palabras": hechas, "tabla": tab}
    fo.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
