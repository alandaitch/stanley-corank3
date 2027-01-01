"""Construye por factibilidad SMT y comprueba ideales completos.

No importa el programa de construcción del autor. Calcula h por conteo
de subconjuntos de copias paralelas según su soporte generador.
Autor Codex (OpenAI). Ningún humano revisó este código.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from math import comb
from random import Random
import signal

import z3


def case(rng, index):
    a = rng.randint(1, 4)
    b = rng.randint(1, 4)
    n = a + b
    host_weights = [rng.randint(1, 3) for _ in range(2)]
    occupants = [set(), set()]
    pair_host = {}

    def attach(pair, g):
        candidates = [i for i, weight in enumerate(host_weights)
                      if weight == g and occupants[i].isdisjoint(pair)]
        if not candidates:
            candidates = [len(host_weights)]
            host_weights.append(g)
            occupants.append(set())
        host = rng.choice(candidates)
        occupants[host].update(pair)
        pair_host[pair] = host

    for q in range(a, n):
        g = rng.randint(0, 3)
        for p in range(a):
            if g:
                attach((p, q), g)
    for p, q in combinations(range(n), 2):
        if (q < a or p >= a) and rng.randrange(3):
            attach((p, q), rng.randint(1, 3))
    A, B = ((1, 2), (2, 1), (2, 3), (3, 2), (1, 1))[index % 5]
    weights = [A] * a + [B] * b + host_weights
    return a, b, weights, pair_host


def signatures(a, b, weights, pair_host):
    n = a + b
    count_g = Counter(weights[n:])
    counts = defaultdict(Counter)
    charge = [0] * (len(weights) - n)
    zeros_BB = 0
    for p, q in combinations(range(n), 2):
        host = pair_host.get((p, q))
        g = 0 if host is None else weights[n + host]
        if host is None:
            count_g[0] += 1
        category = int(p >= a) + int(q >= a)
        counts[g][category] += 1
        if category == 2:
            if host is None:
                zeros_BB += 1
            else:
                charge[host] += 1
    grouped = defaultdict(list)
    for g, load in zip(weights[n:], charge):
        grouped[g].append(load)
    grouped[0] = [1] * zeros_BB + [0] * (count_g[0] - zeros_BB)
    signatures = Counter()
    for g, capacity in count_g.items():
        P, M = counts[g][0], counts[g][1]
        assert M % a == 0
        reserve = M // a
        remaining = capacity - reserve
        assert 2 * P <= a * remaining
        for i, bb_load in enumerate(grouped[g]):
            active = i < reserve
            aa_load = (P // remaining + (i - reserve < P % remaining)
                       if not active else 0)
            signatures[(g, int(active), aa_load, bb_load)] += 1
    return signatures


def fit_table(a, b, signatures, timeout):
    n = a + b
    idlers = [signature for signature, copies in signatures.items() if signature[1:] == (0, 0, 0)
              for _ in range(copies)]
    color = [signature for signature in signatures if signature[1:] != (0, 0, 0)]
    used = sum(signatures[signature] for signature in color)
    model = z3.Solver()
    model.set(timeout=timeout)
    slot = [z3.Int(f"p{i}") for i in range(used)]
    token = [[z3.Bool(f"t{s}_{i}") for i in range(used)] for s in range(n)]

    def count(cells):
        return z3.Sum([z3.If(x, 1, 0) for x in cells])

    for p in slot:
        model.add(p >= 0, p < len(color))
    for i, signature in enumerate(color):
        model.add(count([p == i for p in slot]) == signatures[signature])
    for s in range(n):
        model.add(count(token[s]) == (a - s - 1 if s < a else n - s - 1))
    for i, p in enumerate(slot):
        aa = count([token[s][i] for s in range(a)])
        bb = count([token[s][i] for s in range(a, n)])
        reserved = z3.Or(*(p == j for j, sig in enumerate(color) if sig[1]))
        for j, (_, _, P, Q) in enumerate(color):
            model.add(z3.Implies(p == j, z3.And(aa == P, bb == Q)))
        for s in range(a):
            model.add(z3.Not(z3.And(reserved, token[s][i])))
    first_b_support = [
        z3.Or(*(p == j for j, sig in enumerate(color) if sig[1]))
        for p in slot
    ]
    for s in range(n - 1):
        earlier = first_b_support if s == a - 1 else token[s]
        later = token[s + 1]
        for cut in range(1, used):
            old = count(earlier[:cut])
            new = count(later[:cut])
            model.add(old >= new, old <= new + 1)
    status = model.check()
    if status != z3.sat:
        return str(status), None
    result = model.model()
    labels = idlers + [color[result.eval(p).as_long()] for p in slot]
    placed = [[False] * len(idlers) + [z3.is_true(result.eval(t)) for t in row] for row in token]
    return "sat", (labels, placed)


def virtual_ideal(a, b, A, B, table):
    labels, rows = table
    assert len(rows) == a + b
    result = set()
    height = 0
    previous = None
    for s, row in enumerate(rows):
        if s < a:
            widths = [g + B * reserve + A * token
                      for (g, reserve, _, _), token in zip(labels, row)]
        else:
            widths = [g + B * token for (g, _, _, _), token in zip(labels, row)]
        wall = set()
        offset, remain = 0, sum(widths)
        for width in widths:
            remain -= width
            wall.update((i, j) for i in range(offset, offset + width) for j in range(remain))
            offset += width
        if previous is not None and not wall <= previous:
            raise ArithmeticError("falla contención de losas")
        span = A if s < a else B
        result.update((u, v, z) for u, v in wall for z in range(height, height + span))
        height += span
        previous = wall
    return result


def original_lines(n, weights, hosts):
    full = [set(range(n, len(weights)))]
    for p, q in combinations(range(n), 2):
        pair = (p, q)
        if pair in hosts:
            full.append({p, q, n + hosts[pair]})
        else:
            full.append({p, q})
    seen = set()
    for line in full:
        pairs = set(combinations(sorted(line), 2))
        if seen & pairs:
            raise ValueError("incidencias inválidas")
        seen.update(pairs)
    all_pairs = set(combinations(range(len(weights)), 2))
    return full + [set(pair) for pair in all_pairs - seen]


def generating_counts(n, weights, lines):
    out = Counter()
    if sum(weights) <= 14:
        copies = [p for p, weight in enumerate(weights) for _ in range(weight)]
        for size in range(3, len(copies) + 1):
            out[size] = sum(not any(set(support) <= line for line in lines)
                            for support in combinations(copies, size))
        return out, "clones_explicitos"
    if len(weights) > 14:
        # Cuenta todas las selecciones de cada tamaño y resta las de
        # rango menor que tres. El rango dos tiene una recta única.
        membership = Counter(p for line in lines for p in line)
        line_mass = [sum(weights[p] for p in line) for line in lines]
        for size in range(3, sum(weights) + 1):
            out[size] = (comb(sum(weights), size)
                         - sum(comb(mass, size) for mass in line_mass)
                         + sum((membership[p] - 1) * comb(weight, size)
                               for p, weight in enumerate(weights)))
        return out, "por_rectas"
    for size in range(3, len(weights) + 1):
        for support in combinations(range(len(weights)), size):
            if any(set(support) <= line for line in lines):
                continue
            poly = {0: 1}
            for point in support:
                product = Counter()
                for current, coeff in poly.items():
                    for r in range(1, weights[point] + 1):
                        product[current + r] += coeff * comb(weights[point], r)
                poly = product
            out.update(poly)
    return out, "soportes_explicitos"


def hilbert(n, weights, lines):
    spans, brute = generating_counts(n, weights, lines)
    total = sum(weights)
    h = Counter()
    for size, amount in spans.items():
        for d in range(size - 2):
            h[total - size + d] += amount * (-1) ** d * comb(size - 3, d)
    if any(coefficient < 0 for coefficient in h.values()):
        raise ArithmeticError("coeficiente h negativo")
    return +h, brute


def check_ideal(ideal, top):
    counts = Counter()
    for p in ideal:
        counts[sum(p)] += 1
        maximal = True
        for axis in range(3):
            q = list(p)
            q[axis] -= 1
            if p[axis] and tuple(q) not in ideal:
                raise ArithmeticError("falla cierre por divisores")
            q[axis] += 2
            if tuple(q) in ideal:
                maximal = False
        if maximal and sum(p) != top:
            raise ArithmeticError("falla pureza")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--muestras", type=int, default=55)
    parser.add_argument("--consulta-ms", type=int, default=400)
    parser.add_argument("--tope-total", type=int, default=90)
    args = parser.parse_args()
    if args.tope_total <= 0:
        parser.error("tope positivo requerido")
    signal.alarm(args.tope_total)
    rng = Random(71207)
    stats = Counter()
    for i in range(args.muestras):
        a, b, weights, hosts = case(rng, i)
        profile = signatures(a, b, weights, hosts)
        status, table = fit_table(a, b, profile, args.consulta_ms)
        stats[status] += 1
        if status == "unsat":
            raise ArithmeticError((a, b, profile))
        if status != "sat":
            continue
        ideal = virtual_ideal(a, b, weights[0], weights[a], table)
        want, method = hilbert(a+b, weights, original_lines(a+b, weights, hosts))
        got = check_ideal(ideal, sum(weights)-3)
        if got != want:
            raise ArithmeticError(("hilbert", a, b, weights, hosts, got, want))
        stats["monomios"] += len(ideal)
        stats[method] += 1
        stats["A_menor"] += weights[0] < weights[a]
        stats["dos_grupos_no_unitarios"] += min(a, b) >= 2
        stats["mixtos_no_uniformes_por_anfitrion"] += any(
            count % a != 0 for count in Counter(host for (p, q), host in hosts.items()
                                                if p < a <= q).values())
        if (i + 1) % 10 == 0:
            print("parcial", i + 1, dict(stats), flush=True)
    print(dict(stats), flush=True)


if __name__ == "__main__":
    main()
