"""Comparación de elección de rayos con recubrimiento exacto de triángulos unitarios."""

from itertools import combinations, product


def triples(n, floor=0):
    for i in range(floor, n - 2 * floor + 1):
        for j in range(floor, n - i - floor + 1):
            yield (i, j, n - i - j)


def pieces(n, sites):
    # Los triángulos elementales se deciden por su baricentro multiplicado por tres.
    cells = [tuple(3 * x + t for x in v)
             for t in (1, 2) for v in triples(n - t)]
    assert len(cells) == n * n
    for size in range(1, n + 1):
        for base in triples(n - size):
            for cuts in product(range(size), repeat=3):
                if sum(cuts) - min(cuts) > size:
                    continue
                top = tuple(a + size - c for a, c in zip(base, cuts))
                mask = sum(1 << j for j, cell in enumerate(cells)
                           if all(3*a < v < 3*b for a, v, b in zip(base, cell, top)))
                assert mask.bit_count() == size ** 2 - sum(c*c for c in cuts)
                yes = no = 0
                for j, v in enumerate(sites):
                    if not all(a <= x <= b for a, x, b in zip(base, v, top)):
                        continue
                    bot = sum(a == x for a, x in zip(base, v))
                    up = sum(b == x for b, x in zip(top, v))
                    if bot + up >= 2:
                        yes |= 1 << j
                    elif bot == 0:
                        no |= 1 << j
                yield mask, yes, no


def cover(n, accepted, collection):
    # Cubrir cada triángulo y dar al menos una esquina a cada sitio pedido.
    candidates = [[] for _ in range(n*n)]
    for mask, yes, no in collection:
        if yes & ~accepted or no & accepted:
            continue
        # Elegir siempre primera celda no cubierta.
        candidates[(mask & -mask).bit_length() - 1].append((mask, yes))
    dead = set()

    def path(todo, missing):
        if not todo:
            return not missing
        if (todo, missing) in dead:
            return False
        first = (todo & -todo).bit_length() - 1
        for mask, yes in candidates[first]:
            if mask & todo == mask and path(todo ^ mask, missing & ~yes):
                return True
        dead.add((todo, missing))
        return False

    return path((1 << (n*n)) - 1, accepted)


def ray_solution(points):
    # Cada segmento se caracteriza por el conjunto de puntos enteros internos.
    rays = []
    for v in points:
        for i in range(3):
            for j in range(3):
                if j == i:
                    continue
                through = set()
                current = list(v)
                while current[i] > 1:
                    current[i] -= 1
                    current[j] += 1
                    if tuple(current) in points:
                        break
                    through.add(tuple(current))
                rays.append((3-i-j, through))
    forbids = [0] * len(rays)
    for a, (axis, through) in enumerate(rays):
        if not through:
            continue
        for b in range(a):
            if rays[b][0] != axis and not through.isdisjoint(rays[b][1]):
                forbids[a] |= 1 << b
                forbids[b] |= 1 << a

    def feasible(first, used):
        if first == len(rays):
            return True
        a, b = first, first + 1
        if forbids[b] == 0:
            return feasible(first+2, used)
        return ((not (forbids[a] & used) and feasible(first+2, used | (1 << a)))
                or (not (forbids[b] & used) and feasible(first+2, used | (1 << b))))

    return feasible(0, 0)


def intervals(n, points, filters, indices):
    # vertices(i,t) ordenados por extremo izquierdo.
    # En orden inverso asignar derecha salvo forzamiento a la izquierda.
    active = []
    feasible = True
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        groups = {}
        for v in points:
            candidates = [w for w in points if w != v and w[j] >= v[j] and w[k] >= v[k]]
            t = max((w[i] for w in candidates), default=0)
            left = right = t == 0
            for w in candidates:
                if w[i] == t:
                    left |= w[j] == v[j]
                    right |= w[k] == v[k]
            if not (left or right):
                return False, False
            groups.setdefault(t, []).append((v[j], n-v[k]-t, left, right, v))
        for t, group in groups.items():
            forced = []
            # Permitimos comparar también los intervalos no saturados.
            for l, r, left, right, v in sorted(group, reverse=True):
                if any(l < a < r < b for a, b in forced):
                    right = False
                if not right:
                    if not left:
                        feasible = False
                        break
                    forced.append((l, r))
                end = list(v)
                end[i], end[j] = t, (r if right else l)
                end[k] = n - end[i] - end[j]
                if t > 0:
                    assert tuple(end) in points
                active.append((v, tuple(end), i, j if right else k))
    if not feasible:
        return True, False
    edges = [0] * len(indices)
    interior = {}
    for v, w, i, j in active:
        if w in points:
            edges[indices[v]] |= 1 << indices[w]
            edges[indices[w]] |= 1 << indices[v]
        u = list(v)
        while u[i] > w[i]+1:
            u[i] -= 1
            u[j] += 1
            assert tuple(u) not in points
            assert interior.setdefault(tuple(u), i+j) == i+j
    assert filters(edges)
    return True, True


def run(n):
    sites = list(triples(n, 1))
    collection = sorted(pieces(n, sites), key=lambda v: -v[0].bit_count())
    edges = [sum(1 << i for i, w in enumerate(sites)
                 if any(a == b for a, b in zip(v, w))) for v in sites]
    cuts = {sum(1 << i for i, w in enumerate(sites)
                if all(a <= b for a, b in zip(v, w)))
            for m in range(3, n+1) for v in triples(m, 1)}

    def check_filters(mask, edges=edges):
        for cut in cuts:
            subset = mask & cut
            seen = todo = subset & -subset
            while todo:
                a = todo & -todo
                todo ^= a
                nxt = edges[a.bit_length()-1] & subset & ~seen
                todo |= nxt
                seen |= nxt
            if seen != subset:
                return False
        return True

    indices = {v:i for i,v in enumerate(sites)}
    only_filters = 0
    checks = 0
    counts = [0] * (len(sites) + 1)
    for mask in range(1 << len(sites)):
        points = {v for i, v in enumerate(sites) if mask & (1 << i)}
        test = ray_solution(points)
        assert test == cover(n, mask, collection), (points, test)
        passes = check_filters(mask)
        assert intervals(n, points, lambda E: check_filters(mask, E), indices) == (passes, test)
        assert passes or not test
        only_filters += int(passes and not test)
        if points == {(1,3,2), (2,1,3), (2,3,1), (3,1,2)}:
            assert passes and not test
        if passes and (n <= 5 or not test):
            choices = []
            for v in points:
                for i in range(3):
                    near = [w for w in points if w[i] < v[i] and
                            any(a == b for a,b in zip(v,w))]
                    if near:
                        t = max(w[i] for w in near)
                        choices.append([(indices[v], indices[w])
                                        for w in near if w[i] == t])
            sets = product(*choices) if n <= 5 else ((item[0] for item in choices),)
            for selected in sets:
                alt = [0]*len(sites)
                for a,b in selected:
                    alt[a] |= 1 << b
                    alt[b] |= 1 << a
                assert check_filters(mask, alt)
                checks += 1
        if len(points) == 2:
            v, w = points
            assert test == any(a == b for a, b in zip(v, w))
        counts[len(points)] += int(test)
    print(n, len(collection), 1 << len(sites), sum(counts), counts, only_filters, checks, flush=True)


if __name__ == "__main__":
    print("n, piezas, conjuntos, admisibles, admisibles por cardinalidad, solo filtros, controles de mínimos")
    for n in range(3, 8):
        run(n)
    for n in (8, 13, 18, 25):
        sites = list(triples(n, 1))
        yes = 0
        for v, w in combinations(sites, 2):
            test = ray_solution({v, w})
            assert test == any(a == b for a, b in zip(v, w))
            yes += int(test)
        print(n, "pares", len(sites)*(len(sites)-1)//2, "admisibles", yes)

    for a,b in ((2,1),(3,1),(3,2),(4,2)):
        n = 2*a+b
        sites = list(triples(n, 1))
        mask = sum(1<<i for i,v in enumerate(sites) if sorted(v)==[b,a,a])
        collection = sorted(pieces(n, sites), key=lambda v: -v[0].bit_count())
        forbidden = sum(1<<j for j,v in enumerate(
            [(t, u) for t in (1,2) for u in triples(n-t)])
            if max(v[1]) < a)
        assert cover(n,mask,collection)
        assert not cover(n,mask,[row for row in collection if row[0]!=forbidden])
        print("invertida obligatoria", a,b)
