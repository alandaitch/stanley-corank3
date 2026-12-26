"""Controla ideales completos para un peso exterior excepcional.

Recrea incidencias, construye los monomios de cada pared, y calcula el
h-vector por conteo de subconjuntos generadores de copias paralelas.
Autor Codex (OpenAI). Ningún humano revisó este código.
"""
import argparse
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import signal


class Incidence:
    def __init__(self, k, hosts):
        self.r = frozenset(range(k))
        self.l = frozenset(range(k, k + len(hosts)))
        self.points = self.r | self.l
        hosted = {tuple(sorted(pair)): k + i for i, group in enumerate(hosts) for pair in group}
        if len(hosted) != sum(map(len, hosts)):
            raise ValueError("Una secante tiene más de un anfitrión")
        lines = [self.l] if len(self.l) >= 2 else []
        for pair in combinations(sorted(self.r), 2):
            lines.append(frozenset(pair) | ({hosted[pair]} if pair in hosted else set()))
        missing = {frozenset(pair) for pair in combinations(sorted(self.points), 2)}
        for line in lines:
            for pair in combinations(sorted(line), 2):
                missing.remove(frozenset(pair))
        self.lines = lines + sorted(missing, key=lambda line: tuple(sorted(line)))

    def rows(self, center, active):
        classes = [(line & active) - {center} for line in self.lines if center in line]
        return [group for group in classes if group]


def grow(ideal, widths, thickness, axis, side, other):
    """Materializa una escalera entera en las coordenadas side y other."""
    wall = set()
    remaining = sum(widths)
    offset = 0
    for width in widths:
        remaining -= width
        wall.update((u, v) for u in range(offset, offset + width) for v in range(remaining))
        offset += width
    if any((monomial[side], monomial[other]) not in wall
           for monomial in ideal if monomial[axis] == 0):
        raise ValueError(f"Contención de pared falsa en eje {axis}, clases {widths}")
    result = set()
    for monomial in ideal:
        result.add(tuple(value + (thickness if i == axis else 0)
                         for i, value in enumerate(monomial)))
    coordinates = [0, 0, 0]
    for u, v in wall:
        coordinates[side], coordinates[other] = u, v
        for t in range(thickness):
            coordinates[axis] = t
            result.add(tuple(coordinates))
    return result


def peel(geometry, weights, steps, active, ideal, placement):
    axis, side, other = placement
    for center in reversed(steps):
        active.add(center)
        row = geometry.rows(center, active)
        if center in geometry.l:
            # Excepción primero, pares ordinarios antes que los
            # demás rayos y la recta L restante al final.
            row.sort(key=lambda ray: (
                2 if ray <= geometry.l else 0 if 0 in ray else 1,
                -len(ray), tuple(sorted(ray))
            ))
        widths = [sum(weights[p] for p in group) for group in row]
        ideal = grow(ideal, widths, weights[center], axis, side, other)
    return ideal


def h_direct(geometry, weights):
    n = sum(weights.values())
    # Cada selección no generadora con al menos dos soportes
    # se cuenta en una sola recta. Descontamos los soportes únicos.
    line_masses = Counter(sum(weights[p] for p in line) for line in geometry.lines)
    memberships = Counter(p for line in geometry.lines for p in line)
    corrections = Counter()
    for point, weight in weights.items():
        corrections[weight] += memberships[point] - 1
    polynomial = [0] * (n - 2)
    for count in range(3, n + 1):
        spanning = comb(n, count)
        spanning -= sum(num * comb(mass, count) for mass, num in line_masses.items() if mass >= count)
        spanning += sum(num * comb(mass, count) for mass, num in corrections.items() if mass >= count)
        if spanning < 0:
            raise ValueError("Conteo generador negativo")
        for power in range(count - 2):
            polynomial[n - count + power] += spanning * comb(count - 3, power) * (-1) ** power
    return {degree: coefficient for degree, coefficient in enumerate(polynomial) if coefficient}


def build_and_check(k, hosts, weights):
    geometry = Incidence(k, hosts)
    w, x, w_l = weights
    weight = {p: w for p in geometry.r} | dict(zip(sorted(geometry.l), w_l))
    weight[0] = x
    by_flag = {False: [], True: []}
    for point in sorted(geometry.l):
        rays = geometry.rows(point, set(geometry.r) | {point})
        paired_e = any(0 in ray and len(ray) == 2 for ray in rays)
        ordinary = sum(0 not in ray and len(ray) == 2 for ray in rays)
        by_flag[paired_e].append((ordinary, point))
    a = [p for _, p in sorted(by_flag[False])]
    b = [p for _, p in sorted(by_flag[True])]
    base = list(range(k - 2))
    active = set(geometry.r) - set(base)
    ideal = peel(geometry, weight, base, active, set(), (1, 0, 2))
    ideal = peel(geometry, weight, b, active, ideal, (0, 1, 2))
    ideal = peel(geometry, weight, a, active, ideal, (2, 1, 0))
    if active != geometry.points:
        raise ValueError("Puntos sin incorporar")

    degrees = Counter()
    maximum = sum(weight.values()) - 3
    for monomial in ideal:
        degree = sum(monomial)
        degrees[degree] += 1
        below, above = list(monomial), list(monomial)
        maximal = True
        for axis, value in enumerate(monomial):
            below[axis] = value - 1
            above[axis] = value + 1
            if value and tuple(below) not in ideal:
                raise ValueError("El conjunto no es un ideal de orden")
            if tuple(above) in ideal:
                maximal = False
            below[axis] = above[axis] = value
        if maximal and degree != maximum:
            raise ValueError("Ideal no puro")
    if degrees != h_direct(geometry, weight):
        raise ValueError("h-vector incorrecto")
    return len(ideal), bool(a), bool(b), len(base) + len(a) + len(b)


def host_partitions(pairs):
    if not pairs:
        yield ()
        return
    first, *rest = pairs
    for groups in host_partitions(rest):
        yield groups
        yield ((first,),) + groups
    for i, second in enumerate(rest):
        if set(first).isdisjoint(second):
            for groups in host_partitions(rest[:i] + rest[i + 1:]):
                yield ((first, second),) + groups


def random_hosts(rng, k, case):
    n = rng.randint(2, min(k, 8))
    groups = [list() for _ in range(n)]
    touched = [set() for _ in range(n)]
    if case == "solo_b":
        n = min(n, k - 1)
        groups, touched = groups[:n], touched[:n]
        for i in range(n):
            groups[i].append((0, i + 1))
            touched[i].update((0, i + 1))
    pairs = list(combinations(range(k), 2))
    rng.shuffle(pairs)
    for p, q in pairs:
        if p == 0 and case != "mixto":
            continue
        if rng.random() < 0.18:
            continue
        choices = [i for i, taken in enumerate(touched) if p not in taken and q not in taken]
        if choices:
            chosen = rng.choice(choices)
            groups[chosen].append((p, q))
            touched[chosen].update((p, q))
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tope", type=int, default=90)
    parser.add_argument("--azar", type=int, default=300)
    options = parser.parse_args()
    signal.alarm(options.tope)
    rng = Random(20261207)
    total = Counter()

    def check(k, hosts, w, x, l_weights, kind):
        points, a, b, stages = build_and_check(k, hosts, (w, x, l_weights))
        total[kind] += 1
        total["monomios"] += points
        total["etapas"] += stages
        total[f"listas_{int(a)}{int(b)}"] += 1
        total["maximo_monomios"] = max(total["maximo_monomios"], points)

    for k in (3, 4):
        for hosted in host_partitions(tuple(combinations(range(k), 2))):
            hosts = hosted + ((),) * max(0, 2 - len(hosted))
            for w, x in ((1, 1), (1, 7), (6, 1), (3, 3)):
                check(k, hosts, w, x, [1 + i % 4 for i in range(len(hosts))], "exhaustivos")

    for i in range(options.azar):
        k = rng.randint(3, 11)
        case = ("mixto", "solo_a", "solo_b")[i % 3]
        hosts = random_hosts(rng, k, case)
        if case == "solo_b" and len(hosts) < 2:
            raise AssertionError("Faltan dos puntos de la recta")
        w = rng.randint(1, 4)
        x = rng.choice((1, 2, w, 6, 15))
        l_weights = [rng.randint(1, 5) for _ in hosts]
        if k <= 5 and i % 7 == 0:
            l_weights[0] = 31
        check(k, hosts, w, x, l_weights, "azar")
    print(dict(total), flush=True)


if __name__ == "__main__":
    main()
