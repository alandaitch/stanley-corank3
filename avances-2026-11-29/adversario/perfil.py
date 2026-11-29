"""Perfil de profundidad de la búsqueda en una palabra difícil del registro."""
import collections
import json
import sys

from trop import Buscador, Geometria

reg, caso, seg = sys.argv[1], sys.argv[2], float(sys.argv[3])
d = [json.loads(x) for x in open(reg) if caso in x and '"limite"' in x][0]
w = d["palabra"]
g = Geometria(d["m"], d["R"])
B = Buscador(g, segundos=seg)
prof = collections.Counter()
orig = B.resolver


def res(palabra, k, T, cuenta, pref=None):
    prof[k] += 1
    return orig(palabra, k, T, cuenta, pref)


B.resolver = res
print(d["a"], w, flush=True)
print(B.buscar(w)[0], len(w), flush=True)
print(sorted(prof.items()), flush=True)
