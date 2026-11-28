"""Teorema T y corolarios T1, T2, T3 con constructor y verificador propios.

Uso: python3 t2_torres.py planos      (AG, PG y PG menos un punto, q = 2,3,4,5,7)
     python3 t2_torres.py azar SEMILLA CANTIDAD
"""
import json
import os
import random
import sys
import time
import rev_base as B

AQUI = os.path.dirname(os.path.abspath(__file__))


def lema3(m, g):
    """Matriz N[w][c], 1<=w,c<=m, con filas sum_c c N = g y columnas sum_w w N = g (g >= m)."""
    N = [[0] * (m + 1) for _ in range(m + 1)]
    if m == 0:
        return N
    if m == 1:
        N[1][1] = g
        return N
    if g >= 2 * m:
        A = lema3(m, m)
        Bm = lema3(m, g - m)
        return [[A[i][j] + Bm[i][j] for j in range(m + 1)] for i in range(m + 1)]
    if g == m:
        for w in range(1, m):
            N[w][m - w] += 1
            N[w][w] += 1
        N[m][m] += 1
        return N
    r = g - m
    for w in range(r, m + 1):
        N[w][g - w] += 1
        N[w][w] += 1
    if r >= 2:
        S = lema3(r - 1, g)
        for i in range(1, r):
            for j in range(1, r):
                N[i][j] += S[i][j]
    return N


def control_lema3(m, g, N):
    filas = all(sum(c * N[w][c] for c in range(1, m + 1)) == g for w in range(1, m + 1))
    cols = all(sum(w * N[w][c] for w in range(1, m + 1)) == g for c in range(1, m + 1))
    return filas and cols


def asign_T1(gs, ext_tam):
    g = min(gs)
    lstar = max(ext_tam)
    m = lstar - 1
    N = lema3(m, g)
    assert control_lema3(m, g, N)
    asign = {}
    for c in range(1, m + 1):
        ms = []
        for w in range(2, m + 1):
            ms += [w] * N[w][c]
        asign[c] = ms  # torre 0-indexada c = torre c+1 del texto
    return asign


def asign_T2(q):
    g = q - 1
    asign = {c: [] for c in range(1, g + 2)}
    for w in range(2, g + 1):
        asign[w + 1].append(w)
        asign[g + 1 - w].append(w)
    return asign


def asign_T3(q):
    asign = {c: [] for c in range(1, q + 1)}
    for w in range(2, q - 1):
        asign[w].append(w)
        asign[q - w].append(w)
    asign[q].append(q - 1)
    asign[q - 1].append(q)
    return asign


def chequear_desigualdades(gs, b, asign):
    h = [sum(gs[:j]) for j in range(len(gs))]
    for j, ms in asign.items():
        if sum(ms) > gs[j]:
            return False, "torre %d desborda" % j
    for w, bw in b.items():
        if w < 2:
            continue
        cub = sum(h[j] * ms.count(w) for j, ms in asign.items())
        if cub < bw:
            return False, "ancho %d cubre %d < %d" % (w, cub, bw)
    return True, "ok"


def probar(m, R, p, gs, asign, pesos):
    _, ext = B.datos(m, R, p)
    b = B.bw_de([len(L) for L in ext])
    ok, mot = chequear_desigualdades(gs, b, asign)
    if not ok:
        return False, mot
    for a in pesos:
        w = [1] * m
        w[p] = a
        h = B.h_N(m, R, w)
        I, conteo = B.ideal_T(gs, b, asign, a)
        for ww in b:
            if conteo.get(ww, 0) != b[ww]:
                return False, "tramos de ancho %d: %d vs b=%d" % (ww, conteo.get(ww, 0), b[ww])
        ok, mot = B.verificar(I, h)
        if not ok:
            return False, "a=%d: %s" % (a, mot)
    return True, "ok"


def orden_rayos(m, R, p, gs):
    """Devuelve gs (orden pedido) para la construcción."""
    return list(gs)


def planos():
    out = []
    for q in (2, 3, 4, 5, 7):
        nP, RP = B.plano_proyectivo(q)
        mA, RA = B.plano_afin(q)
        mX, RX = B.restringir(RP, list(range(1, nP)))  # PG menos el punto 0
        pesos = (1, 2, 4) if q <= 5 else (1, 3)
        # AG: T2 explícito (q>=3) y solver
        _, ext = B.datos(mA, RA, 0)
        rayos, _ = B.datos(mA, RA, 0)
        gs = [len(r) for r in rayos]
        b = B.bw_de([len(L) for L in ext])
        if q >= 3:
            out.append(("AG(2,%d) T2" % q,) + probar(mA, RA, 0, gs, asign_T2(q), pesos))
        sol = B.resolver_T(gs, b)
        out.append(("AG(2,%d) solver" % q,) + ((probar(mA, RA, 0, gs, sol, pesos)) if sol is not None else (False, "sin solución")))
        # PG completo: T1
        rayos, ext = B.datos(nP, RP, 0)
        gs = [len(r) for r in rayos]
        out.append(("PG(2,%d) T1" % q,) + probar(nP, RP, 0, gs, asign_T1(gs, [len(L) for L in ext]), pesos))
        # PG menos un punto x=0, p en dos posiciones (todas equivalentes)
        for p in (0, mX - 1):
            rayos, ext = B.datos(mX, RX, p)
            gs = sorted((len(r) for r in rayos), reverse=True)
            b = B.bw_de([len(L) for L in ext])
            if q >= 3:
                out.append(("PG(2,%d)-x p=%d T3" % (q, p),) + probar(mX, RX, p, gs, asign_T3(q), pesos))
            sol = B.resolver_T(gs, b)
            out.append(("PG(2,%d)-x p=%d solver" % (q, p),) + ((probar(mX, RX, p, gs, sol, pesos)) if sol is not None else (False, "sin solución")))
        print(out[-1], flush=True)
    for q in range(3, 201):  # solo las desigualdades de T2 y T3
        g = q - 1
        gs2 = [g] * (q + 1)
        b2 = {w: q * q - 1 for w in range(1, q)}
        ok2, _ = chequear_desigualdades(gs2, b2, asign_T2(q))
        gs3 = [q] * q + [q - 1]
        b3 = {w: q * q for w in range(1, q - 1)}
        b3[q - 1] = q * q
        b3[q] = q * q - q
        # exacto: b_w = #{ell > w}; ell en {q, q+1}
        b3 = {w: (q * q if w <= q - 1 else q * q - q) for w in range(1, q + 1)}
        ok3, _ = chequear_desigualdades(gs3, b3, asign_T3(q))
        if not (ok2 and ok3):
            out.append(("desigualdades q=%d" % q, ok2 and ok3, "falla"))
    return out


def azar(seed, cant):
    rng = random.Random(seed)
    nP = {q: B.plano_proyectivo(q) for q in (4, 5, 7)}
    out = {"probados": 0, "con_T": 0, "T1_hip": 0, "malos": [], "sin_T": 0}
    while out["probados"] < cant:
        if rng.random() < 0.5:
            q = rng.choice((4, 5, 7))
            n, R = nP[q]
            k = rng.randint(max(6, n // 3), min(n, 30))
            sub = rng.sample(range(n), k)
            m, RR = B.restringir(R, sub)
            p = rng.randrange(m)
        else:
            t = rng.randint(3, 6)
            gs = [rng.randint(2, 6) for _ in range(t)]
            m, RR = B.espacio_rayos_al_azar(rng, gs, rng.randint(2, 40), largo_min=rng.choice((2, 3)))
            p = 0
        if not B.es_espacio_lineal(m, RR):
            continue
        W, RQ = B.rectas_Q(m, RR, p)
        if len(RQ) <= 1:
            continue
        rayos, ext = B.datos(m, RR, p)
        gs0 = [len(r) for r in rayos]
        ext_tam = [len(L) for L in ext]
        b = B.bw_de(ext_tam)
        out["probados"] += 1
        # T1 directo si se cumplen sus hipótesis
        g = min(gs0)
        if g >= max(ext_tam) - 1 and sum(1 for e in ext_tam if e >= 3) <= g * g:
            out["T1_hip"] += 1
            gs = sorted(gs0, reverse=True)
            ok, mot = probar(m, RR, p, gs, asign_T1(gs, ext_tam), (1, 3))
            if not ok:
                out["malos"].append(["T1", m, gs, mot])
        hallado = None
        for orden in [sorted(gs0, reverse=True), sorted(gs0)] + B.ordenes(gs0, 30):
            try:
                sol = B.resolver_T(list(orden), b, limite=100_000)
            except RuntimeError:
                sol = None
            if sol is not None:
                hallado = (list(orden), sol)
                break
        if hallado is None:
            out["sin_T"] += 1
            continue
        out["con_T"] += 1
        ok, mot = probar(m, RR, p, hallado[0], hallado[1], (1, 2, 5))
        if not ok:
            out["malos"].append(["T", m, hallado[0], mot])
            print("MALO", m, hallado, mot, flush=True)
    return out


def main():
    t0 = time.time()
    if sys.argv[1] == "planos":
        res = planos()
        malos = [r for r in res if not r[1]]
        print("planos:", len(res), "pruebas,", len(malos), "malas")
        for r in malos:
            print("  ", r)
        json.dump({"pruebas": res, "segundos": round(time.time() - t0, 1)},
                  open(os.path.join(AQUI, "t2_planos.json"), "w"), indent=1)
    else:
        seed, cant = int(sys.argv[2]), int(sys.argv[3])
        res = azar(seed, cant)
        res["segundos"] = round(time.time() - t0, 1)
        print(res)
        json.dump(res, open(os.path.join(AQUI, "t2_azar_%d.json" % seed), "w"), indent=1)


if __name__ == "__main__":
    main()
