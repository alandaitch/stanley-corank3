"""Reconstruye y verifica certificados de una pila de un eje.

Autor: Codex (OpenAI). Ningún humano revisó este código.
Los certificados L5 aportan los datos de incidencia y las etiquetas de cámara.
No se importa código de búsqueda ni fórmulas de región de otro verificador.
"""
import argparse
from collections import Counter
from functools import cache
import gzip
from itertools import combinations, permutations
import json
from pathlib import Path
import signal
import time

import z3


LONG_LINES = {
    "gp5": (), "c3a": ((0, 1, 2),), "c3b": ((0, 1, 2), (0, 3, 4)),
    "c4": ((0, 1, 2, 3),),
}
LIMIT = {"gp5": 2, "c3a": 3, "c3b": 2, "c4": 1}
BOUND_NAME = ("primero", "segundo", "tercero", "cuarto")
FIXED_FAMILIES = {"OM", "IR", "LF"}
FIRST_LAST = {("sigma", "primero"), ("sigma", "ultimo")}


def read_gzip(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        return json.load(source)


def packet(path, field):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            record = json.loads(line)
            if field in record:
                yield record["archivo"], record[field]


def get_key(certificate):
    return certificate.get("tipo", "gp5"), certificate["ci"], certificate["orden"]


def r_lines(kind):
    long = LONG_LINES[kind]
    return set(long) | {
        pair for pair in combinations(range(5), 2)
        if not any(set(pair) <= set(line) for line in long)
    }


class Geometry:
    def __init__(self, kind, host_lines, free_count):
        self.r = frozenset(f"r{i}" for i in range(5))
        self.hosts = frozenset(f"u{i}" for i in range(len(host_lines)))
        self.l = self.hosts | frozenset(f"f{i}" for i in range(free_count))
        self.points = self.r | self.l
        long_lines = [self.l]
        self.virtual = {}
        secants = r_lines(kind)
        used = set()
        for i, group in enumerate(host_lines):
            rays = [tuple(line) for line in group]
            if not 1 <= len(rays) <= 2 or len(set().union(*map(set, rays))) != sum(map(len, rays)):
                raise ValueError(f"Rayos incompatibles en u{i}: {group}")
            for line in rays:
                if line not in secants or line in used:
                    raise ValueError(f"Recta repetida o inválida: {line}")
                used.add(line)
                long_lines.append(frozenset([f"u{i}"] + [f"r{j}" for j in line]))
        for line in secants - used:
            long_lines.append(frozenset(f"r{i}" for i in line))
        for line in secants:
            names = tuple(f"r{i}" for i in line)
            for pair in combinations(names, 2):
                self.virtual[frozenset(pair)] = str(("v",) + names)
        self.dependent = {
            frozenset(three) for line in long_lines for three in combinations(line, 3)
        }
        if len(self.l) < 2:
            raise ValueError("La recta L de base tiene menos de dos puntos")

    def rank_three(self, points):
        return any(frozenset(triple) not in self.dependent
                   for triple in combinations(sorted(points), 3))

    def classes(self, center, points):
        # En la contracción por center, p y q son paralelos si
        # la terna de los tres puntos es dependiente.
        pending = set(points) - {center}
        classes = []
        while pending:
            anchor = min(pending)
            parallel = {point for point in pending - {anchor}
                        if frozenset((center, anchor, point)) in self.dependent}
            group = frozenset(parallel | {anchor})
            classes.append(group)
            pending.difference_update(group)
        return frozenset(classes)

    def place(self, center, group):
        on_l = group & self.l
        if on_l:
            (place,) = on_l
            return place
        return self.virtual[frozenset((center, min(group)))]

    def rows(self, construction, rules, extensible, allow_interior=False):
        family = construction["familia"]
        insertion = construction.get("regla_L")
        if insertion is not None and (insertion != "todos" or family not in FIXED_FAMILIES):
            raise ValueError(f"Regla para los huecos de L desconocida: {insertion}")
        if family in FIXED_FAMILIES:
            if "orden_completo" in construction:
                sequence = tuple(construction["orden_completo"])
            elif family == "OM":
                sequence = tuple(construction["sigma"])
            elif family == "LF":
                sequence = tuple(construction["P"] + construction["sigma"])
            else:
                raise ValueError("Falta orden_completo de IR")
            omega = construction["omega"]
            order_at_r = {place: place_order for place_order, place in enumerate(omega)}
            if len(order_at_r) != len(omega) or set(sequence) & self.r != self.r:
                raise ValueError("Orden de lugares repetido u orden de R incompleto")
        elif family in {"P1", "G1"}:
            sequence = tuple(construction["orden"])
            explicit = construction["filas_en_muestra"]
            if len(explicit) != len(sequence):
                raise ValueError("Cantidad de filas explícitas incorrecta")
            alternatives = construction.get("opciones")
            if alternatives is not None and (family != "G1" or len(alternatives) != len(sequence)):
                raise ValueError("Opciones de filas incompatibles con la familia o el orden")
        else:
            raise ValueError(f"Familia desconocida: {family}")
        if not sequence or len(set(sequence)) != len(sequence) or set(sequence) - self.points:
            raise ValueError(f"Orden de borrado inválido: {sequence}")
        if family in {"OM", "P1"} and not set(sequence) <= self.r:
            raise ValueError(f"{family} borra un punto de L")
        rank_r = {point: index for index, point in enumerate(sequence) if point in self.r}
        active = set(self.points)
        stages = []
        for index, center in enumerate(sequence):
            if not self.rank_three(active):
                if family in FIXED_FAMILIES:
                    break
                raise ValueError("La pila explícita continúa después de bajar de rango")
            classes = self.classes(center, active)
            if len(classes) < 2:
                raise ValueError("Menos de dos clases en una etapa de rango 3")
            if family not in FIXED_FAMILIES:
                raw_rows = alternatives[index] if alternatives is not None else (explicit[index],)
                options = tuple(dict.fromkeys(self.checked_row(row, classes, center) for row in raw_rows))
                sample_row = self.checked_row(explicit[index], classes, center)
                if sample_row not in options:
                    raise ValueError(f"La fila de muestra falta en las opciones de {center}")
            elif center in self.r:
                options = (tuple(sorted(classes, key=lambda c: order_at_r[self.place(center, c)])),)
            else:
                rays = tuple(sorted((c for c in classes if c <= self.r),
                                    key=lambda c: min(rank_r[p] for p in c)))
                line = tuple(classes - set(rays))
                if insertion == "todos" and line:
                    options = tuple(rays[:i] + line + rays[i:] for i in range(len(rays) + 1))
                else:
                    options = tuple(dict.fromkeys(
                        [line + rays if loc == "primero" else rays + line for _, loc in rules]
                    ))
            stages.append(options)
            active.remove(center)
        if not stages or len(active) < 2 or self.rank_three(active):
            raise ValueError("La pila no termina en rango 2")
        if "orden" in construction and tuple(construction["orden"]) != sequence[:len(stages)]:
            raise ValueError("El orden registrado difiere del prefijo de rango 3")
        if extensible:
            if all(p in self.r for p in sequence[:len(stages)]):
                if not self.l <= active:
                    raise ValueError("No queda L para la extensión R1")
            else:
                if sequence[0] not in self.l:
                    raise ValueError("La pila intercalada no satisface R1 ni F")
                residue = self.l - {sequence[0]}
                # El lote de §9.2 exige el extremo del lema F. Los patrones
                # con ceros también admiten la extensión más general E2.
                if not allow_interior and any(residue not in (row[0], row[-1]) for row in stages[0]):
                    raise ValueError("La clase de L es interior en la primera etapa")
        return tuple(stages)

    @staticmethod
    def checked_row(raw_row, classes, center):
        row = tuple(frozenset(group) for group in raw_row)
        if frozenset(row) != classes or len(row) != len(classes):
            raise ValueError(f"Clases inválidas en {center}: {row}")
        if any(len(group) != len(set(group)) for group in raw_row):
            raise ValueError(f"Punto repetido en una clase de {center}")
        return row


@cache
def corners(row):
    """Lados de las cajas con origen común que forman una escalera."""
    left = frozenset()
    right = frozenset.union(*row)
    boxes = []
    for group in row[:-1]:
        left |= group
        right -= group
        boxes.append((left, right))
    return tuple(boxes)


def uncovered_solver(geometry, order, restriction, timeout_ms, zero_hosts):
    points = tuple(sorted(geometry.points))
    weights = {p: z3.Real(p) for p in points}
    solver = z3.SolverFor("QF_LRA")
    solver.set(timeout=timeout_ms)
    positive = geometry.points - geometry.hosts if zero_hosts else geometry.points
    solver.add(*(weights[p] >= int(p in positive) for p in points))
    if order == "libre":
        # El (i+1)-ésimo mayor es <= u si al menos k-i pesos son <= u.
        solver.add(z3.Or(*(
            z3.And(*(weights[h] >= weights[p] for p in lower))
            for h in sorted(geometry.hosts)
            for lower in combinations(sorted(geometry.r), len(geometry.r) - restriction)
        )))
    else:
        descending = tuple(f"r{i}" for i in order)
        if frozenset(descending) != geometry.r or len(descending) != len(geometry.r):
            raise ValueError(f"Cámara inválida: {order}")
        solver.add(*(weights[a] >= weights[b] for a, b in zip(descending, descending[1:])))
        solver.add(z3.Or(*(weights[h] >= weights[descending[restriction]] for h in sorted(geometry.hosts))))

    @cache
    def loses(smaller, larger):
        # (0,0) es el origen común de las cajas. La caja menor sobresale
        # por este lado exactamente cuando su longitud supera a la otra.
        plus = smaller - larger
        minus = larger - smaller
        if not plus:
            return z3.BoolVal(False)
        if not minus and (plus & positive):
            return z3.BoolVal(True)
        return z3.Sum(*(weights[p] for p in sorted(plus))) > z3.Sum(*(weights[p] for p in sorted(minus)))

    @cache
    def protrudes(earlier, later):
        return z3.simplify(z3.Or(*(
            z3.And(*(z3.Or(loses(later_x, earlier_x), loses(later_y, earlier_y))
                     for earlier_x, earlier_y in corners(earlier)))
            for later_x, later_y in corners(later)
        )))

    def add(stages):
        # Un vértice sin caja anterior lo separa de esa escalera.
        # Recorremos el grafo de filas al revés, propagando los finales
        # imposibles para evitar expandir todas las rutas.
        blocked = [(row, z3.BoolVal(False)) for row in stages[-1]]
        for options in reversed(stages[:-1]):
            blocked = [(row, z3.simplify(z3.And(*(
                z3.Or(protrudes(row, following), dead) for following, dead in blocked
            )))) for row in options]
        solver.add(z3.And(*(dead for _, dead in blocked)))

    return solver, weights, add


def numeric_route(stages, weights):
    """Control de las muestras guardadas con lados de cajas numéricos."""
    reachable = stages[0]
    for options in stages[1:]:
        next_rows = []
        for option in options:
            later = [tuple(sum(weights[p] for p in side) for side in box)
                     for box in corners(option)]
            for row in reachable:
                earlier = [tuple(sum(weights[p] for p in side) for side in box)
                           for box in corners(row)]
                if all(any(x <= xx and y <= yy for xx, yy in earlier) for x, y in later):
                    next_rows.append(option)
                    break
        reachable = next_rows
    return bool(reachable)


def audit(certificate, geometry, limit_index, timeout_ms, extensible, solve=True,
          chambers=()):
    kind, ci, order = get_key(certificate)
    restriction = BOUND_NAME[limit_index]
    if certificate.get("restriccion") != restriction:
        raise ValueError(f"Dominio de {kind} {ci} {order} distinto de {restriction}")
    rules = tuple(map(tuple, certificate.get("regla", ())))
    if set(rules) != FIRST_LAST or len(rules) != 2:
        raise ValueError(f"Regla desconocida: {rules}")
    if extensible and certificate.get("extensible") is not True:
        raise ValueError(f"Certificado sin marca de extensible: {get_key(certificate)}")

    corners.cache_clear()
    zero_hosts = certificate.get("pesos_cero", False) is True
    solver, weights, add = uncovered_solver(geometry, order, limit_index, timeout_ms, zero_hosts)
    families = Counter()
    sample_results = Counter()
    unit_seed_failures = 0
    explicit_count = 0
    started = time.monotonic()
    for construction in certificate["construcciones"]:
        try:
            stages = geometry.rows(construction, rules, extensible, allow_interior=zero_hosts)
        except (ValueError, KeyError) as error:
            raise ValueError(f"{kind} {ci} {order}, construcción {families.total() + 1}: {error}") from error
        families[construction["familia"]] += 1
        explicit_count += product_count(stages)
        sample = construction.get("muestra")
        if sample is not None:
            if set(sample) != geometry.points or any(
                type(w) is not int or w < int(not (zero_hosts and p in geometry.hosts))
                for p, w in sample.items()
            ):
                raise ValueError(f"Muestra con pesos inválidos: {sample}")
            valid_sample = numeric_route(stages, sample)
            sample_results["valida" if valid_sample else "fallida"] += 1
            if (not valid_sample and zero_hosts and construction["familia"] == "OM"
                    and set(sample.values()) == {1}):
                unit_seed_failures += 1
        if solve:
            add(stages)
    chamber_results = {}
    failures = []
    point = None
    reason = None
    if chambers and solve:
        for chamber in chambers:
            descending = tuple(f"r{i}" for i in chamber)
            hypotheses = [weights[a] >= weights[b] for a, b in zip(descending, descending[1:])]
            answer = solver.check(*hypotheses)
            chamber_results[chamber] = str(answer)
            if answer == z3.sat:
                model = solver.model()
                point = {p: str(model.eval(w)) for p, w in weights.items()}
                failures.append(answer)
            elif answer == z3.unknown:
                reason = solver.reason_unknown()
                failures.append(answer)
        answer = z3.sat if z3.sat in failures else z3.unknown if failures else z3.unsat
    else:
        answer = solver.check() if solve else None
        if answer == z3.sat:
            model = solver.model()
            point = {p: str(model.eval(w)) for p, w in weights.items()}
        elif answer == z3.unknown:
            reason = solver.reason_unknown()
    result = {
        "tipo": kind, "ci": ci, "orden": order, "restriccion": restriction,
        "z3": str(answer), "extensible": extensible, "pesos_cero": zero_hosts, "familias": dict(families),
        "construcciones": families.total(), "pilas": explicit_count,
        "muestras": dict(sample_results), "seg": round(time.monotonic() - started, 2),
    }
    if zero_hosts:
        result["muestras_unitarias_OM_fallidas"] = unit_seed_failures
    if answer == z3.sat:
        result["punto"] = point
    elif answer == z3.unknown:
        result["motivo"] = reason
    if chamber_results:
        result["camaras"] = chamber_results
    return result


def product_count(stages):
    count = 1
    for options in stages:
        count *= len(options)
    return count


def config_key(positions):
    # Conserva la numeración de u0, u1, … y separa fusiones y anfitriones propios.
    fused = tuple(tuple(map(tuple, group)) for group in positions if len(group) == 2)
    single = tuple(tuple(group[0]) for group in positions if len(group) == 1)
    return len(positions), len(fused), fused, single


def l5_inventory(repo):
    source = repo / "avances-2026-12-05" / "cubrimiento"
    catalog = {}
    reference = {}
    for kind, name in (("gp5", "gp5"), ("c3a", "c3a"), ("c3b", "c3b"), ("c4", "otros")):
        batch = []
        for filename, cert in packet(source / f"certs_{name}.jsonl.gz", "datos"):
            if cert.get("tipo", kind) != kind:
                continue
            key = config_key(cert["pos"])
            if key[2:] != tupleize(cert["conf"]):
                raise ValueError(f"Numeración de anfitriones imprevista: {filename}")
            batch.append((key, filename, cert))
        indices = {key: i for i, key in enumerate(sorted({item[0] for item in batch}))}
        for key, filename, cert in batch:
            if kind == "gp5":
                ci = indices[key]
            else:
                ci = cert["ci"]
            # En gp5 los dos barridos numeran por separado; el índice de
            # la segunda ronda se toma ordenando la unión por incidencias.
            if ci != indices[key]:
                raise ValueError(f"Discrepancia en índice de configuración: {filename} (calculado {indices[key]})")
            config = (kind, ci)
            data = (cert["pos"], cert["nfree"])
            if config in catalog and catalog[config] != data:
                raise ValueError(f"Incidencias incompatibles: {config}")
            catalog[config] = data
            chamber = (kind, ci, cert["orden"])
            if chamber in reference:
                raise ValueError(f"Cámara duplicada en L5: {chamber}")
            reference[chamber] = {"D": any(c["familia"] == "D" for c in cert["construcciones"]),
                                  "archivo": filename}
    return catalog, reference


def tupleize(value):
    return tuple(map(tupleize, value)) if isinstance(value, list) else value


def all_host_partitions(remaining):
    """El primer secante se deja libre o se coloca en una clase anfitriona."""
    if not remaining:
        yield ()
        return
    first, *others = remaining
    for tail in all_host_partitions(others):
        yield tail
        yield ((first,),) + tail
    for index, second in enumerate(others):
        if set(first).isdisjoint(second):
            for tail in all_host_partitions(others[:index] + others[index + 1:]):
                yield ((first, second),) + tail


def permute_host_groups(groups, permutation):
    return tuple(sorted((tuple(sorted(
        tuple(sorted(permutation[p] for p in line)) for line in group
    )) for group in groups), key=lambda group: (-len(group), group)))


def relabelings(kind):
    secants = r_lines(kind)
    return tuple(permutation for permutation in permutations(range(5)) if {
        tuple(sorted(permutation[p] for p in line)) for line in secants
    } == secants)


def chamber_representatives(kind, positions):
    normalized = permute_host_groups(positions, tuple(range(5)))
    stabilizer = [change for change in relabelings(kind)
                  if permute_host_groups(positions, change) == normalized]
    return tuple("".join(map(str, order)) for order in permutations(range(5))
                 if order == min(tuple(change[p] for p in order) for change in stabilizer))


def geometric_inventory(catalog, reference):
    known = {kind: set() for kind in LONG_LINES}
    all_orders = tuple(permutations(range(5)))
    for kind in known:
        secants = r_lines(kind)
        group = relabelings(kind)
        identity = tuple(range(5))
        seen = set()
        positions = []
        for generated in all_host_partitions(sorted(secants)):
            normalized = permute_host_groups(generated, identity)
            if normalized in seen:
                continue
            orbit = {permute_host_groups(normalized, permutation) for permutation in group}
            seen.update(orbit)
            positions.append(min(orbit, key=config_key))
        for ci, pos in enumerate(sorted(positions, key=config_key)):
            expected_pos, free_count = catalog[kind, ci]
            if tupleize(expected_pos) != pos or free_count != max(0, 2 - len(pos)):
                raise ValueError(f"Geometría de L5 distinta de la enumerada en {kind} {ci}")
            stabilizer = [permutation for permutation in group
                          if permute_host_groups(pos, permutation) == pos]
            for order in all_orders:
                if order == min(tuple(permutation[p] for p in order) for permutation in stabilizer):
                    known[kind].add((kind, ci, "".join(map(str, order))))
    if set.union(*known.values()) != set(reference):
        raise ValueError("El paquete L5 difiere de la enumeración geométrica de cámaras")
    return {kind: {"configuraciones": len({key[1] for key in chambers}),
                   "camaras": len(chambers)} for kind, chambers in known.items()}


def completion_counts(verified, catalog, needs_d):
    """Cuenta cámaras recuperadas borrando anfitriones de patrones completos."""
    result = {}
    kind_keys = {key[0] for key in verified}
    for kind in sorted(kind_keys):
        group = relabelings(kind)
        supported = set()
        for parent_key in (key for key in verified if key[0] == kind):
            parent = tupleize(catalog[parent_key[:2]][0])
            for size in range(len(parent) + 1):
                for pattern in combinations(parent, size):
                    supported.add(min(permute_host_groups(pattern, change) for change in group))
        matches = {
            (t, ci) for (t, ci), (pattern, _) in catalog.items() if t == kind and
            min(permute_host_groups(pattern, change) for change in group) in supported
        }
        result[kind] = {"configuraciones": len(matches),
                        "camaras_D": sum(key[:2] in matches for key in needs_d),
                        "total_D": sum(key[0] == kind for key in needs_d)}
    return result


def read_dir(directory, override=None):
    result = {}
    for path in sorted(directory.glob("*.json.gz")):
        cert = read_gzip(path)
        key = get_key(cert)
        if key in result:
            raise ValueError(f"Cámara duplicada en {directory}: {key}")
        result[key] = cert
    if override is not None:
        result.update(read_dir(override))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seccion", choices=("9.1", "9.2", "9.3", "archivo"))
    parser.add_argument("archivos", nargs="*", type=Path)
    parser.add_argument("--repo", default=Path(__file__).resolve().parents[2], type=Path)
    parser.add_argument("--timeout", default=180, type=int, help="Tope por consulta z3, en segundos.")
    parser.add_argument("--tope-total", default=1500, type=int, help="Tope total de reloj, en segundos.")
    parser.add_argument("--extensible", action="store_true", help="Exigir extensión en modo archivo.")
    parser.add_argument("--solo-inventario", action="store_true")
    parser.add_argument("--enumerar-geometria", action="store_true")
    parser.add_argument("--diagnostico", action="store_true",
                        help="Permitir sat como resultado válido para diagnosticar un parcial.")
    parser.add_argument("--por-camaras", action="store_true",
                        help="Descomponer un certificado global por las órbitas de su patrón.")
    parser.add_argument("--despues", nargs=3, metavar=("TIPO", "CI", "ORDEN"),
                        help="Procesar solamente las cámaras posteriores a esta clave.")
    args = parser.parse_args()
    if min(args.timeout, args.tope_total) <= 0:
        parser.error("Los topes de tiempo deben ser positivos")
    signal.alarm(args.tope_total)
    source = args.repo / "avances-2026-12-05" / "un-eje"
    catalog, reference = l5_inventory(args.repo)
    needs_d = {key for key, record in reference.items() if record["D"]}
    gp5 = {key for key in needs_d if key[0] == "gp5"}
    listed_gp5 = json.loads((source / "camaras_3ejes.json").read_text(encoding="utf-8"))
    if len(listed_gp5) != len(gp5) or {("gp5", *key) for key in listed_gp5} != gp5:
        raise ValueError("La lista de gp5 difiere de las cámaras de L5 con familia D")
    if args.enumerar_geometria:
        print(json.dumps({"enumeracion": geometric_inventory(catalog, reference)}), flush=True)
    ext_expected = {key for key in gp5 if key[1] != 175} | {("gp5", 175, "40123")}
    long_expected = {("gp5", 157, "23401"), ("gp5", 157, "24301"), ("gp5", 175, "01234")}
    if args.seccion == "9.1":
        certs = {get_key(cert): cert for path in sorted((source / "largo").glob("c*.json.gz"))
                 if (cert := read_gzip(path))["estado"] == "unsat"}
        expected, extensible = long_expected, False
    elif args.seccion == "9.2":
        first = read_dir(source / "certs_gp5_ext")
        second = read_dir(source / "certs_gp5_ext2")
        if set(first) != ext_expected or set(second) != {
            key for key, cert in first.items() if cert["estado"] != "unsat"
        }:
            raise ValueError("Las pasadas extensibles no coinciden con el inventario")
        print(json.dumps({"pasada1": dict(Counter(c["estado"] for c in first.values())),
                          "pasada2": dict(Counter(c["estado"] for c in second.values()))}), flush=True)
        certs = first | second
        expected, extensible = ext_expected, True
    elif args.seccion == "9.3":
        listed = json.loads((source / "camaras_ternas.json").read_text(encoding="utf-8"))
        expected_order = {tuple(key): restriction for *key, restriction in listed}
        relevant = needs_d - gp5
        if len(listed) != len(expected_order) or set(expected_order) != relevant:
            raise ValueError("La lista de ternas difiere de las cámaras de L5 con familia D")
        if any(restriction != BOUND_NAME[LIMIT[key[0]]] for key, restriction in expected_order.items()):
            raise ValueError("Restricción holgada incorrecta en la lista de ternas")
        available = read_dir(source / "certs_ternas", source / "certs_c3a")
        if set(available) - relevant:
            raise ValueError("Certificado para cámara fuera de la lista de ternas")
        print(json.dumps({"universo_ternas": dict(Counter(key[0] for key in relevant)),
                          "archivos_actuales": sorted([kind, state, n] for (kind, state), n in
                            Counter((k[0], c["estado"]) for k, c in available.items()).items())}), flush=True)
        certs = {key: value for key, value in available.items() if value["estado"] == "unsat"}
        expected, extensible = set(certs), True
    else:
        certs = {}
        for path in args.archivos:
            cert = read_gzip(path)
            key = get_key(cert)
            if key in certs:
                raise ValueError(f"Cámara duplicada: {key}")
            certs[key] = cert
        if not certs:
            parser.error("Pasá al menos un archivo de certificado")
        expected, extensible = set(certs), args.extensible
    if set(certs) != expected or (args.seccion != "archivo" and expected - needs_d):
        raise ValueError("Diferencia entre el inventario y los certificados recibidos")
    if args.despues:
        kind, ci, order = args.despues
        last = (kind, int(ci), order)
        if last not in certs:
            raise ValueError(f"Cámara de reanudación ausente: {last}")
        certs = {key: cert for key, cert in certs.items() if key > last}
    print(json.dumps({"seccion": args.seccion, "z3_version": z3.get_version_string(),
                      "camaras_L5": dict(Counter(key[0] for key in reference)),
                      "D_gp5": len(gp5), "camaras_a_verificar": len(certs)}), flush=True)
    results = Counter()
    totals = Counter()
    verified_completions = set()
    for key in sorted(certs):
        cert = certs[key]
        if cert.get("pesos_cero", False) is True:
            if args.seccion != "archivo" or cert.get("k") != 5:
                raise ValueError("Peso cero solo se admite en certificados de cinco puntos del modo archivo")
            if tupleize(cert["largas"]) != LONG_LINES[key[0]]:
                raise ValueError("Las rectas largas declaradas no coinciden con el tipo")
            expected_positions, _ = catalog[key[:2]]
            if config_key(cert["pos"]) != config_key(expected_positions) or len({
                tuple(line) for group in cert["pos"] for line in group
            }) != len(r_lines(key[0])):
                raise ValueError("El certificado con ceros requiere el patrón completo de la configuración")
            geometry = Geometry(key[0], cert["pos"], cert["nfree"])
        else:
            geometry = Geometry(key[0], *catalog[key[:2]])
        chambers = ()
        if args.por_camaras:
            if key[2] != "libre" or cert.get("pesos_cero", False) is not True:
                raise ValueError("La consulta por cámaras se usa en certificados globales por patrón")
            chambers = chamber_representatives(key[0], cert["pos"])
        result = audit(cert, geometry, LIMIT[key[0]], args.timeout * 1000,
                       extensible or cert.get("pesos_cero", False) is True,
                       solve=not args.solo_inventario, chambers=chambers)
        results[result["z3"]] += 1
        totals.update(result["familias"])
        if result["z3"] == "unsat" and result["pesos_cero"] and key[2] == "libre":
            verified_completions.add(key)
        print(json.dumps(result, sort_keys=True), flush=True)
    if verified_completions:
        print(json.dumps({"patrones_completos": completion_counts(verified_completions, catalog, needs_d)},
                         sort_keys=True), flush=True)
    print(json.dumps({"respuestas": dict(results), "familias": dict(totals),
                      "construcciones": totals.total()}, sort_keys=True), flush=True)
    checked = args.solo_inventario or sum(results.values()) == (
        results["unsat"] + (results["sat"] if args.diagnostico else 0)
    )
    return 0 if checked else 1


if __name__ == "__main__":
    raise SystemExit(main())
