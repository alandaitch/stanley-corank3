"""Tarea 3: estructura del arreglo de Fano de 7 rectas (fijo.jsonl)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import vertices, stype, weight_at, gens, check_cert, gamma
A = [(6, -1, 1), (3, 0, 1), (5, -1, 1), (6, 2, 1), (0, -3, 1), (0, 2, 1), (6, 3, 1)]
print(check_cert(A, [1, 3, 6, 10, 8]))
for v in sorted(vertices(A)):
    lines = [i for i, L in enumerate(A) if weight_at(v, [L])]
    print((int(v[0]), int(v[1])), "rectas", lines, "masa", len(lines), "tipo", stype(v, A))
print("generadores minimales", gens(A))
g, _ = gamma(A, 7)
S = set(g)
mx = [e for e in g if sum(e) == 4]
print("zocalo (grado 4):", sorted(mx))
# pares superpuestos: apice de q sobre un rayo de p
D = {0: "O", 1: "S", 2: "NE"}
for p in range(7):
    for q in range(7):
        if p != q:
            dx, dy = A[q][0] - A[p][0], A[q][1] - A[p][1]
            for i, (ux, uy) in enumerate([(-1, 0), (0, -1), (1, 1)]):
                if dx * uy - dy * ux == 0 and dx * ux + dy * uy > 0:
                    print("superposicion: apice", q, "sobre rayo", D[i], "de", p)
