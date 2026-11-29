"""Mide, para cada N, que pares (marco, orden) dan in(K) (o in(J)) puro.

Uso: python3 medir.py LOTE SEMILLA SALIDA.jsonl
Cada linea de salida: una N con sus pares puros por marco.
"""
import itertools
import json
import random
import sys
import time

from grob import Campo, Geo, Monos, cruz, defecto, det3, hvec_subsets, matroide, medir, normal


def puntos_pg(F):
    out = []
    for v in itertools.product(range(F.q), repeat=3):
        if any(v) and normal(F, v) == tuple(v):
            out.append(tuple(v))
    return out


def marcos(F, vecs, g, rng, max_lin=40, n_azar=4):
    m = len(vecs)
    out = []
    for T in itertools.combinations(range(m), 3):
        if det3(F, *[vecs[i] for i in T]) != 0:
            out.append(("P", T, [vecs[i] for i in T]))
    lin = []
    for L in g.lines:
        p, q = sorted(L)[:2]
        lin.append((tuple(sorted(L)), cruz(F, vecs[p], vecs[q])))
    tri = [T for T in itertools.combinations(range(len(lin)), 3)
           if det3(F, lin[T[0]][1], lin[T[1]][1], lin[T[2]][1]) != 0]
    rng.shuffle(tri)
    for T in tri[:max_lin]:
        l0, l1, l2 = (lin[i][1] for i in T)
        # vertice opuesto a L_i = interseccion de las otras dos; variable i se anula en L_i
        b = [cruz(F, l1, l2), cruz(F, l2, l0), cruz(F, l0, l1)]
        out.append(("L", tuple(lin[i][0] for i in T), b))
    k = 0
    while k < n_azar:
        b = [tuple(rng.randrange(F.q) for _ in range(3)) for _ in range(3)]
        if det3(F, *b) != 0:
            out.append(("R", k, b))
            k += 1
    return out


def analizar(F, vecs, a, tipo, rng, nombre, max_lin=40, n_azar=4):
    m = len(vecs)
    big = matroide(F, vecs)
    g = Geo(m, big, a)
    h = hvec_subsets(g)
    d = g.n - 3
    MN = Monos(d + 1)
    reg = {"nombre": nombre, "q": F.q, "tipo": tipo, "m": m, "a": a, "big": big, "h": h, "n": g.n,
           "marcos": []}
    t0 = time.time()
    hil_ok = True
    for (kind, ident, b) in marcos(F, vecs, g, rng, max_lin, n_azar):
        res, hil = medir(F, g, vecs, b, tipo, MN=MN)
        if hil[:d + 1] != h or hil[d + 1] != 0:
            hil_ok = False
        puros = [[o if isinstance(o, str) else list(o[1]), list(p)] for (o, p), (pu, S) in res.items() if pu]
        dmin = min(defecto(S, d) for (pu, S) in res.values())
        reg["marcos"].append([kind, ident if kind != "L" else [list(x) for x in ident], puros, dmin])
    reg["hil_ok"] = hil_ok
    reg["seg"] = round(time.time() - t0, 2)
    return reg


# ------------------------------------------------------------ lotes
def lote_pg(seed, qs=(3, 4, 5, 7), ms=range(4, 9), reps=2, modos=("1", "3")):
    rng = random.Random(seed)
    for q in qs:
        F = Campo(q)
        P = puntos_pg(F)
        for m in ms:
            for r in range(reps):
                while True:
                    vecs = rng.sample(P, m)
                    big = matroide(F, vecs)
                    if not (len(big) == 1 and len(big[0]) == m):
                        break
                for modo in modos:
                    a = [1] * m if modo == "1" else [rng.randint(1, int(modo)) for _ in range(m)]
                    yield F, vecs, a, "pg%d_m%d_r%d_w%s" % (q, m, r, modo)


FANO = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
AG23 = [(x, y, 1) for x in range(3) for y in range(3)]


def lote_especial(seed, reps=2):
    rng = random.Random(seed)
    fijos = []
    for q in (2, 4, 8):
        fijos.append((q, FANO, "fano_F%d" % q))
    for q in (3, 9):
        fijos.append((q, AG23, "ag23_F%d" % q))
    fijos.append((5, FANO[:6], "MK4_F5"))
    for k in (3, 4, 5, 6):  # casi-haz: recta de k puntos + un punto
        fijos.append((7, [(1, i, 0) for i in range(k)] + [(0, 0, 1)], "casihaz_%d" % k))
    for q, vecs, nom in fijos:
        F = Campo(q)
        yield F, vecs, [1] * len(vecs), nom + "_w1"
        for r in range(reps):
            yield F, vecs, [rng.randint(1, 3) for _ in vecs], nom + "_w3_%d" % r


def lote_pg3(seed):
    F = Campo(3)
    P = puntos_pg(F)
    yield F, P, [1] * len(P), "PG23_w1"


def lote_Q(seed, reps=3, solo_azar=False):
    """Configuraciones sobre Q (enteros chicos), medidas mod 32003."""
    rng = random.Random(seed)
    F = Campo(32003)
    conf = [("MK4", FANO[:6]),
            ("U36", [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3), (1, 3, 7)]),
            ("U35", [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 5)]),
            ("recta4+2", [(1, i, 0) for i in range(4)] + [(0, 0, 1), (1, 2, 3)]),
            ("recta5+2", [(1, i, 0) for i in range(5)] + [(0, 0, 1), (1, 2, 3)]),
            ("casihaz5", [(1, i, 0) for i in range(5)] + [(0, 0, 1)]),
            ("nofano", FANO)]
    for nom, vecs in (conf if not solo_azar else []):
        yield F, vecs, [1] * len(vecs), nom + "_w1"
        for r in range(reps):
            yield F, vecs, [rng.randint(1, 3) for _ in vecs], nom + "_w3_%d" % r
    for m in range(5, 9):
        for r in range(reps):
            while True:
                vecs = list({normal(F, tuple(x % 32003 for x in (rng.randint(-2, 2) for _ in range(3)))) for _ in range(40)} - {None})
                rng.shuffle(vecs)
                vecs = vecs[:m]
                big = matroide(F, vecs)
                if len(vecs) == m and not (len(big) == 1 and len(big[0]) == m):
                    break
            yield F, vecs, [1] * m, "Qazar_m%d_r%d_w1" % (m, r)
            yield F, vecs, [rng.randint(1, 3) for _ in vecs], "Qazar_m%d_r%d_w3" % (m, r)


if __name__ == "__main__":
    lote, seed, salida = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tipo = sys.argv[4] if len(sys.argv) > 4 else "K"
    extra = sys.argv[5:]
    gen = {"pg": lote_pg, "esp": lote_especial, "pg3": lote_pg3, "Q": lote_Q,
           "Qa": lambda s: lote_Q(s, reps=2, solo_azar=True)}[lote]
    kw = {}
    if lote == "pg" and extra:
        kw = {"qs": tuple(int(x) for x in extra[0].split(","))}
        if len(extra) > 1:
            kw["ms"] = [int(x) for x in extra[1].split(",")]
            kw["modos"] = tuple(extra[2].split(","))
            kw["reps"] = int(extra[3])
    rng = random.Random(seed + 1)
    T0 = time.time()
    with open(salida, "a") as fo:
        for F, vecs, a, nom in gen(seed, **kw):
            if time.time() - T0 > 160:
                print("corte por tiempo en", nom)
                break
            reg = analizar(F, vecs, a, tipo, rng, nom)
            reg["vecs"] = [list(v) for v in vecs]
            fo.write(json.dumps(reg) + "\n")
            fo.flush()
            npu = sum(1 for mk in reg["marcos"] if mk[2])
            tot = sum(len(mk[2]) for mk in reg["marcos"])
            print(nom, "n=%d" % reg["n"], "hil_ok" if reg["hil_ok"] else "HIL_MAL",
                  "marcos_con_puro=%d/%d" % (npu, len(reg["marcos"])), "pares=%d" % tot, reg["seg"], "s",
                  flush=True)
