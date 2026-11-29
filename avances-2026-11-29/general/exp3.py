"""Experimento 3: clasifica los ideales puros de U_{3,4} con pesos 1,2,4,8."""
import itertools
import geom_local  # noqa: F401
import geom
from pelar import todos_T, pelable, clausura

a = [1, 2, 4, 8]
nombres = "ABCD"
g = geom.Geo(4, [], a)
h = geom.hvec_recursivo(g)
sols = todos_T(h)

def deco(e):
    """Exponente + 1 como subconjunto de pesos distintos."""
    s = e + 1
    return "".join(nombres[i] for i in range(4) if s >> i & 1)

clases = {}
for T in sols:
    caras = tuple(sorted(tuple(deco(e) for e in t) for t in T))
    # canonico modulo permutacion de variables
    mejor = None
    for perm in itertools.permutations(range(3)):
        c = tuple(sorted(tuple(f[perm[i]] for i in range(3)) for f in caras))
        if mejor is None or c < mejor:
            mejor = c
    pel = pelable(g, clausura(T))
    clases.setdefault(mejor, []).append(pel)
print("clases modulo variables:", len(clases))
for c, v in sorted(clases.items(), key=lambda kv: (kv[1][0] is None, kv[0])):
    print(" | ".join("(" + ",".join(f) + ")" for f in c), "  n =", len(v),
          "pelable" if v[0] is not None else "NO pelable", v[0] if v[0] else "")
