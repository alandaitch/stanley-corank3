"""Algoritmo D (salida descendente): implementacion propia y verificacion.

El enunciado esta en ALGORITMO_D.md, seccion 2. Este codigo no usa el codigo del autor del algoritmo.
Modos:
  completo nmin nmax : todo multiconjunto admisible. Arma la pila. Verifica ideal de orden, pureza y funcion de Hilbert.
                       Compara ademas con la implementacion del autor (agente_prueba/algoD.py).
  k K nmin nmax      : todo multiconjunto admisible con recta mayor K. Chequea (E1), (E2), (E3).
  casos              : espacios reales donde el Algoritmo G falla, planos y disenos. Verificacion completa.
"""
import pickle
import sys
from bisect import bisect_left
from math import comb


def algo_d(K, k, big):
    """Devuelve la lista de cadenas, o None si D no termina bien."""
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return []
    J = max(ms) - 1
    nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    free = list(range(1, k)) + [k] * K          # filas libres, orden ascendente
    chains = []
    p = J
    while p >= 1:
        # paso 2: q = mayor indice con fila ofrecida y necesidad suficiente
        q = 0
        while q < p and q + 1 < len(free) and nu[q + 1] >= free[-2 - q]:
            q += 1
        chain = []
        # paso 3: etiquetas regulares. Salen las q + 1 filas mas largas
        if q >= 1:
            for i in range(1, q + 1):
                lab = free[-1 - i]
                chain.append(lab)
                nu[i] -= lab
            del free[len(free) - (q + 1):]
        # paso 4: salidas de los niveles q+1..p
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0):
                return None
            last = rho
            if rho == 0:
                continue
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, rho)
                if pos == len(free):
                    return None
                del free[pos]
            chain.append(rho)
            nu[i] = 0
        if chain:
            chains.append(chain)
        p = q
    return chains


def gen(n, K):
    """Genera las listas admisibles (Lema 12) sin guardarlas. Incluye la lista vacia."""
    k = n - K
    area = comb(n, 2) - comb(K, 2)
    prefix = []

    def rec(maxsize, left, dc):
        yield prefix
        i = len(prefix)
        for m in range(maxsize, 2, -1):
            c = m * (m - 1) // 2
            if c > left:
                continue
            d = dc + max(0, m - (i + 1))
            if d > k:
                continue
            prefix.append(m)
            yield from rec(m, left - c, d)
            prefix.pop()

    yield from rec(K, area, 0)


def gen_from(n, K, start):
    """Genera las listas admisibles que empiezan con `start` (dos tamanos). Sin guardarlas."""
    k = n - K
    left = comb(n, 2) - comb(K, 2)
    dc = 0
    for i, m in enumerate(start):
        left -= m * (m - 1) // 2
        dc += max(0, m - (i + 1))
    if left < 0 or dc > k:
        return
    prefix = list(start)

    def rec(maxsize, left, dc):
        yield prefix
        i = len(prefix)
        for m in range(maxsize, 2, -1):
            c = m * (m - 1) // 2
            if c > left:
                continue
            d = dc + max(0, m - (i + 1))
            if d > k:
                continue
            prefix.append(m)
            yield from rec(m, left - c, d)
            prefix.pop()

    yield from rec(start[-1], left, dc)


def task_k(args):
    """Una tarea de la corrida paralela: (n, K, comienzo). Devuelve (n, casos, fallas)."""
    from virtual_labels import check_labels
    n, K, start = args
    tot = 0
    fails = []
    if start is None:
        # listas de largo 0 o 1
        k = n - K
        area = comb(n, 2) - comb(K, 2)
        lists = [[]] + [[m] for m in range(K, 2, -1) if comb(m, 2) <= area and m - 1 <= k]
        it = iter(lists)
    else:
        it = gen_from(n, K, start)
    for big in it:
        tot += 1
        ch = algo_d(K, n - K, big)
        if ch is None:
            fails.append(list(big))
        elif big:
            check_labels(n, K, big, ch)
    return n, tot, fails


def full_check(n, K, big, chains):
    """Arma la pila del Teorema 9 y verifica el multicomplejo completo."""
    from virtual_c import rows_from_chains
    from virtual_check import verify_rows, nested_rows
    from virtual_greedy import array_from_chains
    k = n - K
    J = max([m - 2 for m in big if m >= 3], default=0)
    M = [[] for _ in range(k)] if J == 0 else array_from_chains(K, k, chains, J)
    area = comb(n, 2) - comb(K, 2)
    sizes = [K] + list(big) + [2] * (area - sum(comb(m, 2) for m in big))
    rows = rows_from_chains(n, M)
    assert nested_rows(rows), ("no anidada", n, K, big)
    verify_rows(n, sizes, rows)


if __name__ == "__main__":
    from virtual_labels import check_labels
    mode = sys.argv[1]
    if mode == "completo":
        sys.path.insert(0, "agente_prueba")
        from algoD import algoD
        from virtual_enum import candidates
        nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
        for n in range(nmin, nmax + 1):
            tot = bad = 0
            for K in range(3, n):
                cands = candidates(n, K)
                cnt = 0
                for big in gen(n, K):
                    cnt += 1
                assert cnt == len(cands), "los dos enumeradores difieren"
                for big in cands:
                    tot += 1
                    ch = algo_d(K, n - K, big)
                    other = algoD(K, n - K, big)[0]
                    assert ch == other, ("las dos implementaciones difieren", n, K, big)
                    if ch is None:
                        bad += 1
                        print("FALLA", n, K, big, flush=True)
                        continue
                    if big:
                        check_labels(n, K, big, ch)
                    full_check(n, K, big, ch)
            print("n = %d | admisibles: %d | D falla en: %d | pilas verificadas: %d" % (n, tot, bad, tot - bad), flush=True)
    elif mode == "k":
        K, nmin, nmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        for n in range(nmin, nmax + 1):
            tot = bad = 0
            for big in gen(n, K):
                tot += 1
                ch = algo_d(K, n - K, big)
                if ch is None:
                    bad += 1
                    print("FALLA", n, K, list(big), flush=True)
                elif big:
                    check_labels(n, K, big, ch)
            print("K = %d | n = %d | admisibles: %d | D falla en: %d" % (K, n, tot, bad), flush=True)
    elif mode == "kpar":
        # igual que el modo k, en paralelo. Uso: kpar K nmin nmax procesos
        from multiprocessing import Pool
        K, nmin, nmax, procs = (int(x) for x in sys.argv[2:6])
        tasks = []
        for n in range(nmax, nmin - 1, -1):
            tasks.append((n, K, None))
            for m1 in range(K, 2, -1):
                for m2 in range(m1, 2, -1):
                    tasks.append((n, K, (m1, m2)))
        tot = {n: 0 for n in range(nmin, nmax + 1)}
        bad = {n: 0 for n in range(nmin, nmax + 1)}
        pending = {n: 1 + K * (K - 1) // 2 - (K - 2) + (K - 3) for n in tot}
        pending = {n: sum(1 for t in tasks if t[0] == n) for n in tot}
        with Pool(procs) as pool:
            for n, cnt, fails in pool.imap_unordered(task_k, tasks, chunksize=1):
                tot[n] += cnt
                bad[n] += len(fails)
                for big in fails[:5]:
                    print("FALLA", n, K, big, flush=True)
                pending[n] -= 1
                if pending[n] == 0:
                    print("K = %d | n = %d | admisibles: %d | D falla en: %d" % (K, n, tot[n], bad[n]), flush=True)
        print("total K = %d, n = %d..%d: %d multiconjuntos | fallas: %d" % (K, nmin, nmax, sum(tot.values()), sum(bad.values())), flush=True)
    elif mode == "casos":
        cases = []
        data = pickle.load(open("revision/seccion11/fallas_reales.pkl", "rb"))
        seen = set()
        for e in data:
            key = (e[0], tuple(sorted(e[-1], reverse=True)))
            if key in seen:
                continue
            seen.add(key)
            allb = sorted([s for s, c in key[1] for _ in range(c) if s >= 3], reverse=True)
            cases.append(("falla real de G", key[0], allb[0], allb[1:]))
        for q in (2, 3, 4, 5, 7, 8):
            v = q * q + q + 1
            cases.append(("plano proyectivo de orden %d" % q, v, q + 1, [q + 1] * (v - 1)))
            if q >= 3:
                cases.append(("plano afin de orden %d" % q, q * q, q, [q] * (q * q + q - 1)))
        for v, m in ((13, 3), (15, 3), (19, 3), (25, 3), (25, 4), (28, 4), (37, 4), (41, 5), (45, 5), (61, 5), (66, 6)):
            cases.append(("diseno 2-(%d,%d,1)" % (v, m), v, m, [m] * (v * (v - 1) // (m * (m - 1)) - 1)))
        from virtual_greedy import greedy
        for name, n, K, big in cases:
            ch = algo_d(K, n - K, big)
            assert ch is not None, ("D falla", name)
            check_labels(n, K, big, ch)
            full_check(n, K, big, ch)
            g = greedy(K, n - K, big)
            print("%s | n = %d | K = %d | G: %s | D: termina bien, pila verificada" % (name, n, K, "bien" if g is not None else "falla"), flush=True)
