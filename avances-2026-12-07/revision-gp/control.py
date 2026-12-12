"""Controles del primer bloque sobre dos pesos exteriores.

El modo perfiles verifica la construcción para emparejamientos máximos.
El modo virtual pregunta por una tabla intercalada con columnas libres.
Autor Codex (OpenAI). Ningún humano revisó este código.
"""
import argparse
from collections import Counter, defaultdict
from itertools import accumulate, combinations, pairwise
import json
import lzma
from pathlib import Path
from random import Random
import signal


def maximum_profiles(k, heavy):
    for singleton in (() if k % 2 == 0 else (0, 1)) or (None,):
        pair_count = k // 2
        heavy_inside = heavy - (singleton == 1)
        if not 0 <= heavy_inside <= 2 * pair_count:
            continue
        for two in range(pair_count + 1):
            one = heavy_inside - 2 * two
            zero = pair_count - one - two
            if min(one, zero) >= 0:
                yield (zero, one, two), singleton


def arrange(k, heavy):
    rows = list(maximum_profiles(k, heavy))
    m = k // 2
    prefix = []
    matching = []
    if k % 2 == 0:
        d = heavy - m
        prefix = [2] * max(d, 0) + [0] * max(-d, 0)
        for (zero, one, two), singleton in rows:
            both = min(zero, two)
            matching.append((both, prefix + [2, 0] * both + [1] * one, singleton))
        return list(reversed(sorted(matching)))

    complement = heavy <= m
    if complement:
        rows = [((two, one, zero), 1 - singleton) for (zero, one, two), singleton in rows]
        heavy = k - heavy
    d = heavy - m - 1
    prefix = [2] * d
    remaining = m - d
    upper, lower = [], []
    for (zero, one, two), singleton in rows:
        if singleton == 0:
            shifted = remaining % 2 == 0
            row = prefix + [1] * shifted + [2, 0] * zero + [1] * (one - shifted) + [2]
            upper.append((zero, row, singleton))
        else:
            shifted = remaining % 2 == 1
            row = prefix + [1] * shifted + [0, 2] * zero + [1] * (one - shifted)
            lower.append((zero, row, singleton))
    result = sorted(upper, reverse=True) + sorted(lower)
    if complement:
        return [(t, [2 - score for score in row], 1 - singleton)
                for t, row, singleton in reversed(result)]
    return result


def check_profiles(limit):
    profiles = transitions = prefixes = 0
    for k in range(3, limit + 1):
        for a in range(1, k):
            truth = {(counts, singleton) for counts, singleton in maximum_profiles(k, a)}
            rows = arrange(k, a)
            assert len(rows) == len(truth)
            actual = {(tuple(Counter(row)[j] for j in range(3)), singleton)
                      for _, row, singleton in rows}
            assert actual == truth
            profiles += len(rows)
            for (_, first, _), (_, second, _) in pairwise(rows):
                for left, right in zip(accumulate(first), accumulate(second), strict=True):
                    if left - right not in (0, 1):
                        raise ValueError((k, a, first, second, left, right))
                    prefixes += 1
                transitions += 1
    return {"perfiles": profiles, "transiciones": transitions, "prefijos": prefixes}


def column_profiles(pattern, high):
    profile = defaultdict(lambda: [0, 0, 0])
    for (p, q), column in zip(combinations(range(6), 2), pattern, strict=True):
        kind = int(p >= high) + int(q >= high)
        profile[column][kind] += 1
    return tuple(sorted(tuple(counts) for counts in profile.values()))


def decide_virtual(high, low, profile, timeout, pivots=None):
    import z3

    n = high + low
    block_order = pivots is None
    if block_order:
        pivots = "A" * high + "B" * low
    q = len(profile)
    solver = z3.Solver()
    solver.set(timeout=timeout)
    a = [[z3.Bool(f"a_{s}_{c}") for c in range(q)] for s in range(n)]
    b = [[z3.Bool(f"b_{s}_{c}") for c in range(q)] for s in range(n)]

    def count(cells):
        return z3.Sum([z3.If(cell, 1, 0) for cell in cells])

    for s in range(n):
        solver.add(count(b[s]) == pivots[s + 1:].count("B"))
        solver.add(count(a[s]) == pivots[s + 1:].count("A"))
        solver.add(*(z3.Or(z3.Not(x), z3.Not(y)) for x, y in zip(a[s], b[s])))
    for s in range(n - 1):
        for cut in range(1, q):
            early_a, late_a = count(a[s][:cut]), count(a[s+1][:cut])
            early = early_a + count(b[s][:cut])
            late = late_a + count(b[s + 1][:cut])
            if pivots[s + 1] == "A":
                solver.add(early_a >= late_a, early_a <= late_a + 1)
            else:
                solver.add(early_a == late_a)
            solver.add(early >= late, early <= late + 1)
    histogram = Counter(profile)
    signature = []
    for c in range(q):
        signature.append((
            count([a[s][c] for s in range(n) if pivots[s] == "A"]),
            count([b[s][c] if pivots[s] == "A" else a[s][c] for s in range(n)]),
            count([b[s][c] for s in range(n) if pivots[s] == "B"]),
        ))
    for key, expected in histogram.items():
        selected = [z3.And(*(value == k for value, k in zip(column, key)))
                    for column in signature]
        solver.add(count(selected) == expected)
    result = solver.check()
    return str(result)


def check_pivot_words(timeout):
    pattern = "abcdecdebeadbfg"
    profile = column_profiles(pattern, 3)
    results = {}
    for places in combinations(range(6), 3):
        pivots = "".join("A" if i in places else "B" for i in range(6))
        results[pivots] = decide_virtual(3, 3, profile, timeout, pivots=pivots)
    return results


def check_catalog(path, samples, timeout):
    pool = {}
    with lzma.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            pattern = line.split()[0]
            for high in (2, 3, 4):
                signature = column_profiles(pattern, high)
                pool.setdefault((high, signature), pattern)
    rng = Random(20261207)
    chosen = list(pool)
    rng.shuffle(chosen)
    chosen = sorted(chosen[:samples], key=lambda data: len(data[1]))
    result = Counter()
    print(json.dumps({"perfiles_en_archivo": len(pool), "muestras": len(chosen)}), flush=True)
    for high, profile in chosen:
        answer = decide_virtual(high, 6 - high, profile, timeout)
        result[answer] += 1
        if answer == "unsat":
            print(json.dumps({"A": high, "B": 6-high, "patron": pool[high, profile],
                              "perfil": profile, "resultado": answer}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limite-perfiles", type=int, default=80)
    parser.add_argument("--catalogo", type=Path)
    parser.add_argument("--intercalar-pivotes", action="store_true")
    parser.add_argument("--muestras", type=int, default=100)
    parser.add_argument("--consulta-ms", type=int, default=180)
    parser.add_argument("--tope", type=int, default=120)
    args = parser.parse_args()
    if args.tope <= 0:
        parser.error("el tope debe ser positivo")
    signal.alarm(args.tope)
    if args.intercalar_pivotes:
        print(check_pivot_words(args.consulta_ms), flush=True)
    elif args.catalogo:
        print(dict(check_catalog(args.catalogo, args.muestras, args.consulta_ms)), flush=True)
    else:
        print(check_profiles(args.limite_perfiles), flush=True)


if __name__ == "__main__":
    main()
