"""Control independiente de las construcciones de RESULTADO.md.

Autor Codex (OpenAI). Ningún humano revisó este código.
Usa extremos de conteo por prefijo para el lema binario e inclusión de
perfiles de escalera en la malla entera para las pilas.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from random import Random
import signal


def bins(a, b, m):
    left = (b - a) // 2
    capacity = a + b
    if m >= b:
        midpoint = left + a
        radius = capacity - m
        begin, end = midpoint - radius, midpoint + radius
        inner = [(i, i + 1) for i in range(begin, end, 2)]
        return [(i,) for i in range(begin)] + inner + [(i,) for i in range(end, capacity)]
    if m >= a:
        removed = b - m
        begin = left + removed % 2
        inner = [(i, i + 1) for i in range(begin, begin + 2 * a, 2)]
        return ([(i,) for i in range(left - removed // 2)] + inner
                + [(i,) for i in range(capacity - ((b - a) - left - (removed + 1) // 2), capacity)])
    begin = left + (b - a) % 2 + a - m
    return [(i, i + 1) for i in range(begin, begin + 2 * m, 2)]


def letters(a, b):
    left = (b - a) // 2
    return [1] * left + [1, 0] * a + [1] * (b - a - left)


def extrema(boxes, capacity):
    """Para cada prefijo, menor y mayor conteo entre todas las elecciones."""
    start = Counter(min(box) for box in boxes)
    end = Counter(max(box) for box in boxes)
    lower = upper = 0
    for i in range(capacity):
        lower += end[i]
        upper += start[i]
        yield lower, upper


def exhaustive_binary(capacity_limit):
    count = 0
    for capacity in range(2, capacity_limit + 1):
        for a in range(1, capacity // 2 + 1):
            b = capacity - a
            word = letters(a, b)
            ranges = []
            for m in range(capacity + 1):
                boxes = bins(a, b, m)
                if len(boxes) != m or any(p[-1] >= q[0] for p, q in pairwise(boxes)):
                    raise ValueError(f"Casillas superpuestas: {a}, {b}, {m}")
                choices = [{word[index] for index in box} for box in boxes]
                if (sum(choice == {0} for choice in choices),
                        sum(0 in choice for choice in choices)) != (max(0, m - b), min(m, a)):
                    raise ValueError(f"Multiplicidad imposible: {a}, {b}, {m}")
                ranges.append(tuple(extrema(boxes, capacity)))
                count += 1
            for m, (earlier, later) in enumerate(pairwise(ranges)):
                for (lower_late, upper_late), (lower_early, upper_early) in zip(earlier, later):
                    if lower_early < upper_late or upper_early - lower_late > 1:
                        raise ValueError(f"Se rompe una diferencia de prefijos: {a}, {b}, {m}")
    return count


def generate(rng, k, palette, absence):
    """Cada anfitrión aloja un emparejamiento de aristas de R."""
    weights = {}
    occupied = {}
    hosted = {}
    pairs = list(combinations(range(k), 2))
    rng.shuffle(pairs)
    for left, right in pairs:
        if rng.randrange(100) < absence:
            continue
        eligible = [host for host, support in occupied.items()
                    if left not in support and right not in support]
        if eligible and rng.randrange(4):
            host = rng.choice(eligible)
        else:
            host = k + len(weights)
            weights[host] = rng.choice(palette)
            occupied[host] = set()
        occupied[host].update((left, right))
        hosted[left, right] = host
    return hosted, weights


def choose_binary(k, hosted, w_l):
    counts = Counter(w_l.values())
    types = sorted({w_l[hosted[pair]] if pair in hosted else 0
                    for pair in combinations(range(k), 2)})
    if not types or len(types) > 2:
        raise ValueError(f"Tipos de base fuera del supuesto: {types}")
    if 0 in types:
        counts[0] = k - 1
    types.sort(key=lambda g: (counts[g], g))
    if len(types) == 1:
        arrangement = types * counts[types[0]]
    else:
        a, b = (counts[g] for g in types)
        arrangement = [types[i] for i in letters(a, b)]

    def select(s, tickets):
        m = k - s - 1
        if len(types) == 1:
            return [list(range(m))]
        cells = bins(a, b, m)
        need_a = len(tickets[types[0]]) - sum(
            all(arrangement[j] == types[0] for j in cell) for cell in cells)
        preferred = []
        for cell in cells:
            options = {arrangement[j]: j for j in cell}
            if len(options) == 2:
                preferred.append(options[types[0] if need_a > 0 else types[1]])
                need_a -= int(need_a > 0)
            else:
                preferred.append(cell[0])
        if need_a:
            raise ValueError("La elección agotó las letras disponibles")
        return [[i for i in preferred if arrangement[i] == g] for g in types]

    arrangement.extend(g for g, n in sorted(counts.items()) if g not in types for _ in range(n))
    return arrangement, lambda s, tickets: dict(zip(types, select(s, tickets)))


def choose_diagonal(k, hosted, w_l, rng):
    positions = {}
    for s, t in combinations(range(k), 2):
        g = w_l[hosted[s, t]] if (s, t) in hosted else 0
        positions[s, t] = (2 * t - s, g)
    used = sorted(set(positions.values()))
    counts = Counter(w_l.values())
    required = Counter(g for _, g in used if g)
    for g, n in required.items():
        for _ in range(max(0, n - counts[g])):
            w_l[k + len(w_l)] = g
    pad_l(k, w_l, rng)
    extra = Counter(w_l.values()) - required
    arrangement = [g for _, g in used] + [g for g, n in extra.items() for _ in range(n)]
    index = {position: i for i, position in enumerate(used)}

    def select(s, tickets):
        return {g: [index[positions[s, ticket]] for ticket in points]
                for g, points in tickets.items()}

    return arrangement, select


def pad_l(k, w_l, rng):
    for _ in range(rng.randrange(4) + max(0, 2 - len(w_l))):
        w_l[k + len(w_l)] = rng.choice((1, 2, 13, 20))


def make_rows(k, hosted, w_l, arrangement, select):
    for s in range(k):
        free = defaultdict(list)
        ticket = defaultdict(list)
        attached = {t: hosted[s, t] for t in range(s + 1, k) if (s, t) in hosted}
        for p in w_l.keys() - set(attached.values()):
            free[w_l[p]].append(p)
        for t in range(s + 1, k):
            ticket[w_l[attached[t]] if t in attached else 0].append(t)
        slots = [()] * len(arrangement)
        for g, indices in select(s, ticket).items():
            if len(indices) != len(ticket[g]):
                raise ValueError("No se asignó una posición a cada ficha")
            for i, t in zip(indices, ticket[g]):
                if slots[i] or arrangement[i] != g:
                    raise ValueError("Asignación de ficha a posición incompatible")
                slots[i] = (t, attached[t]) if t in attached else (t,)
        for i, g in enumerate(arrangement):
            if g and not slots[i]:
                slots[i] = (free[g].pop(),)
        if any(free.values()):
            raise ValueError("Puntos de L que no entraron en la fila")
        yield tuple(group for group in slots if group)


def stair_profile(row, weights):
    """Altura efectiva de la escalera en cada coordenada de la malla."""
    widths = [sum(weights[p] for p in cl) for cl in row]
    out = []
    suffix = sum(widths)
    for width in widths:
        suffix -= width
        if suffix:
            out.extend([suffix] * width)
    return out


def check_stack(rows, hosted, w_r, w_l):
    k = len(w_r)
    stages = 0
    profiles = []
    weights = dict(enumerate(w_r)) | w_l
    for s, row in enumerate(rows):
        # En N_s / r_s la única dependencia de dos vivos distintos
        # proviene de una terna {r_s, t, u} con u anfitrión de {s,t}.
        points = set(range(s + 1, k)) | w_l.keys()
        pairs = {frozenset((t, p)) for (v, t), p in hosted.items() if s == v}
        singletons = {frozenset((p,)) for p in points - set().union(*pairs)}
        if sorted(map(sorted, row)) != sorted(map(sorted, pairs | singletons)):
            raise ValueError(f"Fila incompatible con la contracción en {s}")
        profiles.append(stair_profile(row, weights))
        stages += 1
    if stages != k:
        raise ValueError(f"Cantidad de etapas incorrecta: {stages}")
    for above, below in pairwise(profiles):
        if len(above) < len(below) or any(a < b for a, b in zip(above, below)):
            raise ValueError("La escalera siguiente sobresale")
    return stages


def configurations(samples, rng):
    stats = Counter()
    for i in range(samples):
        k = rng.randint(2, 13)
        palette, absent = ((2, 9), 0) if i % 3 == 0 else ((2,), (37, 100)[i % 2])
        hosted, w_l = generate(rng, k, palette, absent)
        pad_l(k, w_l, rng)
        w_r = [rng.choice((1, 2, 3, 12))] * k
        w_r[0] = rng.choice((1, 2, 3, 12))
        arrangement, selector = choose_binary(k, hosted, w_l)
        stats["etapas_binarias"] += check_stack(make_rows(k, hosted, w_l, arrangement, selector),
                                                hosted, w_r, w_l)
        hosted, w_l = generate(rng, k, (1, 2, 3, 12, 20), (0, 33, 100)[i % 3])
        w_r = [rng.randint(1, 12)] + sorted((rng.randint(1, 12) for _ in range(k - 1)), reverse=True)
        arrangement, selector = choose_diagonal(k, hosted, w_l, rng)
        stats["etapas_diagonales"] += check_stack(make_rows(k, hosted, w_l, arrangement, selector),
                                                  hosted, w_r, w_l)
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacidad", type=int, default=60)
    parser.add_argument("--muestras", type=int, default=1000)
    parser.add_argument("--tope", type=int, default=60)
    options = parser.parse_args()
    signal.alarm(options.tope)
    print("Filas binarias recorridas:", exhaustive_binary(options.capacidad), flush=True)
    print("Pilas de cada construcción:", options.muestras, flush=True)
    print("Etapas recorridas:", dict(configurations(options.muestras, Random(713))), flush=True)


if __name__ == "__main__":
    main()
