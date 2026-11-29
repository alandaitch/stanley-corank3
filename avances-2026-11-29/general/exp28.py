"""Experimento 28: agregar una recta tropical genuina es un paso tropical?

Para un arreglo genuino y un orden de sus rectas (pesos uno), compara los tipos del
arreglo de las primeras i rectas con los de las primeras i + 1.
Cada cara vieja se parte en a lo sumo tres caras nuevas, una por sector de la recta nueva.
Se busca una eleccion de "cara empujada" por cada cara vieja tal que:
  la firma sea monotona y las demas caras nuevas cumplan la regla de la recta.
"""
import itertools
import random
import sys
from exp25 import arreglo_azar, analizar


def tipos_de(ap):
    r = analizar(ap)
    return None if r is None else r[1]


def mon(col):
    return tuple(sum(1 for c in col if c == k) - 1 for k in (1, 2, 0))


EJE = {1: 0, 2: 1, 0: 2}  # sector de la recta -> coordenada del monomio


def paso_ok(viejos, nuevos):
    """viejos: coloreos de i rectas; nuevos: coloreos de i + 1 rectas (la ultima es la nueva)."""
    hijos = {}
    for col in nuevos:
        base = col[:-1]
        if base in viejos:
            hijos.setdefault(base, []).append(col)
    if any(b not in hijos for b in viejos):
        return False, "cara vieja sin imagen"
    bases = sorted(viejos)
    opciones = [hijos[b] for b in bases]
    total = 1
    for o in opciones:
        total *= len(o)
    if total > 20000:
        return None, "demasiadas opciones"
    todos_nuevos = set(mon(c) for c in nuevos)
    for eleccion in itertools.product(*opciones):
        firma = [(mon(b), EJE[e[-1]]) for b, e in zip(bases, eleccion)]
        ok = True
        for t, k in firma:
            for t2, k2 in firma:
                if k2 != k and t2[k] >= t[k] and all(t2[j] <= t[j] for j in range(3) if j != k):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        movidas = set(mon(e) for e in eleccion)
        for v in todos_nuevos - movidas:
            for t, k in firma:
                if v[k] - 1 >= t[k] and all(v[j] <= t[j] for j in range(3) if j != k):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True, "ok"
    return False, "ninguna eleccion sirve"


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    cuenta = {}
    for _ in range(reps):
        m = rng.randint(4, 7)
        ap = arreglo_azar(m, rng.randint(m, m + 2), rng)
        orden = rng.sample(range(m), m)
        # se empieza cuando las tres primeras rectas no son concurrentes (una cara)
        for i in range(3, m):
            sub_v = [ap[p] for p in orden[:i]]
            sub_n = [ap[p] for p in orden[:i + 1]]
            tv, tn = tipos_de(sub_v), tipos_de(sub_n)
            if tv is None or tn is None or not tv:
                cuenta["omitido"] = cuenta.get("omitido", 0) + 1
                continue
            r, msg = paso_ok(set(tv), tn)
            cuenta[msg] = cuenta.get(msg, 0) + 1
    print(cuenta)
