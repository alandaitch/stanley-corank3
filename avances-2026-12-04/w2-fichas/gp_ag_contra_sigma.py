# Contraejemplos a "RL vale para todo orden sigma": tres instancias RL con un sigma sin pila (P1).
# Se confirman con dos buscadores: search_sigma (otra IA) y la busqueda completa propia de gp_ag_familias ("libre").
import sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen
from gp5_4_ag_buscar import search_sigma
from gp_ag_familias import buscar
from gp_ag_hueco import rs1_aplica
CASOS = [
 ([[(1, 2), (0, 3)], [(1, 3), (0, 2)], [(0, 1), (2, 3)]], {'r0': 6, 'r1': 13, 'r2': 7, 'r3': 5, 'u0': 3, 'u1': 2, 'u2': 4}, ['r0', 'r3', 'r2', 'r1']),
 ([[(0, 1), (2, 3)], [(0, 3), (1, 2)], [(1, 3), (0, 2)]], {'r0': 7, 'r1': 5, 'r2': 6, 'r3': 14, 'u0': 4, 'u1': 3, 'u2': 2}, ['r2', 'r1', 'r0', 'r3']),
 ([[(1, 2), (0, 3)], [(0, 2), (1, 3)], [(0, 1), (2, 3)]], {'r0': 3, 'r1': 4, 'r2': 3, 'r3': 16, 'u0': 1, 'u1': 2, 'u2': 2}, ['r2', 'r0', 'r1', 'r3']),
]
for pos, a, sg in CASOS:
    g = GeoGen(4, pos, 0)
    s1 = search_sigma(g, a, sg) is not None
    s2 = buscar(g, a, sg, "libre") is not None
    otros = sum(search_sigma(g, a, list(p)) is not None for p in itertools.permutations(g.R))
    print("sigma", sg, "pila con search_sigma:", s1, " con busqueda propia:", s2, "| sigmas con pila:", otros, "de 24 | RS1 aplica:", rs1_aplica(g, a))
