"""Tablas de fichas con todos los órdenes de pivote permitidos.

El modelo conserva la cuota AA, AB y BB de cada tipo de columna, pero
no fija ni los pivotes ni la permutación de columnas.
Autor Codex (OpenAI). Ningún humano revisó este código.
"""
import argparse
from collections import Counter
import json
import lzma
from pathlib import Path
import signal

import z3

from control import column_profiles


def solve(a, b, profile, A, B, tope_ms, position):
    n, q = a + b, len(profile)
    solver = z3.Solver()
    solver.set(timeout=tope_ms)
    pivots = [z3.Bool(f"p_{i}") for i in range(n)]
    first = [[z3.Bool(f"a_{i}_{j}") for j in range(q)] for i in range(n)]
    second = [[z3.Bool(f"b_{i}_{j}") for j in range(q)] for i in range(n)]

    def count(terms):
        return z3.Sum([z3.If(term, 1, 0) for term in terms])

    solver.add(count(pivots) == a)
    if position == "A_primero":
        solver.add(*pivots[:a], *(z3.Not(p) for p in pivots[a:]))
    elif position == "B_primero":
        solver.add(*(z3.Not(p) for p in pivots[:b]), *pivots[b:])
    elif position == "B_extremos":
        solver.add(z3.Not(pivots[0]), z3.Not(pivots[-1]))
    for i in range(n):
        solver.add(count(first[i]) == count(pivots[i+1:]))
        solver.add(count(second[i]) == n-i-1-count(pivots[i+1:]))
        solver.add(*(z3.Or(z3.Not(x), z3.Not(y)) for x, y in zip(first[i], second[i])))
    for i in range(n - 1):
        for p in range(1, q):
            delta_a = count(first[i][:p]) - count(first[i+1][:p])
            delta_b = count(second[i][:p]) - count(second[i+1][:p])
            difference = A*delta_a+B*delta_b
            solver.add(difference >= 0, difference <= z3.If(pivots[i+1], A, B))
    possible = Counter(profile)
    signatures = []
    for j in range(q):
        aa = count([z3.And(p, first[i][j]) for i, p in enumerate(pivots)])
        bb = count([z3.And(z3.Not(p), second[i][j]) for i, p in enumerate(pivots)])
        ab = count([z3.If(p, second[i][j], first[i][j]) for i, p in enumerate(pivots)])
        signatures.append((aa, ab, bb))
    for target, multiplicity in possible.items():
        solver.add(count([z3.And(*(value == t for value, t in zip(sig, target)))
                          for sig in signatures]) == multiplicity)
    result = solver.check()
    if result != z3.sat:
        return str(result), None
    model = solver.model()
    return "sat", {
        "pivotes": "".join("A" if z3.is_true(model.eval(p)) else "B" for p in pivots),
        "filas": ["".join("A" if z3.is_true(model.eval(x)) else
                          "B" if z3.is_true(model.eval(y)) else "."
                          for x, y in zip(xrow, yrow)) for xrow, yrow in zip(first, second)],
        "columnas": [tuple(model.eval(c).as_long() for c in group) for group in signatures],
    }


def validate(solution, a, b, profile, A, B):
    pivots = solution["pivotes"]
    rows = solution["filas"]
    signature = solution["columnas"]
    assert pivots.count("A") == a and pivots.count("B") == b
    assert Counter(map(tuple, signature)) == Counter(profile)
    for i, row in enumerate(rows):
        assert row.count("A") == pivots[i+1:].count("A")
        assert row.count("B") == pivots[i+1:].count("B")
    for j, expected in enumerate(signature):
        actual = Counter("".join(sorted(pivot + row[j]))
                         for pivot, row in zip(pivots, rows) if row[j] != ".")
        assert tuple(actual[k] for k in ("AA","AB","BB")) == tuple(expected)
    weight = {".":0,"A":A,"B":B}
    for i, (old, new) in enumerate(zip(rows, rows[1:])):
        difference = 0
        for p,q in zip(old,new):
            difference += weight[p]-weight[q]
            assert 0 <= difference <= weight[pivots[i+1]]


def inputs(path, a):
    signatures = {}
    with lzma.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            pattern = line.split()[0]
            profile = column_profiles(pattern, a)
            signatures.setdefault(profile, pattern)
    return signatures


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    target=parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--catalogo",type=Path)
    target.add_argument("--patron")
    parser.add_argument("--cantidad-A",type=int,default=4)
    parser.add_argument("--peso-A",type=int,default=10)
    parser.add_argument("--peso-B",type=int,default=1)
    parser.add_argument("--posicion",choices=("libre","A_primero","B_primero","B_extremos"),default="libre")
    parser.add_argument("--muestras",type=int,default=40)
    parser.add_argument("--consulta-ms",type=int,default=600)
    parser.add_argument("--tope-total",type=int,default=100)
    args=parser.parse_args()
    if min(args.tope_total,args.consulta_ms,args.peso_B,args.cantidad_A,6-args.cantidad_A)<=0 or args.peso_A<=args.peso_B:
        parser.error("se requieren topes positivos, 1≤cantidad A≤5 y A>B>0")
    signal.alarm(args.tope_total)
    a,b=args.cantidad_A,6-args.cantidad_A
    source=inputs(args.catalogo,a) if args.catalogo else {column_profiles(args.patron,a):args.patron}
    # Los patrones densos colocan más restricciones por columna.
    ordered=sorted(source, key=lambda key:(len(key),sum(p*q+p*r+q*r for p,q,r in key)), reverse=False)
    summary=Counter()
    print(json.dumps({"universo":len(source),"A":a,"B":b,"pesos":(args.peso_A,args.peso_B),"posicion":args.posicion}),flush=True)
    for profile in ordered[:args.muestras]:
        state, witness=solve(a,b,profile,args.peso_A,args.peso_B,args.consulta_ms,args.posicion)
        summary[state]+=1
        if witness:
            validate(witness,a,b,profile,args.peso_A,args.peso_B)
        if args.patron or state=="unsat":
            print(json.dumps({"patron":source[profile],"perfil":profile,"estado":state,"tabla":witness}),flush=True)
    print(json.dumps(dict(summary),sort_keys=True),flush=True)


if __name__=="__main__":
    main()
