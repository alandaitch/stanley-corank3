"""Pilas en tres direcciones.

Construccion desde el final: se agregan puntos en orden inverso al borrado.
Agregar el punto q con peso a en la direccion d:
  Gamma_nuevo = tramo_d(E, a)  union  x_d^a * Gamma_viejo,
donde E es la escalera de las clases en q, en las otras dos direcciones (e, f).
Condicion: para cada monomio s del zocalo viejo existe un corte l con
  s_f < l  y  s_e < W - l.
Zocalo nuevo: los viejos con s_d += a, mas las esquinas (a-1, W-l-1, l-1) no cubiertas.
"""
import itertools
import random
import sys
from activity import line_table
from nested import classes_through, collinear


def add_point(socle, ws, a, d, e, f, limit_orders=None):
    """Genera (orden, zocalo nuevo) para cada orden de clases valido."""
    W = sum(ws)
    k = len(ws)
    need = [(s[f], s[e]) for s in socle]  # necesita l con s_f < l < W - s_e
    res = []
    seen = set()

    def rec(seq, used, tot, pending):
        if len(seq) == k - 1:
            if pending:
                return
            key = tuple(sorted(seq_sums(seq)))
            if key in seen:
                return
            seen.add(key)
            res.append(list(seq))
            return
        for i in range(k):
            if used >> i & 1:
                continue
            nt = tot + ws[i]
            # ventanas pendientes: se cumplen si sf < nt < W - se; fallan si nt >= W - se
            np_ = []
            ok = True
            for (sf, se) in pending:
                if sf < nt < W - se:
                    continue
                if nt >= W - se:
                    ok = False
                    break
                np_.append((sf, se))
            if not ok:
                continue
            seq.append(i)
            rec(seq, used | (1 << i), nt, np_)
            seq.pop()
            if limit_orders and len(res) >= limit_orders:
                return

    def seq_sums(seq):
        out, t = [], 0
        for i in seq:
            t += ws[i]
            out.append(t)
        return out

    rec([], 0, 0, need)
    out = []
    for seq in res:
        sums = seq_sums(seq)
        new = []
        for s in socle:
            t = list(s)
            t[d] += a
            new.append(tuple(t))
        for l in sums:
            # esquina (W-l-1, l-1) en (e, f); cubierta si algun s viejo tiene s_e >= W-l-1 y s_f >= l-1
            if not any(s[e] >= W - l - 1 and s[f] >= l - 1 for s in socle):
                t = [0, 0, 0]
                t[d] = a - 1
                t[e] = W - l - 1
                t[f] = l - 1
                new.append(tuple(t))
        out.append((seq, new))
    return out


def search3(m, lines, a, seq, limit=2 * 10**5, dirs=(0, 1, 2)):
    """Busca una pila en tres direcciones para la secuencia de borrado seq (prefijo usado)."""
    tab = line_table(m, lines)
    # determinar cuantos puntos se borran: hasta que el resto sea colineal
    Q = frozenset(range(m))
    dele = []
    for j in seq:
        if collinear(Q, tab):
            break
        dele.append(j)
        Q = Q - {j}
    if not collinear(Q, tab):
        return None
    R = Q
    nodes = [0]

    def rec(t, cur, socle):
        """t: indice en dele del proximo punto a agregar (se agregan en orden inverso)."""
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        if t < 0:
            return []
        q = dele[t]
        Qt = cur | {q}
        cls = classes_through(Qt, q, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        for d in dirs:
            others = [x for x in (0, 1, 2) if x != d]
            for (e, f) in ((others[0], others[1]), (others[1], others[0])):
                for (od, new) in add_point(socle, ws, a[q], d, e, f):
                    r = rec(t - 1, Qt, new)
                    if r is not None:
                        full = list(od) + [i for i in range(len(cls)) if i not in od]
                        return [(q, d, e, f, [tuple(cls[i]) for i in full])] + r
                if not socle:
                    break  # primera vez: una orientacion alcanza
            if not socle:
                break
        return None

    return rec(len(dele) - 1, R, [])


if __name__ == "__main__":
    from canon2 import instance
    mode = sys.argv[1]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[2:6])
    kind = sys.argv[6] if len(sys.argv) > 6 else "rand"
    rng = random.Random(seed)
    bad = lim = 0
    ex = None
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        if mode == "desc":
            seq = sorted(range(m), key=lambda p: (-a[p], p))
        elif mode == "asc":
            seq = sorted(range(m), key=lambda p: (a[p], p))
        else:
            seq = list(range(m))
            rng.shuffle(seq)
        try:
            r = search3(m, lines, a, seq)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            if ex is None:
                ex = ([H for H in lines if len(H) > 2], a, seq)
    print(mode, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad, "limite", lim, "ej:", ex)
