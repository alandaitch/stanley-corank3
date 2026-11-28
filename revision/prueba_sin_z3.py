"""Experimento J: prueba sin z3 y sin catalogo.
Recorre TODOS los espacios lineales etiquetados de rango 3 sobre m puntos (enumeracion propia).
Para cada uno busca una pila anidada por dominancia respecto del orden natural (0 = mas pesado).
Cada par (matroide simple, orden total) aparece asi, salvo isomorfismo, exactamente una vez.
Uso: python3 expJ.py m presupuesto_seg [archivo_progreso]
"""
import json, os, sys, time

m = int(sys.argv[1])
budget = float(sys.argv[2])
prog = sys.argv[3] if len(sys.argv) > 3 else None
FULL = (1 << m) - 1
N = 1 << m
PREF = [[bin(S & ((1 << (k + 1)) - 1)).count("1") for k in range(m)] for S in range(N)]
# DOM[B][A] = 1 si B <=_dom A
DOM = [bytearray(1 if all(x <= y for x, y in zip(PREF[B], PREF[A])) else 0 for A in range(N)) for B in range(N)]


def dom_search(lines):
    thru = [[H for H in lines if H >> p & 1] for p in range(m)]

    def collinear(Q):
        p = (Q & -Q).bit_length() - 1
        for H in thru[p]:
            if not (Q & ~H):
                return True
        return False

    def rec(Q, prev):
        q = Q
        while q:
            b = q & -q
            q ^= b
            j = b.bit_length() - 1
            Q2 = Q ^ b
            cl = [H & Q2 for H in thru[j] if H & Q2]
            d = len(cl)
            last = collinear(Q2)
            cutl = []
            odl = []

            def orders(low, used, k):
                # k = cantidad de clases ya puestas
                if k == d - 1:
                    # la ultima clase queda determinada; no agrega corte
                    rest_i = [i for i in range(d) if not used >> i & 1]
                    trace.append((j, [cl[i] for i in odl + rest_i]))
                    if last:
                        return True
                    if rec(Q2, [(L, Q2 ^ L) for L in cutl]):
                        return True
                    trace.pop()
                    return False
                for i in range(d):
                    if used >> i & 1:
                        continue
                    nl = low | cl[i]
                    if prev is not None:
                        nu = Q2 ^ nl
                        dl = DOM[nl]; du = DOM[nu]
                        ok = False
                        for (L, U) in prev:
                            if dl[L] and du[U]:
                                ok = True
                                break
                        if not ok:
                            continue
                    cutl.append(nl)
                    odl.append(i)
                    if orders(nl, used | (1 << i), k + 1):
                        return True
                    cutl.pop()
                    odl.pop()
                return False

            if orders(0, 0, 0):
                return True
        return False

    trace = []
    if rec(FULL, None):
        return trace
    return None


def pts_of(mask):
    return tuple(x for x in range(m) if mask >> x & 1)


def dominated_direct(B, A):
    cb = ca = 0
    for k in range(m):
        cb += k in B; ca += k in A
        if cb > ca:
            return False
    return True


def check_trace(lines, trace):
    """Chequeo directo, con conjuntos: estructura de pila y anidamiento por dominancia."""
    L = [set(pts_of(H)) for H in lines]
    def line_of(p, q):
        r = [H for H in L if p in H and q in H]
        assert len(r) == 1
        return r[0]
    def rank3(Q):
        return len(Q) >= 3 and not any(Q <= H for H in L)
    Q = set(range(m))
    prev = None
    for j, clm in trace:
        cls = [set(pts_of(c)) for c in clm]
        assert j in Q and rank3(Q)
        rest = Q - {j}
        want = []
        for p in sorted(rest):
            g = (line_of(j, p) & rest)
            if g not in want:
                want.append(g)
        assert sorted(map(sorted, cls)) == sorted(map(sorted, want)), "clases"
        cuts, low = [], set()
        for c in cls[:-1]:
            low = low | c
            cuts.append((set(low), rest - low))
        if prev is not None:
            for (Lp, Up) in cuts:
                assert any(dominated_direct(Lp, A) and dominated_direct(Up, U) for (A, U) in prev), "dominancia"
        prev = cuts
        Q = rest
    assert len(Q) >= 2 and not rank3(Q), "resto no colineal"
    return True


CHECK_EVERY = int(os.environ.get("CHECK_EVERY", "1"))
CHECKED = [0]


def run():
    start = 0
    fails = []
    if prog and os.path.exists(prog):
        st = json.load(open(prog))
        start, fails = st["done"], st["fails"]
    cov = [1 << p for p in range(m)]
    lines = []
    leaf = [0]
    done = [start]
    t0 = time.time()
    stop = [False]

    def rec():
        if stop[0]:
            return
        p = -1
        for x in range(m):
            if cov[x] != FULL:
                p = x
                break
        if p < 0:
            idx = leaf[0]
            leaf[0] += 1
            if idx < start:
                return
            if (idx & 255) == 0 and time.time() - t0 > budget:
                stop[0] = True
                return
            if len(lines) > 1:           # rango 3
                tr = dom_search(lines)
                if tr is None:
                    fails.append(list(lines))
                elif idx % CHECK_EVERY == 0:
                    check_trace(lines, tr)
                    CHECKED[0] += 1
            done[0] = idx + 1
            return
        unc = FULL & ~cov[p]
        q = (unc & -unc).bit_length() - 1
        cand = unc & ~cov[q] & ~((1 << (q + 1)) - 1)

        def choose(H, rem):
            pts = [x for x in range(m) if H >> x & 1]
            old = [cov[x] for x in pts]
            for x in pts:
                cov[x] |= H
            lines.append(H)
            rec()
            lines.pop()
            for x, o in zip(pts, old):
                cov[x] = o
            while rem and not stop[0]:
                b = rem & -rem
                rem ^= b
                r = b.bit_length() - 1
                choose(H | b, rem & ~cov[r])
        choose((1 << p) | (1 << q), cand)

    rec()
    if prog:
        json.dump({"done": done[0], "fails": fails}, open(prog, "w"))
    print("m", m, "espacios etiquetados procesados hasta el indice", done[0], "(este tramo:", done[0] - start, ") fallas:", len(fails),
          "| pilas re-chequeadas con conjuntos:", CHECKED[0], "|", "terminado" if not stop[0] else "INCOMPLETO", "seg", round(time.time() - t0, 1), flush=True)


if __name__ == "__main__":
    run()
