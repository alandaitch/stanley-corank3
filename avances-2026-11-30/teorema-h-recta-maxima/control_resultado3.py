"""Control de los enunciados de RESULTADO_3.md.

Parte A. Sin (HM), h = 1 y r = g_1 >= 2. El unico agujero es t_2 = numero de rayos de 2 puntos.
  [R2]  Ofertas de la ronda 1: k^r, k-1, k-2, ...
  [K]   k >= J + 1 + t_2.
  [GB]  Cotas, con w = k - J y w_r = w + r - 2: (b) e >= k + r - t_2; (c) e >= (J+2) w_r - C(w_r,2) - t_2;
        (d) 6e >= (k+r)(k+r-1) - r(r-1) - 2 t_2 - (J+4) nu_2; (G) 2e >= r k - nu_2.
  [S2]  q_1 = 1 implica s_2 >= 3 (s_2 = segunda recta externa mas larga).
  [W1]  W_1 = B + 1 - t_2 si t_2 <= B; W_1 = [t_2 en V] si t_2 > B. Aqui B = J + 2 - s_2.
  [N]   Tras la ronda 1 quedan r - 2 filas k y sigma = k - 1 - J filas de escalera. Si t_2 <= B, estas miden >= B + 2.
  [DP]  Lema DP: D_par <= x_1 - piso((N-1)/2) - [N par] x_N para filas distintas.
  [CE]  Lema CE: W_1 + D_par <= Phi = (k + J + 2 + [r impar])/2 + (B - t_2)^+.
  [CG]  Lema CG: e >= Phi, con la cota que elige la prueba.
  [HE]  Teorema HE: con q_1 = 1, D termina con (C1)+(C2).
  [Q0]  q_1 = 0: D termina (Corolario P2a).
  [Q2]  q_1 >= 2: conteo, D y OD.
Parte B. Cuenta del Lema CG en una grilla de parametros, sin geometria.
Parte C. Lema DP con filas al azar: filas distintas y filas k repetidas.
Parte D. Grilla abstracta q x q: g_1 = 2, h = 1 y q_1 >= 2.
Parte E. Con (HM): Lema EK (e >= k); Conjetura FA (e_A >= W' + x_1'); Lema DP2 y Teorema HD (cobertura).
Uso: python3 control_resultado3.py"""
import random
import itertools
from bisect import bisect_left
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, pg_rectas, restringir, es_espacio_lineal)
from explora_f2 import base, genera_X
from abstracto import genera
from caza_abstracta import parametros
from exhaustivo import prepara

CNT = Counter()
FALLAS = []


def falla(msg):
    FALLAS.append(msg)
    print("FALLA:", msg, flush=True)


def d_par(filas):
    x = sorted(filas, reverse=True)
    N = len(x)
    return sum(x[2 * j] - x[2 * j + 1] for j in range(N // 2)) + (x[-1] if N % 2 else 0)


def corre_D(k, r, holes, nu):
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    return ok and verify_chains_C1_C2(k, r, holes, nu, ch)


# ------------------------------------------------------------------ Parte A
def ronda1_libres(k, r, holes, nu):
    """Ronda 1 de D original con las ofertas de las filas mayores. Devuelve (ofertas, q, W_1, filas libres)."""
    J = len(nu) - 1
    hs = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    f = [free[-(i + 1)] for i in range(J + 1)]
    q = 0
    while q < J and nu[q + 1] >= f[q + 1]:
        q += 1
    W = 0
    if q >= 1:
        W += f[0] - f[1]
        del free[len(free) - (q + 1):]
    for i in range(q + 1, J + 1):
        for _ in range(2 if i == 1 else 1):
            pos = bisect_left(free, nu[i])
            W += free[pos] - nu[i]
            del free[pos]
    return f, q, W, free


def parte_A(T, etiqueta):
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    if r < 2 or len(holes) != 1 or J < r or k < 2:
        return
    t2 = holes[0]
    rays = T["rays"]
    t1 = sum(1 for g in rays[1:] if g == 1)
    if t2 != sum(1 for g in rays[1:] if g == 2) or k != t1 + 2 * t2:
        falla(f"[estructura] {etiqueta}")
        return
    gr = "r=2" if r == 2 else "r>=3"
    CNT[f"A casos {gr}"] += 1
    # [R2]
    f, q1, W1, libres = ronda1_libres(k, r, holes, nu)
    if f != ([k] * r + [k - j for j in range(1, J + 2)])[:J + 1]:
        falla(f"[R2] {etiqueta}: {f}")
    # [K] y [GB]
    if k < J + 1 + t2:
        falla(f"[K] {etiqueta}")
    w = k - J
    wr = w + r - 2
    cb = k + r - t2
    cc = (J + 2) * wr - wr * (wr - 1) // 2 - t2
    d6 = (k + r) * (k + r - 1) - r * (r - 1) - 2 * t2 - (J + 4) * nu[2]
    g2 = r * k - nu[2]
    for nom, val in (("b", e >= cb), ("c", e >= cc), ("d", 6 * e >= d6), ("G", 2 * e >= g2)):
        if not val:
            falla(f"[GB {nom}] {etiqueta}")
    ok = corre_D(k, r, holes, nu)
    CNT[f"A D termina {gr}"] += ok
    if not ok:
        falla(f"[D] {etiqueta}")
    CNT[f"A {gr} q_1={min(q1, 2)}"] += 1
    if q1 == 0:
        CNT[f"A {gr} q_1=0 (P2a)"] += ok
        return
    if q1 >= 2:
        CNT[f"A {gr} q_1>=2 OD"] += check_criterio_OD(k, r, holes, nu)["ok_od"]
        return
    # q_1 = 1
    tam = sorted(T["tam"], reverse=True)
    s1, s2 = tam[0], tam[1]
    if s1 != J + 2:
        falla(f"[s1] {etiqueta}")
    if s2 < 3:
        falla(f"[S2] {etiqueta}")
    B = J + 2 - s2
    V = set(nu[2:])
    W1pred = (B + 1 - t2) if t2 <= B else (1 if t2 in V else 0)
    if W1 != W1pred:
        falla(f"[W1] {etiqueta}: W1={W1} pred={W1pred}")
    esc = [x for x in libres if x < k]
    if len(esc) != k - 1 - J or len(libres) - len(esc) != r - 2:
        falla(f"[N] {etiqueta}")
    if t2 <= B and min(esc) < B + 2:
        falla(f"[N caso A] {etiqueta}")
    x = sorted(esc, reverse=True)
    N = len(x)
    if d_par(esc) > x[0] - (N - 1) // 2 - (x[-1] if N % 2 == 0 else 0):
        falla(f"[DP] {etiqueta}")
    Dp = d_par(libres)
    Phi2 = k + J + 2 + (r % 2) + 2 * max(0, B - t2)  # 2 Phi
    if 2 * (W1 + Dp) > Phi2:
        falla(f"[CE] {etiqueta}")
    CNT[f"A {gr} q_1=1 caso A (t_2 <= B)" if t2 <= B else f"A {gr} q_1=1 caso B (t_2 > B)"] += 1
    if nu[1] > k:
        CNT[f"A {gr} q_1=1 con Fase II"] += 1
    # [CG]: la cota que elige la prueba
    if r == 2:
        if B > t2:
            cert = "b" if w >= 2 * B - 2 else "c"
        else:
            cert = "b" if w >= 2 * t2 - 2 else ("c" if w <= 2 * J + 1 else "d")
    else:
        if B <= t2:
            cert = "G"
        else:
            cert = "b" if w >= 2 * B - 2 * r + 3 else "c"
    vale = {"b": 2 * cb >= Phi2, "c": 2 * cc >= Phi2, "d": d6 >= 3 * Phi2, "G": g2 >= Phi2}[cert]
    if not vale:
        falla(f"[CG cota {cert}] {etiqueta}")
    if 2 * e < Phi2:
        falla(f"[CG] {etiqueta}")
    CNT[f"A {gr} q_1=1 cota ({cert})"] += 1
    clave = f"A {gr} q_1=1 margen min e - Phi"
    CNT[clave] = min(CNT.get(clave, 10 ** 9), (2 * e - Phi2) // 2)
    CNT[f"A {gr} q_1=1 HE (D termina)"] += ok


def gen_pg_g2(q, rng, B, r=2):
    """Subconjunto de PG(2,q) con p, a lo sumo r puntos mas en una recta por p y a lo sumo 2 en las demas."""
    pts, R, p, por_p, sin_p = B
    linea_p = {}
    for idx, l in enumerate(por_p):
        for x in l:
            if x != p:
                linea_p[x] = idx
    cnt = [0] * len(por_p)
    tope = [2] * len(por_p)
    tope[rng.randrange(len(por_p))] = r
    S = set()

    def intenta(x):
        if x != p and x not in S and cnt[linea_p[x]] < tope[linea_p[x]]:
            cnt[linea_p[x]] += 1
            S.add(x)

    for l in rng.sample(sin_p, rng.randint(1, 4)):
        lista = list(l)
        rng.shuffle(lista)
        frac = rng.choice([1.0, 1.0, 0.8, 0.6])
        for x in lista:
            if rng.random() < frac:
                intenta(x)
    otros = [x for x in range(len(pts)) if x != p]
    dens = rng.choice([0.0, 0.02, 0.05, 0.1, 0.2])
    for x in rng.sample(otros, len(otros)):
        if rng.random() < dens:
            intenta(x)
    return sorted(S | {p})


def grilla(q, t2, rng):
    """Espacio abstracto: p = 0 y una grilla q x q con filas y columnas como rectas.
    Rectas por p: L_0 = {p, (0,0), (1,1)}, t2 pares mas en filas y columnas distintas, y rayos de un punto."""
    P = lambda i, j: 1 + i * q + j
    coord = {P(i, j): (i, j) for i in range(q) for j in range(q)}
    m = 1 + q * q
    rectas = [frozenset(P(i, j) for j in range(q)) for i in range(q)]
    rectas += [frozenset(P(i, j) for i in range(q)) for j in range(q)]
    pares = [(P(0, 0), P(1, 1))]
    libres = [x for x in coord if x not in (P(0, 0), P(1, 1))]
    rng.shuffle(libres)
    while len(pares) < 1 + t2:
        hallado = None
        for x, y in itertools.combinations(libres, 2):
            if coord[x][0] != coord[y][0] and coord[x][1] != coord[y][1]:
                hallado = (x, y)
                break
        if hallado is None:
            break
        pares.append(hallado)
        libres.remove(hallado[0])
        libres.remove(hallado[1])
    rectas += [frozenset((0, x, y)) for x, y in pares]
    rectas += [frozenset((0, x)) for x in libres]
    cub = set()
    for R in rectas:
        for u, v in itertools.combinations(sorted(R), 2):
            cub.add((u, v))
    for u in range(1, m):
        for v in range(u + 1, m):
            if (u, v) not in cub:
                rectas.append(frozenset((u, v)))
    return m, rectas


# ------------------------------------------------------------------ Parte B
def parte_B(Jmax=40):
    casos = 0
    for r in (2, 3, 4, 5):
        for J in range(max(2, r), Jmax + 1):
            for w in range(2, 4 * J + 31):
                k = J + w
                wr = w + r - 2
                for t2 in range(1, w):
                    cb = k + r - t2
                    cc = (J + 2) * wr - wr * (wr - 1) // 2 - t2
                    nu2 = k - 2 if r == 2 else k - 1  # peor caso de nu_2
                    d6 = (k + r) * (k + r - 1) - r * (r - 1) - 2 * t2 - (J + 4) * nu2
                    g2 = r * k - nu2
                    for B in range(0, J):
                        casos += 1
                        Phi2 = k + J + 2 + (r % 2) + 2 * max(0, B - t2)
                        if r == 2:
                            if B > t2:
                                cert = "b" if w >= 2 * B - 2 else "c"
                            else:
                                cert = "b" if w >= 2 * t2 - 2 else ("c" if w <= 2 * J + 1 else "d")
                        else:
                            if B <= t2:
                                cert = "G"
                            else:
                                cert = "b" if w >= 2 * B - 2 * r + 3 else "c"
                        vale = {"b": 2 * cb >= Phi2, "c": 2 * cc >= Phi2, "d": d6 >= 3 * Phi2, "G": g2 >= Phi2}[cert]
                        if not vale:
                            falla(f"[B grilla] r={r} J={J} w={w} t2={t2} B={B} cota={cert}")
                            return casos
    return casos


# ------------------------------------------------------------------ Parte C
def parte_C(rng, n=40000):
    for _ in range(n):
        k = rng.randint(2, 60)
        N = rng.randint(1, k - 1)
        x = sorted(rng.sample(range(1, k), N), reverse=True)
        Dp = d_par(x)
        par = sum(x[2 * j + 1] - x[2 * j + 2] for j in range((N - 1) // 2))
        if Dp != x[0] - par - (x[-1] if N % 2 == 0 else 0):
            falla("[DP identidad]")
        if Dp > x[0] - (N - 1) // 2 - (x[-1] if N % 2 == 0 else 0):
            falla("[DP cota]")
        kap = rng.randint(0, 6)
        y = [k] * kap + x
        if d_par(y) > k - (N - 1) // 2:
            falla("[DP2 cota]")
    CNT["C casos"] += n


# ------------------------------------------------------------------ Parte E
def hasta_fase2_libres(k, r, holes, nu_init):
    hs = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    nu = list(nu_init)
    p = len(nu) - 1
    W = 0
    todo_k = True
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            return None
        if p == 1:
            return dict(W=W, free=free, todo_k=todo_k, mu=nu[1])
        if len(free) <= p:
            return None
        f = [free[-(i + 1)] for i in range(p + 1)]
        if f[p] < k:
            todo_k = False
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        if q >= 1:
            W += f[0] - f[1]
            for i in range(1, q + 1):
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            v = nu[i]
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, v)
                if pos >= len(free):
                    return None
                W += free[pos] - v
                del free[pos]
            nu[i] = 0
        p = q
    return None


def e_A_min(L, p):
    """Minimo, sobre las rectas mas largas L_0 por p, de las rectas externas que cortan L_0."""
    por_p = [x for x in L if p in x]
    g = max(len(x) for x in por_p)
    mejor = None
    for L0 in por_p:
        if len(L0) != g:
            continue
        A = set(L0) - {p}
        eA = sum(1 for x in L if p not in x and A & x)
        mejor = eA if mejor is None else min(mejor, eA)
    return mejor


def parte_E(T, L, p, etiqueta, con_D=False):
    if not en_subcaso(T) or T["k"] < 2:
        return
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    h = len(holes)
    CNT["E casos (HM)"] += 1
    if e < k:
        falla(f"[EK] {etiqueta}")
    if con_D and not corre_D(k, r, holes, nu):
        falla(f"[E D] {etiqueta}")
    F = hasta_fase2_libres(k, r, holes, nu)
    if F is None:
        return
    CNT["E con Fase II"] += 1
    free, W = F["free"], F["W"]
    x1 = max(free) if free else 0
    Dp = d_par(free)
    sigma = sum(1 for x in free if x < k)
    if free and Dp > x1 - (sigma - 1) // 2:
        falla(f"[DP2] {etiqueta}")
    if L is not None:
        eA = e_A_min(L, p)
        m = eA - W - x1
        CNT["E FA violaciones"] += (m < 0)
        CNT["E FA margen min"] = min(CNT.get("E FA margen min", 10 ** 9), m)
        CNT["E FA casos"] += 1
    if J < 2 or nu[2] < k or not F["todo_k"]:
        return
    # (HM), nu_2 >= k, (RK)
    CNT["E RK nu_2>=k"] += 1
    if sigma < k - h - J:
        falla(f"[sigma] {etiqueta}")
    q1 = sum(1 for i in range(1, J + 1) if nu[i] >= k)
    cota = h * (J - 1) + (q1 - 1) * (J - q1) + (q1 - 1) * (q1 - 2) // 2
    if W > cota:
        falla(f"[cota W'] {etiqueta}")
    E = max(r * (h + 1), -(-(r * k - nu[2]) // 2))
    Delta = k - (k - h - J - 1) // 2
    hc = E >= cota + k
    hd = E >= cota + Delta
    hb = e >= W + k
    hb2 = e >= W + Delta
    exacto = e - W >= Dp
    CNT["E RK HC"] += hc
    CNT["E RK HD"] += hd
    CNT["E RK HB exacto"] += hb
    CNT["E RK HB2"] += hb2
    CNT["E RK criterio exacto (Lema K)"] += exacto
    if hd and not exacto:
        falla(f"[HD] {etiqueta}")
    if hb2 and not exacto:
        falla(f"[HB2] {etiqueta}")


def imprime(titulo):
    print(titulo, flush=True)
    for kk in sorted(CNT):
        print(f"   {kk}: {CNT[kk]}", flush=True)


def main():
    rng = random.Random(2026113003)
    # ---------------- Parte A
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            parte_A(T, f"cat m={m}")
            parte_E(T, L, p, f"cat m={m}")
    imprime("Catalogo |N| <= 10:")
    for q, NT in [(4, 3000), (5, 3000), (7, 2500), (8, 2000), (9, 1500), (11, 1000), (13, 600)]:
        pts, R = pg_rectas(q)
        p = pts.index((0, 0, 1))
        Bq = (pts, R, p, [l for l in R if p in l], [l for l in R if p not in l])
        for _ in range(NT):
            rr = rng.choice([2, 2, 3])
            sub = gen_pg_g2(q, rng, Bq, rr)
            L = restringir(R, sub)
            if len(sub) < 4 or max(len(x) for x in L) == len(sub):
                continue
            parte_A(tablero_MT_desde_rectas(L, sub.index(p)), f"PG({q}) g1={rr}")
    imprime("+ PG(2,q) con g_1 en {2, 3}:")
    for _ in range(6000):
        t2 = rng.randint(1, 8)
        t1 = rng.randint(2, 14)
        G = [2] * t2 + [1] * t1
        d = 1 + len(G)
        tl = list(range(4, min(d, 12) + 1))
        fm = rng.sample(range(d), rng.randint(4, d)) if rng.random() < 0.6 else None
        g1 = rng.choice([2, 2, 3, 4])
        m, L = genera(rng, g1, G, rng.randint(1, 6), tl, rng.randint(0, 60), forzar_max=fm)
        parte_A(tablero_MT_desde_rectas(L, 0), f"abstracto g1={g1}")
    imprime("+ abstractos con g_1 en {2, 3, 4}:")
    # ---------------- Parte D
    for q in (4, 5, 6, 7, 8, 9):
        for t2 in sorted({1, 2, q, q * q // 4, (q * q - 2) // 2}):
            m, L = grilla(q, t2, rng)
            if not es_espacio_lineal(m, L):
                falla(f"[grilla] no es espacio lineal q={q}")
                continue
            T = tablero_MT_desde_rectas(L, 0)
            k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
            f, q1, _, _ = ronda1_libres(k, r, holes, nu)
            ok = corre_D(k, r, holes, nu)
            od = check_criterio_OD(k, r, holes, nu)["ok_od"]
            print(f"   grilla q={q} t2={holes[0] if holes else 0}: k={k} r={r} J={len(nu) - 1} e={e} "
                  f"nu={nu[1:]} q_1={q1} D={ok} OD={od}", flush=True)
            parte_A(T, f"grilla q={q}")
    imprime("+ grillas abstractas:")
    # ---------------- Parte B y C
    nB = parte_B()
    CNT["B grilla de parametros"] = nB
    parte_C(rng)
    imprime("+ Partes B y C:")
    # ---------------- Parte E
    for q, M, NT in [(5, 18, 200), (7, 28, 150), (7, 40, 100), (8, 40, 80), (9, 50, 60), (11, 70, 40)]:
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 4):
                if sum(1 for x in L if p in x) < 2:
                    continue
                parte_E(tablero_MT_desde_rectas(L, p), L, p, f"PG({q}) M={M}", con_D=True)
    for q in (5, 7, 8, 9, 11, 13, 16, 17):
        Bq = base(q)
        pts, R, p, L0, R2 = Bq[:5]
        for _ in range(250 if q <= 11 else 120):
            X = genera_X(q, rng.choice(["azar", "rectas", "rayos", "mixto", "mixto"]), rng, Bq)
            sub = sorted(set(L0) | set(R2) | set(X))
            L = restringir(R, sub)
            parte_E(tablero_MT_desde_rectas(L, sub.index(p)), L, sub.index(p), f"F2 q={q}", con_D=True)
    for _ in range(3000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        parte_E(tablero_MT_desde_rectas(L, 0), L, 0, f"abstracto {modo}", con_D=True)
    imprime("+ Parte E (PG al azar, F2, abstractos):")
    for familia, q in (("F2", 4), ("F3", 4)):
        Ex = prepara(familia, q)
        R, p, base_, libres = Ex["R"], Ex["p"], Ex["base"], Ex["libres"]
        for mask in range(1 << len(libres)):
            Y = [libres[i] for i in range(len(libres)) if mask >> i & 1]
            sub = sorted(base_ + Y)
            L = restringir(R, sub)
            if max(len(x) for x in L) == len(sub):
                continue
            parte_E(tablero_MT_desde_rectas(L, sub.index(p)), L, sub.index(p), f"{familia}({q})")
        imprime(f"+ exhaustivo {familia}({q}):")
    print("FALLAS:", len(FALLAS), flush=True)


if __name__ == "__main__":
    main()
