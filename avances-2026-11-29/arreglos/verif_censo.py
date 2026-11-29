"""Verifica los arreglos del censo exacto (censo_pg_m.txt) por una via independiente de la grilla de alcobas.
En PG los vertices son los apices y los cruces de pares (Hecho 1). Se calcula s(v) directo, I_A, Gamma_A
y se compara la funcion de Hilbert con h(N, a) por borrado-contraccion, con pesos al azar.
Tambien se controla que los bloques de 3 puntos son las rectas del catalogo.
"""
import ast
import glob
import itertools
import random
import re
from arreglo import geom, generico, gamma_de, hilb
from buscar import corte


def tipo_estricto(q, ap, a):
    s = [0, 0, 0]
    for (cx, cy), w in zip(ap, a):
        v = (q[0] - cx, q[1] - cy, 0)
        mx = max(v)
        idx = [i for i in range(3) if v[i] == mx]
        if len(idx) == 1:
            s[idx[0]] += w
    return tuple(s)


rng = random.Random(3)
tot = mal = 0
for f in sorted(glob.glob("registros/censo_pg_*.txt")):
    for line in open(f):
        mt = re.match(r"(\d+) (\d+) REALIZABLE en PG \d+ ternas (\[.*?\]) \{", line)
        if not mt:
            continue
        m, gi = int(mt.group(1)), int(mt.group(2))
        ap = ast.literal_eval(mt.group(3))
        big = sorted(tuple(sorted(L)) for L in geom.catalogo(m)[gi])
        assert generico(ap)
        V = {}
        for p, q in itertools.combinations(range(m), 2):
            V.setdefault(corte(ap[p], ap[q]), set()).update((p, q))
        bloques = sorted(tuple(sorted(b)) for b in V.values() if len(b) >= 3)
        ok = bloques == big
        for _ in range(2):
            a = [rng.randint(1, 3) for _ in range(m)]
            n = sum(a)
            gens = [tipo_estricto(v, ap, a) for v in list(V) + ap]
            G = gamma_de(gens, n - 2)
            h = geom.hvec_recursivo(geom.Geo(m, big, a))
            ok = ok and hilb(G, n - 2)[: n - 2] == list(h) and hilb(G, n - 2)[n - 2] == 0
        tot += 1
        if not ok:
            mal += 1
            print("FALLA", m, gi, ap)
print("arreglos del censo verificados:", tot, "fallas:", mal)
