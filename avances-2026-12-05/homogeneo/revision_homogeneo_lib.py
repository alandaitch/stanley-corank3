"""Biblioteca propia de la revisión adversarial (no usa código del autor).

Un patrón es una lista de bloques. Cada bloque es una lista de pares (a, b) con a < b.
Los pares de un bloque forman un emparejamiento. Cada bloque es un lugar.
"""
import itertools


def edge_list(k):
    return [(i, j) for i in range(k) for j in range(i + 1, k)]


def enum_patterns(k):
    """Todas las particiones de los pares de k puntos en emparejamientos (etiquetadas).
    Rinde listas de bloques; cada bloque es una lista de índices de pares."""
    E = edge_list(k)
    m = len(E)
    blocks = []

    def rec(e):
        if e == m:
            yield [list(b[1]) for b in blocks]
            return
        a, b = E[e]
        vm = (1 << a) | (1 << b)
        for blk in blocks:
            if blk[0] & vm == 0:
                blk[0] |= vm
                blk[1].append(e)
                yield from rec(e + 1)
                blk[1].pop()
                blk[0] ^= vm
        blocks.append([vm, [e]])
        yield from rec(e + 1)
        blocks.pop()

    yield from rec(0)


def to_pairs(pattern_idx, k):
    E = edge_list(k)
    return [[E[e] for e in blk] for blk in pattern_idx]


def stage_sets(blocks_pairs, sigma):
    """S(u) por lugar: etapa (1..k-1) del primer punto de cada par del lugar."""
    pos = {p: i for i, p in enumerate(sigma)}
    return [sorted(min(pos[a], pos[b]) + 1 for (a, b) in bl) for bl in blocks_pairs]


def T_sets(blocks_pairs, sigma):
    k = len(sigma)
    pos = {p: i for i, p in enumerate(sigma)}
    T = {s: set() for s in range(1, k + 1)}
    for u, bl in enumerate(blocks_pairs):
        for (a, b) in bl:
            s = min(pos[a], pos[b]) + 1
            assert u not in T[s], "dos fichas de una etapa en un lugar"
            T[s].add(u)
    return T


def check_E1_def(blocks_pairs, sigma, omega):
    """(E1) por la definición: restas de cardinales sobre segmentos iniciales de omega."""
    k = len(sigma)
    m = len(blocks_pairs)
    if sorted(omega) != list(range(m)):
        return False
    T = T_sets(blocks_pairs, sigma)
    for s in range(1, k + 1):
        if len(T[s]) != k - s:
            return False
    for j in range(m + 1):
        P = set(omega[:j])
        for s in range(1, k):
            d = len(T[s] & P) - len(T[s + 1] & P)
            if d not in (0, 1):
                return False
    return True


def find_omega(S, k):
    """Busca un orden de los lugares con (E1). S[u] = lista de etapas de u.
    Mantiene cnt[s] = |T_s ∩ A| y exige 0 <= cnt[s]-cnt[s+1] <= 1 en cada prefijo."""
    m = len(S)
    full = (1 << m) - 1
    failed = set()
    cnt = [0] * (k + 2)
    order = []

    def dfs(mask):
        if mask == full:
            return True
        if mask in failed:
            return False
        for u in range(m):
            if (mask >> u) & 1:
                continue
            for s in S[u]:
                cnt[s] += 1
            ok = True
            for s in range(1, k):
                d = cnt[s] - cnt[s + 1]
                if d < 0 or d > 1:
                    ok = False
                    break
            if ok:
                order.append(u)
                if dfs(mask | (1 << u)):
                    return True
                order.pop()
            for s in S[u]:
                cnt[s] -= 1
        failed.add(mask)
        return False

    if dfs(0):
        return list(order)
    return None


def find_sigma(blocks_pairs, k, first=None, perms=None):
    """Devuelve (sigma, omega, intentos) o (None, None, intentos)."""
    tries = 0
    if perms is not None:
        it = perms
    elif first is not None:
        rest = [x for x in range(k) if x != first]
        it = ((first,) + q for q in itertools.permutations(rest))
    else:
        it = itertools.permutations(range(k))
    for sigma in it:
        tries += 1
        S = stage_sets(blocks_pairs, sigma)
        om = find_omega(S, k)
        if om is not None:
            return list(sigma), om, tries
    return None, None, tries
