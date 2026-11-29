"""Revisor, ronda 3. Corre el programa entero del autor SOLO para obtener numeros de un certificado.
La construccion y la verificacion son propias (r3_base, r3_tl).
Uso: python3 r3_run.py <modo> [args]
"""
import json
import os
import sys
import time
from itertools import permutations

AQUI = os.path.dirname(os.path.abspath(__file__))
AUT = os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "un-punto-pesado-2")
sys.path.insert(0, AQUI)
sys.path.append(AUT)

from r3_base import hvec_perfil, construir, apoyo, histo, verificar_ideal, lineas_perfil  # noqa
from r3_tl import regiones_tl  # noqa


def b_propio(rayos, ext3):
    W, e2 = lineas_perfil(rayos, ext3)
    ext = list(ext3) + [2] * e2
    mx = max(ext)
    return {w: sum(1 for l in ext if l > w) for w in range(1, mx)}


def chequear(rayos, ext3, orden, sol, pesos=(1, 2, 3)):
    regs = regiones_tl(orden, sol)
    marcas, err = construir(orden, regs)
    if err:
        return "tesela:%s" % (err[:2],)
    ok, donde = apoyo(marcas)
    if not ok:
        return "apoyo:%s" % (donde,)
    b = b_propio(rayos, ext3)
    hs = histo(orden, marcas, regs)
    for w in set(b) | set(hs):
        if b.get(w, 0) != hs.get(w, 0):
            return "histo w=%d: %d vs %d" % (w, hs.get(w, 0), b.get(w, 0))
    for a in pesos:
        hv = hvec_perfil(rayos, ext3, a)
        c, p, hi, det = verificar_ideal(orden, marcas, a, hv)
        if not (c and p and hi):
            return "ideal a=%d %s" % (a, det)
    return "ok"


def ordenes(rayos, tope=6):
    vistos = []
    base = sorted(rayos, reverse=True)
    cands = [tuple(base), tuple(sorted(rayos))]
    for pm in permutations(base):
        if pm not in cands:
            cands.append(pm)
        if len(cands) >= tope:
            break
    return cands


def certificado(rayos, ext3, smax, tiempo=60, amax=None, tope=6):
    import puentes_largos as PL
    b = b_propio(rayos, ext3)
    for o in ordenes(rayos, tope):
        s = PL.ranuras_largas(list(o), b, tiempo, smax, amax)
        if s is not None:
            return list(o), s
    return None, None
