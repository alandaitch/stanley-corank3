"""Cámara gp5 175 01234. Ningún humano revisó este texto.

Con 'verificar' lee el certificado por defecto. 'buscar SALIDA' hace de nuevo
la búsqueda desde las 220 construcciones previas. El tiempo de búsqueda local
puede cambiar las ocho construcciones finales. No usar Python con -O.
"""
import argparse
from collections import Counter
from functools import cache
import gzip
import itertools
import json
import math
from pathlib import Path
import random
import signal
import sys

import z3

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parents[1] / 'avances-2026-12-05' / 'un-eje'
CERT = AQUI / 'cert_gp5_175_01234.json.gz'
sys.path.insert(0, str(BASE))
import verificar as vf


def leer(ruta):
    with gzip.open(ruta, 'rt') as f:
        d = json.load(f)
    assert (d['tipo'], d['ci'], d['orden'], d['restriccion']) == ('gp5', 175, '01234', 'tercero')
    assert d['regla'] == [['sigma', 'primero'], ['sigma', 'ultimo']]
    return d['construcciones']


def extensible(c):
    if c['familia'] == 'OM':
        return sorted(c['sigma']) == g.R
    if c['familia'] == 'P1':
        return sorted(c['orden']) == g.R
    if c['familia'] in ('LF', 'IR'):
        return orden(c)[0] in g.L
    return False


def orden(c):
    return c.get('orden_completo') or (c.get('P', []) + c.get('sigma', [])) or c['orden']


M, S = vf.BL.configuraciones(5)[175]
g = vf.Geo(5, [list(e) for e in M] + [[q] for q in S], 0)
V = {p: z3.Real(p) for p in g.points}


@cache
def ge(A, B):
    """a(A) ≥ a(B). El orden de R permite reducir por signos."""
    if A >= B:
        return z3.BoolVal(True)
    if A <= B:
        return z3.BoolVal(False)
    coef = [int(x in A) - int(x in B) for x in g.points]
    # Variables independientes r0-r1, ..., r3-r4, r4, u0, ..., u6.
    d = list(itertools.accumulate(coef[:5])) + coef[5:]
    if min(d) >= 0:
        return z3.BoolVal(True)
    if max(d) <= 0 and min(d[4:]) < 0:
        return z3.BoolVal(False)
    return z3.Sum([V[x] for x in sorted(A-B)]) >= z3.Sum([V[x] for x in sorted(B-A)])


def prefijos(fila):
    return list(itertools.accumulate(fila, frozenset.union))[:-1]


@cache
def transicion(fila, siguiente, q):
    a, b = prefijos(fila), prefijos(siguiente)
    assert all(q not in y for y in b)
    return z3.simplify(z3.And([
        z3.Or([z3.And(ge(x, y), ge(y | {q}, x)) for x in a]) for y in b
    ]))


def region(c):
    o = orden(c)
    if c['familia'] == 'P1':
        ops = [[f] for f in vf.expandir(g, c)[0][1]]
    else:
        ops = vf.filas_pila_rf(g, o, c['omega'])
    assert len(ops) == len(o)
    alcance = [z3.BoolVal(True)] * len(ops[0])
    for fs, gs, q in zip(ops, ops[1:], o[1:]):
        alcance = [z3.simplify(z3.Or([
            z3.And(b, transicion(tuple(f), tuple(h), q))
            for b, f in zip(alcance, fs)
        ])) for h in gs]
    return z3.simplify(z3.Or(alcance))


def solver():
    s = z3.SolverFor('QF_LRA')
    s.set(timeout=35000)
    r = [V[x] for x in g.R]
    s.add(*[x > 0 for x in V.values()], *[i >= j for i, j in zip(r, r[1:])],
          z3.Or([V[x] >= r[2] for x in g.L]))
    return s


def punto(s):
    res = s.check()
    if res == z3.unsat:
        return None
    if res != z3.sat:
        raise RuntimeError(s.reason_unknown())
    m = s.model()
    a = {x: m[V[x]].as_fraction() for x in g.points}
    l = math.lcm(*(x.denominator for x in a.values()))
    return {x: int(y*l) for x, y in a.items()}


def semilla():
    return [c for c in leer(BASE / 'largo' / 'c175_01234.json.gz') if extensible(c)]


def verificar(ruta):
    s = solver()
    C = leer(ruta)
    inicial = semilla()
    assert C[:len(inicial)] == inicial
    n = 0
    for c in C:
        assert extensible(c)
        pilas = vf.expandir(g, c)
        for o, filas in pilas:
            ok, msg = vf.check_stack_classes(g, list(zip(o, filas)))
            assert ok, msg
            assert o[0] in g.L or sorted(o) == g.R
        assert any(vf.vale(p, c['muestra']) for p in pilas)
        n += len(pilas)
        s.add(z3.Not(region(c)))
    print(len(inicial), '+', len(C) - len(inicial), 'construcciones', Counter(c['familia'] for c in C))
    print(n, 'pilas explícitas. Clases, extensibilidad y muestras propias correctas.')
    a = punto(s)
    assert a is None, a
    print('Sin cubrir en la cámara restringida: unsat.')


def buscar(ruta):
    import cubrir_ir as ci
    ci.EXTENSIBLE, ci.EMPATES = True, .9
    G = ci.U.geo(175)[0]
    rng = random.Random(102)
    C = semilla()
    s = solver()
    for c in C:
        s.add(z3.Not(region(c)))
    while True:
        a = punto(s)
        if a is None:
            ci.guardar(str(ruta), 175, '01234', 'tercero', 'unsat', None, C)
            print(len(C), 'construcciones. Sin cubrir: unsat.')
            return
        cands = ci.candidatos(G, a, rng, .18)
        if not cands:
            raise RuntimeError(('Sin candidatos', a))
        nb = ci.nube(G, G.R, a, 'tercero', rng)

        def puntuar(c):
            pr = ci.pre(G, c, a)
            return sum(ci.vale(G, c, pr, b) for b in nb)

        sc, j = max((puntuar(c), j) for j, c in enumerate(cands))
        c = ci.serial(cands[j], a, sc, len(cands))
        assert extensible(c) and any(vf.vale(p, a) for p in vf.expandir(g, c))
        s.add(z3.Not(region(c)))
        C.append(c)
        print(len(C), c['familia'], sc, flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('modo', choices=['verificar', 'buscar'])
    ap.add_argument('archivo', nargs='?', type=Path)
    args = ap.parse_args()
    signal.alarm(150)
    if args.modo == 'verificar':
        verificar(args.archivo or CERT)
    else:
        if not args.archivo or args.archivo.exists():
            ap.error('Para buscar, indicá un archivo de salida que todavía no exista.')
        buscar(args.archivo)
