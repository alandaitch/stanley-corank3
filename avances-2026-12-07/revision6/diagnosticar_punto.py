"""Decide en un vector positivo si hay pila de recta fija y pila P1.

Autor Codex (OpenAI). Ningún humano revisó este código.
Enumera todos los órdenes y reconstruye las clases por incidencias.
"""
import argparse
from functools import cache
from itertools import accumulate, pairwise, permutations
import json
import signal

from verificar_dos import geometry


def contraction_rows(sigma, omega, lines):
    active = set(sigma) | set(omega)
    result = []
    for center in sigma:
        active.remove(center)
        classes = {}
        for line in lines:
            if center in line and line & active:
                group = line & active
                (host,) = group & set(omega)
                if host in classes:
                    raise ValueError(f"dos clases en {host}")
                classes[host] = group
        if sum(map(len, classes.values())) != len(active) or set(classes) != set(omega):
            raise ValueError("las clases no particionan la contracción")
        result.append(tuple(classes[p] for p in omega))
    return result


@cache
def staircase(class_weights):
    """Esquinas de una escalera, del extremo alto al extremo ancho."""
    total = sum(class_weights)
    return tuple((prefix, total - prefix) for prefix in tuple(accumulate(class_weights))[:-1])


@cache
def fits(earlier, later):
    """Compara las esquinas por recorrido en orden de ancho creciente."""
    containers = iter(staircase(earlier))
    width, height = next(containers)
    for needed_width, needed_height in staircase(later):
        while width < needed_width:
            point = next(containers, None)
            if point is None:
                return False
            width, height = point
        if height < needed_height:
            return False
    return True


def weights_of(row, a):
    return tuple(sum(a[p] for p in group) for group in row)


def row_at_order(row, order):
    return tuple(row[i] for i in order)


def valid_fixed(rows, orders):
    accepted = []
    for order in orders:
        candidate = [row_at_order(row, order) for row in rows]
        if all(fits(early, late) for early, late in pairwise(candidate)):
            accepted.append(order)
    return accepted


def choose_p1(rows, orders):
    reachable = dict.fromkeys(orders)
    parents = []
    for earlier, later in pairwise(rows):
        candidates = {}
        supports = {order: row_at_order(earlier, order) for order in reachable}
        for order in orders:
            after = row_at_order(later, order)
            for previous, before in supports.items():
                if fits(before, after):
                    candidates[order] = previous
                    break
        if not candidates:
            return None
        parents.append(candidates)
        reachable = candidates
    final = [next(iter(reachable))]
    for stage in reversed(parents):
        final.append(stage[final[-1]])
    return list(reversed(final))


def audit(word, weights):
    r, l, lines = geometry(word, True)
    exterior = sorted(r)
    hosts = sorted(l, key=lambda p: int(p[1:]))
    if len(weights) != len(exterior) + len(hosts) or min(weights) <= 0:
        raise ValueError("se requieren pesos positivos para todos los puntos")
    a = dict(zip(exterior + hosts, weights))
    if len(hosts) < 2:
        raise ValueError("L debe tener al menos dos puntos")
    orders = tuple(permutations(range(len(hosts))))
    first_p1 = None
    fixed_count = 0
    for sigma in permutations(exterior):
        classes = contraction_rows(sigma, hosts, lines)
        rows = [weights_of(row, a) for row in classes]
        fixed_count += len(valid_fixed(rows, orders))
        if first_p1 is None:
            orders_p1 = choose_p1(rows, orders)
            if orders_p1:
                found = [row_at_order(row, order) for row, order in zip(classes, orders_p1)]
                first_p1 = {
                    "sigma": sigma,
                    "filas": [[sorted(group) for group in row] for row in found],
                    "cortes": [tuple(accumulate(weights_of(row, a)))[:-1] for row in found],
                }
    return {"patron": word, "pesos": a, "ordenes": len(tuple(permutations(exterior))) * len(orders),
            "rectas_fijas_validas": fixed_count, "primera_P1": first_p1,
            "rectas_R": sorted(sorted(line & r) for line in lines if len(line & r) > 2)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("patron")
    parser.add_argument("pesos", nargs="+", type=int)
    parser.add_argument("--tope", type=int, default=90)
    args = parser.parse_args()
    if args.tope <= 0:
        parser.error("el tope debe ser positivo")
    signal.alarm(args.tope)
    result = audit(args.patron, args.pesos)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
