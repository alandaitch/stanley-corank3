"""Comprueba por cajas la unión exacta de pilas con seis puntos exteriores.

Autor Codex (OpenAI). Ningún humano revisó este código.
El archivo de entrada da una lista de (sigma, omega) por patrón.
"""
import argparse
from functools import cache
from itertools import combinations, pairwise
import json
from pathlib import Path
import signal

import z3


def no_duplicate_keys(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"clave repetida: {key}")
        data[key] = value
    return data


def geometry(word, allow_collinear):
    exterior = {f"r{i}" for i in range(6)}
    if len(word) != 15 or "".join(dict.fromkeys(word)) != "abcdefghijklmno"[:len(set(word))]:
        raise ValueError(f"patrón no canónico: {word}")
    names = {letter: f"u{ord(letter) - ord('a')}" for letter in set(word)}
    by_host = {p: set() for p in names.values()}
    lines = []
    for (a, b), letter in zip(combinations(sorted(exterior), 2), word):
        by_host[names[letter]].add(frozenset((a, b)))
    for host, host_edges in by_host.items():
        remaining = set(host_edges)
        while remaining:
            component = set(remaining.pop())
            while True:
                touching = {pair for pair in remaining if pair & component}
                if not touching:
                    break
                component.update(set().union(*touching))
                remaining.difference_update(touching)
            if any(frozenset(pair) not in host_edges for pair in combinations(component, 2)):
                raise ValueError(f"clique incompleta para {host}")
            if len(component) > 2 and not allow_collinear:
                raise ValueError(f"pares incidentes en el anfitrión {host}")
            lines.append(frozenset(component | {host}))
    hosts = set(by_host)
    lines.append(frozenset(hosts))
    all_pairs = {frozenset(pair) for pair in combinations(exterior | hosts, 2)}
    for line in lines:
        for pair in combinations(line, 2):
            all_pairs.remove(frozenset(pair))
    return exterior, hosts, lines + list(all_pairs)


def corners(row):
    # Dos lados de una caja, obtenidos de la partición de los puntos
    # en un prefijo y su complemento. Una caja degenerada es vacía.
    left = frozenset()
    right = frozenset.union(*row)
    answer = []
    for group in row[:-1]:
        left |= group
        right -= group
        answer.append((left, right))
    return tuple(answer)


def stack(option, exterior, hosts, lines):
    sigma = option["sigma"]
    if set(sigma) != exterior or len(sigma) != len(exterior):
        raise ValueError("sigma no es una permutación de R")
    if "omega" in option and "filas" not in option:
        orders = [option["omega"]] * len(sigma)
    elif "filas" in option and "omega" not in option:
        orders = option["filas"]
    else:
        raise ValueError("se requiere omega o filas, exactamente uno")
    if len(orders) != len(sigma) or any(set(order) != hosts or len(order) != len(hosts)
                                       for order in orders):
        raise ValueError("cada etapa requiere una permutación de los anfitriones")
    active = exterior | hosts
    result = []
    for pivot, order in zip(sigma, orders):
        class_of = {}
        for line in lines:
            if pivot in line:
                cls = line & (active - {pivot})
                if cls:
                    (host,) = cls & hosts
                    if host in class_of:
                        raise ValueError(f"dos clases en {host}")
                    class_of[host] = cls
        if (frozenset.union(*class_of.values()) != active - {pivot}
                or sum(map(len, class_of.values())) != len(active) - 1):
            raise ValueError("la fila no es una partición de la contracción")
        result.append(corners(tuple(class_of[host] for host in order)))
        active.remove(pivot)
    return result


def prove(word, options, timeout_ms, nonnegative, allow_collinear):
    if not options:
        raise ValueError("la lista de pilas está vacía")
    exterior, hosts, lines = geometry(word, allow_collinear)
    weights = {p: z3.Real(p) for p in sorted(exterior | hosts)}
    solver = z3.SolverFor("QF_LRA")
    solver.set(timeout=timeout_ms)
    solver.add(weights["r5"] == 1)
    for a, b in pairwise(sorted(exterior)):
        solver.add(weights[a] >= weights[b])
    for host in sorted(hosts):
        h = weights[host]
        solver.add(h <= 1, h >= 0 if nonnegative else h > 0)

    @cache
    def mass(points):
        return z3.Sum(*(weights[p] for p in sorted(points)))

    @cache
    def le(smaller, larger):
        if smaller <= larger:
            return z3.BoolVal(True)
        return mass(smaller - larger) <= mass(larger - smaller)

    @cache
    def is_empty(box):
        a, b = box
        if nonnegative and (not a & exterior or not b & exterior):
            return z3.Or(mass(a) == 0, mass(b) == 0)
        return z3.BoolVal(False)

    @cache
    def covered_by(box, earlier):
        x, y = box
        return z3.Or(is_empty(box), *(z3.And(le(x, a), le(y, b)) for a, b in earlier))

    for option in options:
        rows = stack(option, exterior, hosts, lines)
        valid = z3.And(*(covered_by(box, above) for above, below in pairwise(rows) for box in below))
        solver.add(z3.Not(valid))
    value = solver.check()
    result = {"patron": word, "construcciones": len(options), "resultado": str(value),
              "anfitriones_no_negativos": nonnegative}
    if value == z3.sat:
        model = solver.model()
        result["punto"] = {p: str(model.eval(w)) for p, w in weights.items()}
    elif value == z3.unknown:
        result["motivo"] = solver.reason_unknown()
    return result


def load_certificates(path):
    if path.is_dir():
        return {entry.stem: load_entry(entry) for entry in sorted(path.glob("*.json"))}
    contents = load_entry(path)
    return {path.stem: contents} if isinstance(contents, list) else contents


def load_entry(path):
    with path.open(encoding="utf-8") as source:
        return json.load(source, object_pairs_hook=no_duplicate_keys)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificados", type=Path)
    parser.add_argument("--faltantes", type=Path)
    parser.add_argument("--subconjunto", action="store_true",
                        help="Admitir un subconjunto de los patrones pendientes.")
    parser.add_argument("--solo-positivos", action="store_true")
    parser.add_argument("--ternas", action="store_true", help="Admitir rectas largas.")
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--tope-total", type=int, default=210)
    args = parser.parse_args()
    if min(args.timeout, args.tope_total) <= 0:
        parser.error("los topes deben ser positivos")
    signal.alarm(args.tope_total)
    certificates = load_certificates(args.certificados)
    if not certificates:
        raise ValueError("el archivo de certificados está vacío")
    if args.faltantes:
        missing = args.faltantes.read_text(encoding="utf-8").splitlines()
        expected = set(missing)
        received = set(certificates)
        if (len(missing) != len(expected) or received - expected
                or (not args.subconjunto and received != expected)):
            raise ValueError("las claves no coinciden con las cámaras faltantes")
    verified = 0
    for word, options in sorted(certificates.items()):
        result = prove(word, options, 1000 * args.timeout, not args.solo_positivos, args.ternas)
        print(json.dumps(result, sort_keys=True), flush=True)
        verified += result["resultado"] == "unsat"
    return 0 if verified == len(certificates) else 1


if __name__ == "__main__":
    raise SystemExit(main())
