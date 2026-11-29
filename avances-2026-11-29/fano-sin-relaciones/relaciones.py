"""Verifica que un vector de pesos no tenga a_i = a_j + a_k y que sus sumas de subconjuntos sean distintas.
Uso: python3 relaciones.py 20,21,23,27,35,51,83"""
import itertools
import sys

w = [int(x) for x in sys.argv[1].split(',')]
rel = [(i, j, k) for i in range(7) for j, k in itertools.combinations_with_replacement(range(7), 2)
       if w[i] == w[j] + w[k]]
sumas = {}
for r in range(len(w) + 1):
    for S in itertools.combinations(range(len(w)), r):
        sumas.setdefault(sum(w[i] for i in S), []).append(S)
rep = {s: v for s, v in sumas.items() if len(v) > 1}
print("pesos", w, "relaciones a_i=a_j+a_k:", [(w[i], w[j], w[k]) for i, j, k in rel])
print("sumas repetidas:", len(rep), list(rep.items())[:5])
