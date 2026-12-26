"""Control de las dos primeras capas por intersección de destinos. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import re
import sys


def pairings(values):
    if not values:
        yield ()
        return
    for b in values[1:]:
        for tail in pairings([a for a in values[1:] if a != b]):
            yield ((values[0], b),) + tail


def lists(w, x, y, pairs):
    for a, b, c in permutations(pairs):
        for z in [((w, y), (x,), a, b, c, (9,)), ((w, y), (x,), a, b, (9,), c)]:
            yield z
            yield z[::-1]


def le(a, b):
    return all(v <= z for v, z in zip(a, b))


def service(mask, candidate):
    # Cada servidor posible guarda todos los prefijos que acepta.
    old = tuple(a for a in range(9) if mask >> a & 1)
    if len(candidate) == len(old):
        return le(old, candidate)
    return len(candidate) == len(old) + 1 and le(candidate, old + (9,))


@cache
def accepted(prefix):
    return [mask for mask in range(512) if service(mask, prefix)]


@cache
def accepts8(pref):
    target = tuple(i for i in range(9) if pref & (1 << i))
    old = [tuple(i for i in range(8) if q & (1 << i)) for q in range(256)]
    return [q for q, p in enumerate(old)
            if (len(p) == len(target) and le(p, target))
            or (len(p) + 1 == len(target) and le(target, p + (8,)))]


@cache
def moves8(edges):
    blocks = [1 << i for i in range(8)] + list(edges)
    return [[x | b for b in blocks if not x & b] for x in range(256)]


def second(groups, above):
    amount = 0
    for pairs, words in groups.items():
        prohibited = above + [{9} | {i for i in range(9) if a >> i & 1} for a in pairs]
        edges = tuple((1 << i) + (1 << j) for i, j in combinations(range(8), 2)
                      if all(len({i, j, 8} & triple) < 2 for triple in prohibited))
        steps = moves8(edges)
        prefix_at = Counter()
        for i, word in enumerate(words):
            for pref in word:
                prefix_at[pref] |= 1 << i
        allowed = [0] * 256
        for prefix, bitset in prefix_at.items():
            for mask in accepts8(prefix):
                allowed[mask] |= bitset

        @cache
        def visit(mask, dest):
            if mask == 255:
                return 1
            total = 0
            for nxt in steps[mask]:
                if allowed[nxt] & dest:
                    total += visit(nxt, allowed[nxt] & dest)
            return total

        amount += visit(0, (1 << len(words)) - 1)
        visit.cache_clear()
    return amount


def count_pair(w, x, y, pairs):
    listed = set(lists(w, x, y, pairs))
    assert len(listed) == 24
    targets = list(listed)
    targets.extend(c for c in permutations(((w, y), (x,), (9,)) + pairs) if c not in listed)
    assert len(set(targets)) == len(targets) == factorial(6)
    prefix_at = Counter()
    for i, target in enumerate(targets):
        pref = ()
        for block in target:
            pref = tuple(sorted(pref + block))
            prefix_at[pref] |= 1 << i
    allowed = [0] * 512
    for prefix, bitset in prefix_at.items():
        for mask in accepted(prefix):
            allowed[mask] |= bitset

    # Compatibilidad por intersección directa con las ternas superiores.
    above = [set(b + (10,)) for b in pairs + ((w, y),)]
    above.extend([{9, 10, 11}, {9, w, 12}, {x, 10, 12}, {y, 11, 12}])
    blocks = [1 << i for i in range(9)]
    blocks.extend((1 << i) + (1 << j) for i, j in combinations(range(9), 2)
                  if all(len({i, j, 9} & triple) < 2 for triple in above))
    steps = [[mask | b for b in blocks if not b & mask] for mask in range(512)]
    listed_bits = (1 << len(listed)) - 1

    @cache
    def count(mask, dest):
        if mask == 511:
            return 1, int(dest <= listed_bits)
        total = stuck = 0
        for nxt in steps[mask]:
            rest = dest & allowed[nxt]
            if rest & listed_bits:
                a, b = count(nxt, rest)
                total += a
                stuck += b
        return total, stuck

    groups = {}

    def gather(mask, dest, word, pairs):
        if mask == 511:
            groups.setdefault(tuple(sorted(pairs)), []).append(word)
            return
        for nxt in steps[mask]:
            rest = dest & allowed[nxt]
            if rest & listed_bits and count(nxt, rest)[1]:
                edge = mask ^ nxt
                extra = (edge,) if edge.bit_count() == 2 else ()
                gather(nxt, rest, word + (nxt,), pairs + extra)

    full = (1 << len(targets)) - 1
    total, stuck = count(0, full)
    if stuck:
        gather(0, full, (), ())
    count.cache_clear()
    return total, stuck, len(groups), second(groups, above)


def historical(path):
    part = path.read_text().split("== Parte 6:")[1].split("== Parte 7:")[0]
    assert "AVISO" not in part and "ATASCADA_DE_CINCO_PASOS" not in part
    ids = set()
    records = {}
    by_worker = Counter()
    totals = Counter()
    rows = re.compile(r"  par (\d+): W0=(\S+) q=\(9,(\d),(\d),(\d)\) x=(\d) (.*)")
    for line in part.splitlines():
        if line.startswith("-- proceso "):
            worker = int(line.split()[-1])
        match = rows.fullmatch(line)
        if not match:
            continue
        idx, word, w, x, y, xx, rest = match.groups()
        assert idx not in ids and x == xx
        ids.add(idx)
        by_worker[worker] += 1
        w, x, y = int(w), int(x), int(y)
        blocks = {tuple(map(int, b)) for b in re.findall(r"\{(\d),(\d)\}", word)}
        blocks.remove(tuple(sorted((w, y))))
        key = (w, x, y, tuple(sorted(blocks)))
        assert key not in records
        quantities = {a: int(v) for a, v in re.findall(r"(\S+?)=(\d+) ", rest + " ")}
        assert quantities["atascadas_de_cinco_pasos"] == 0
        assert quantities["salida_simple"] + quantities["otra_salida"] == quantities["D''_revisadas"]
        totals.update(quantities)
        records[key] = (quantities["excepciones"], quantities["cuaternas"], quantities["D'_revisadas"])
    assert {int(i) for i in ids} == set(range(90))
    assert by_worker == {1: 44, 2: 46}
    assert len(records) == 90
    print("Índices distintos", len(ids), "por proceso", dict(by_worker))
    print("Sumas por par", dict(totals))
    return records


def main():
    path = (Path(sys.argv[1]) if len(sys.argv) > 1 else
            Path(__file__).resolve().parent.parent / "sin_genericas.log")
    records = historical(path)
    candidates = Counter()
    exceptions = Counter()
    lower = Counter()
    for w, x, y in permutations((6, 7, 8)):
        for pairs in pairings(list(range(6))):
            total, stuck, groups, dp = count_pair(w, x, y, pairs)
            assert records.pop((w, x, y, pairs)) == (stuck, groups, dp)
            lower[x] += dp
            candidates[x] += total
            exceptions[x] += stuck
    assert not records
    for x in sorted(candidates):
        print("x =", x, "predecesores", candidates[x], "excepciones", exceptions[x], "predecesores inferiores", lower[x])
    print("Total", sum(candidates.values()), sum(exceptions.values()), sum(lower.values()))


if __name__ == "__main__":
    main()
