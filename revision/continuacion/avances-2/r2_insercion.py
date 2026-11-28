# Inserción sucesiva del Teorema I, código propio. Marco (zeta, x, y) = índices (0, 1, 2).
# La coordenada corta de la base debe estar en el índice 2.
import random
from collections import Counter
from r2_nucleo import *

def grupos(G, p, cur):
    cs = set(cur)
    out = []
    for L in G.lines:
        if p in L:
            g = frozenset((L - {p}) & cs)
            if g:
                out.append((g, sum(G.w[x] for x in g)))
    return out

def insertar(G, I0, base, orden, rng, desig1=None, comprobar=True):
    """Devuelve (ideal, motivo, registro). desig1: conjunto designado para la primera inserción.
    Designado = el más pesado (empates al azar). Comprueba (a), (b), (c) del Teorema I."""
    sigma0 = max(m[2] for m in I0)
    kappa0 = sum(G.w[p] for p in base) - 1 - sigma0
    I = set(I0)
    cur = list(base)
    gprev = aprev = None
    reg = []
    for j, p in enumerate(orden, 1):
        gs = grupos(G, p, cur)
        if len(gs) < 2:
            return None, "un solo grupo", reg
        if j == 1 and desig1 is not None:
            Gd = next((x for x in gs if x[0] == desig1), None)
            if Gd is None:
                return None, "designado inexistente", reg
        else:
            top = max(x[1] for x in gs)
            Gd = rng.choice([x for x in gs if x[1] == top])
        otros = [x for x in gs if x is not Gd]
        lim = 2 if j == 1 else aprev + 1
        cond = "ok"
        if otros and max(x[1] for x in otros) > lim:
            cond = "(a)" if j == 1 else "(b)"
        elif j == 1 and Gd[1] > kappa0:
            cond = "(c1)"
        elif j > 1 and Gd[1] > gprev + aprev:
            cond = "(c)"
        reg.append(cond)
        comp = [x[1] for x in otros]
        rng.shuffle(comp)
        comp.append(Gd[1])
        E = escalera(comp)
        sec = {(m[1], m[2]) for m in I if m[0] == 0}
        if not sec <= E:
            return None, "sección fuera de E en j=%d (condición %s)" % (j, cond), reg
        a = G.w[p]
        nuevo = {(z, x, y) for (x, y) in E for z in range(a)}
        nuevo |= {(m[0] + a, m[1], m[2]) for m in I}
        I = nuevo
        cur.append(p)
        gprev, aprev = Gd[1], a
    return I, "ok", reg

def base_dilatada(G, D):
    """Base 2 con b=2: Gamma de D' sobre la simplificación de D, dilatada. Coordenada corta = índice 2."""
    S = G.restrict(D, {p: 1 for p in D})
    Gm = gamma_simple(S)
    if Gm is None:
        return None
    return dilatar(Gm, 2)

def base_apice(G, m, x, rng):
    """Base 3: escalera de los pesos de m (orden al azar) por [0, a_x). Coordenada corta = índice 2."""
    comp = [G.w[p] for p in m]
    rng.shuffle(comp)
    E = escalera(comp)
    return {(xx, yy, z) for (xx, yy) in E for z in range(G.w[x])}
