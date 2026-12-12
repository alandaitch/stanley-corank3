"""Control de las dos construcciones de DOS_LIVIANOS.md.

Realiza la parte unicolor mediante factibilidad SMT y verifica el ideal
completo contra el conteo de subconjuntos generadores de las incidencias.
Autor Codex (OpenAI). Ningún humano revisó este código.
"""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import signal
import sys

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "virtual-extension"))
from control_indep import check_ideal, hilbert, original_lines


def geometry(rng, m, overlap, between):
    masses = []
    occupied = []
    edges = {}

    def attach(pair, slot=None, positive=False):
        if slot is None:
            slot = len(masses)
            masses.append(rng.randint(int(positive), 3))
            occupied.append(set())
        if occupied[slot] & set(pair):
            raise ValueError("el anfitrión recibe pares incidentes")
        edges[pair] = slot
        occupied[slot].update(pair)
        return slot

    shared_y = {(p + 1) % m for p in range(overlap)}
    Y = {p: attach((p, m + 1), positive=p in shared_y) for p in range(m)}
    X = {p: attach((p, m), Y[(p + 1) % m] if p < overlap else None) for p in range(m)}
    U = attach((m, m + 1))
    Y, X = set(Y.values()), set(X.values())
    forbidden = Y | {U} if between else X | Y | {U}
    charges = Counter()
    for p, q in combinations(range(m), 2):
        options = [i for i, used in enumerate(occupied)
                   if i not in forbidden and masses[i] and used.isdisjoint((p, q))]
        place = rng.choice(options) if options and rng.randrange(2) else None
        charges[attach((p, q), place)] += 1
    masses.extend([rng.randint(1, 3) for _ in range(max(0, 2 - sum(w != 0 for w in masses)))])
    return masses, edges, charges, X, Y, U


def unicolor(m, available, charges, initial=None, anchor=None, anchor_first=False, timeout=2500):
    flags = set(initial or ())
    free = [p for p in available if p not in flags and charges[p] == 0]
    active = [p for p in available if p in flags or charges[p]]
    q = len(active)
    solver = z3.Solver()
    solver.set(timeout=timeout)
    cells = [[z3.Bool(f"c_{s}_{i}") for i in range(q)] for s in range(m)]
    if initial is None:
        slot = [z3.IntVal(p) for p in active]
    else:
        slot = [z3.Int(f"j_{i}") for i in range(q)]
        solver.add(z3.Distinct(*slot))
        for p in slot:
            solver.add(z3.Or(*(p == value for value in active)))
        if anchor is not None:
            solver.add(slot[0 if anchor_first else -1] == anchor)
        equivalent = {}
        for p in sorted(active):
            if p != anchor:
                equivalent.setdefault((p in flags, charges[p]), []).append(p)
        for group in equivalent.values():
            for a,b in zip(group,group[1:]):
                for i,p in enumerate(slot):
                    solver.add(z3.Implies(p == b, z3.Or(*(previous == a for previous in slot[:i]))))

    def count(items):
        return z3.Sum([z3.If(x, 1, 0) for x in items])

    for s in range(m):
        solver.add(count(cells[s]) == m - s - 1)
    for i, p in enumerate(slot):
        for j in active:
            solver.add(z3.Implies(p == j, count([row[i] for row in cells]) == charges[j]))
    rows = cells
    if initial is not None:
        rows = [[z3.Or(*(p == j for j in flags)) for p in slot]] + rows
    for earlier, later in zip(rows, rows[1:]):
        for cut in range(1, q):
            diff = count(earlier[:cut]) - count(later[:cut])
            solver.add(diff >= 0, diff <= 1)
    result = solver.check()
    if result != z3.sat:
        raise RuntimeError(f"tabla ordinaria {result}")
    model = solver.model()
    axis = [model.eval(p).as_long() for p in slot]
    used = [{p for p, flag in zip(axis, row) if z3.is_true(model.eval(flag))}
            for row in cells]
    return (axis + free if anchor_first else free + axis), used


def virtual_rows(m, x, y, A, data, between):
    masses, edges, charges, X, Y, U = data
    if between:
        common = X & Y
        anchor = next(iter(common), None)
        front = [p for p in range(len(masses)) if p not in Y | {U} or p == anchor]
        order, a_rows = unicolor(m, front, charges, X, anchor)
        tail = sorted(Y - common)
        order += tail + [U]
        path = reversed(([anchor] if common else []) + tail)
        pivots = [x] + [A] * m + [y]
        pairs = [(X, None, U)] + [(row, None, t) for row,t in zip(a_rows,path)] + [((),None,None)]
    else:
        front = [p for p in range(len(masses)) if p not in X | Y | {U}]
        order, a_rows = unicolor(m, front, charges)
        tail = sorted(Y - X) + sorted(X & Y) + sorted(X - Y)
        path_x = [p for p in reversed(tail) if p in X]
        path_y = [p for p in reversed(tail) if p in Y]
        assert x >= y and path_x[-1] != path_y[-1]
        at = min(tail.index(path_x[-1]), tail.index(path_y[-1])) + 1
        order += tail[:at] + [U] + tail[at:]
        pivots = [A] * m + [x,y]
        pairs = [(row,j,k) for row,j,k in zip(a_rows,path_x,path_y)] + [((),None,U),((),None,None)]
    assert sorted(order) == list(range(len(masses)))
    assert len(pairs) == m + 2
    rows = [[masses[p] + A*(p in row) + x*(p==i) + y*(p==j) for p in order]
            for row,i,j in pairs]
    return rows, pivots


def build_ideal(rows, pivots):
    offset, prior = 0, None
    ideal = set()
    for widths, depth in zip(rows,pivots):
        total = sum(widths)
        prefixes = 0
        wall = set()
        for width in widths:
            prefixes += width
            wall.update((u,v) for u in range(prefixes - width,prefixes) for v in range(total-prefixes))
        if prior is not None and not wall <= prior:
            raise ArithmeticError("contención falsa")
        ideal.update((u,v,z) for u,v in wall for z in range(offset,offset+depth))
        prior = wall
        offset += depth
    return ideal


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--casos",type=int,default=60)
    parser.add_argument("--tope",type=int,default=100)
    args=parser.parse_args()
    if args.tope<=0:
        parser.error("tope positivo requerido")
    signal.alarm(args.tope)
    rng=Random(71208)
    totals=Counter()
    for i in range(args.casos):
        m=rng.randint(2,5)
        between=i%2==0
        c=rng.randint(0,1 if between else m-1)
        A=rng.randint(2,6)
        y=rng.randint(1,A)
        x=rng.randint(1,8) if between else rng.randint(y,A)
        data=geometry(rng,m,c,between)
        rows,pivots=virtual_rows(m,x,y,A,data,between)
        ideal=build_ideal(rows,pivots)
        masses,edges,*_=data
        positive=[i for i,w in enumerate(masses) if w]
        new_id={p:j for j,p in enumerate(positive)}
        weights=[A]*m+[x,y]+[masses[p] for p in positive]
        common={pair:new_id[id] for pair,id in edges.items() if id in new_id}
        h,method=hilbert(m+2,weights,original_lines(m+2,weights,common))
        if check_ideal(ideal,sum(weights)-3)!=h:
            raise ArithmeticError("h-vector no coincide")
        totals["extremos" if between else "al_final"]+=1
        totals["monomios"]+=len(ideal)
        totals[method]+=1
        if c:
            totals["solape"]+=1
    print(dict(totals),flush=True)


if __name__=="__main__":
    main()
