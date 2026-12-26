"""Control de los enunciados de RESULTADO_4.md.

Parte A. Sin (HM), q_1 >= 2.
  [RR]  Lema RR, ronda 1: ofertas k^r, k-1, ...; la parte regular retira las q_1 + 1 filas mayores;
        restos nu_i - f_i; con r >= 2, los restos decrecen estrictamente y d_i^(1) = d_i - [i >= r].
  [T2]  Lema T2: si tras la ronda 1 vale nu_1^(1) < f_1^(2), hay q_1 + 1 filas libres y cada nivel
        2 <= i <= q_1 cumple (D-bloq) o (D-r2) del Lema OD-2, entonces D termina en la ronda 2.
  [T1F] Lema T1F: si tras la ronda 1 solo queda el nivel 1, D termina si y solo si e - W_1 >= D_par (Lema F).
  [T2F] Lema T2F: si en la ronda 2 paga solo el nivel 1, los niveles 2..q_1 cumplen (D-bloq) o (D-r2)
        y vale e - W_1 - W_2 >= D_par al empezar la ronda 3, entonces D termina.
  [OD]  Teorema OD con la ronda 1 explicita. Cobertura.
Parte B. Teorema HG (grillas q x q): formulas de la prueba y D en dos rondas, 6 <= q <= 40.
Parte C. Conjetura FA con (HM): casos cubiertos por FA1 (nu_2 < k), FA2 (hipotesis de HC en (RK)),
         FA3 (W' = 0); verificacion de FA en todos.
Uso: python3 control_resultado4.py"""
import random
from bisect import bisect_left
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, pg_rectas, restringir, es_espacio_lineal)
from fase1 import fase1
from parte2_mide import fuera_subcaso
from explora_f2 import base, genera_X
from abstracto import genera
from caza_abstracta import parametros
from exhaustivo import prepara
from control_resultado3 import grilla, gen_pg_g2, e_A_min

CNT = Counter()
FALLAS = []


def falla(msg):
    FALLAS.append(msg)
    print("FALLA:", msg, flush=True)


def rondas_D(k, r, holes, nu):
    """Corre D (misma regla que run_original_D). Devuelve (termina, rondas)."""
    hs = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    nu = list(nu)
    p = len(nu) - 1
    t = 0
    while True:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            return True, t
        if len(free) <= p:
            return False, t
        for i in range(2, p + 1):
            if nu[i - 1] <= nu[i]:
                return False, t
        t += 1
        f = [free[-(i + 1)] for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        if q >= 1:
            for i in range(1, q + 1):
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, nu[i])
                if pos >= len(free):
                    return False, t
                del free[pos]
            nu[i] = 0
        p = q


def ronda1_det(k, r, holes, nu):
    """Ronda 1 de D: (ofertas, q_1, W_1, filas libres, reservas, restos nu^(1))."""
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
    res = []
    for i in range(q + 1, J + 1):
        for _ in range(2 if i == 1 else 1):
            pos = bisect_left(free, nu[i])
            W += free[pos] - nu[i]
            res.append(free[pos])
            del free[pos]
    nu1 = [0] + [nu[i] - f[i] for i in range(1, q + 1)]
    return f, q, W, free, res, nu1


def criterio_T2(k, holes, free, res, nu1):
    """Lema T2. Devuelve True si se cumplen sus hipotesis."""
    p = len(nu1) - 1
    while p >= 1 and nu1[p] == 0:
        p -= 1
    if p == 0:
        return False
    for i in range(2, p + 1):
        if nu1[i - 1] <= nu1[i]:
            return False
    if len(free) < p + 1:
        return False
    f2 = sorted(free, reverse=True)[:p + 1]
    if nu1[1] >= f2[1]:
        return False
    M = min(k, max(free) + 1)
    Z2 = sorted(z for z in set(holes) | set(res) if 1 <= z < M)
    for i in range(2, p + 1):
        d = nu1[i - 1] - nu1[i]
        bloq = f2[i] == k and nu1[i] < k and d >= 1
        r2 = nu1[i] < f2[i] and d >= 1 + sum(1 for z in Z2 if z < nu1[i - 1])
        if not (bloq or r2):
            return False
    return True


def criterio_T2F(k, holes, free, res, nu1, e, W1):
    """Lema T2F. Devuelve True si se cumplen sus hipotesis."""
    p = len(nu1) - 1
    while p >= 1 and nu1[p] == 0:
        p -= 1
    if p <= 1:
        return False
    for i in range(2, p + 1):
        if nu1[i - 1] <= nu1[i]:
            return False
    if len(free) < p + 1:
        return False
    f2 = sorted(free, reverse=True)[:p + 1]
    if not (nu1[1] >= f2[1] and nu1[2] < f2[2]):
        return False
    M = min(k, max(free) + 1)
    Z2 = sorted(z for z in set(holes) | set(res) if 1 <= z < M)
    for i in range(2, p + 1):
        d = nu1[i - 1] - nu1[i]
        bloq = f2[i] == k and nu1[i] < k and d >= 1
        r2 = nu1[i] < f2[i] and d >= 1 + sum(1 for z in Z2 if z < nu1[i - 1])
        if not (bloq or r2):
            return False
    libres = sorted(free)
    W2 = f2[0] - f2[1]
    del libres[-2:]
    for i in range(2, p + 1):
        pos = bisect_left(libres, nu1[i])
        if pos >= len(libres):
            return False
        W2 += libres[pos] - nu1[i]
        del libres[pos]
    mu = nu1[1] - f2[1]
    if mu == 0:
        return True
    x = sorted(libres, reverse=True)
    Dp = sum(x[2 * j] - x[2 * j + 1] for j in range(len(x) // 2)) + (x[-1] if len(x) % 2 else 0)
    return e - W1 - W2 >= Dp


def criterio_T1F(free, nu1, e, W1):
    """Lema T1F: tras la ronda 1 solo queda el nivel 1 y vale el Lema F."""
    p = len(nu1) - 1
    while p >= 1 and nu1[p] == 0:
        p -= 1
    if p != 1:
        return False
    x = sorted(free, reverse=True)
    Dp = sum(x[2 * j] - x[2 * j + 1] for j in range(len(x) // 2)) + (x[-1] if len(x) % 2 else 0)
    return e - W1 >= Dp


def parte_A(T, etiqueta):
    if not fuera_subcaso(T):
        return
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    f, q1, W1, free, res, nu1 = ronda1_det(k, r, holes, nu)
    if f != ([k] * r + [k - j for j in range(1, J + 2)])[:J + 1]:
        falla(f"[RR ofertas] {etiqueta}")
    if q1 < 2:
        return
    tag = etiqueta.split()[0]
    CNT[f"A {tag} casos q_1>=2"] += 1
    if all(x == 0 for x in nu1[1:]):
        CNT[f"A {tag} R2 sola (paga todo)"] += 1
        return
    # [RR] descenso de los restos y diferencias
    if r >= 2:
        for i in range(2, q1 + 1):
            d = nu[i - 1] - nu[i]
            d1 = nu1[i - 1] - nu1[i]
            if d1 != d - (1 if i >= r else 0):
                falla(f"[RR diferencias] {etiqueta}")
            if d1 < 1:
                falla(f"[RR descenso] {etiqueta}")
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    if not ok:
        falla(f"[D] {etiqueta}")
    t2 = criterio_T2(k, holes, free, res, nu1)
    t2f = criterio_T2F(k, holes, free, res, nu1, e, W1)
    t1f = criterio_T1F(free, nu1, e, W1)
    od = check_criterio_OD(k, r, holes, nu)["ok_od"]
    CNT[f"A {tag} D termina"] += ok
    CNT[f"A {tag} T1F"] += t1f
    CNT[f"A {tag} T2"] += t2
    CNT[f"A {tag} T2F"] += t2f
    CNT[f"A {tag} T1F, T2 o T2F"] += (t1f or t2 or t2f)
    CNT[f"A {tag} OD"] += od
    CNT[f"A {tag} T1F, T2, T2F u OD"] += (t1f or t2 or t2f or od)
    if (t2f or t1f) and not ok:
        falla(f"[T1F/T2F] {etiqueta}")
    if t2:
        term, rondas = rondas_D(k, r, holes, nu)
        if not term or rondas != 2:
            falla(f"[T2] {etiqueta}: rondas={rondas}")
    F = fase1(k, r, holes, nu)
    CNT[f"A {tag} rondas de Fase I = {min(F['t'], 5)}"] += 1


def grilla_tablero(q, t2):
    k = q * q - 2
    nu = [0] + [2 * q * (q - 1 - i) for i in range(1, q - 1)]
    return k, 2, ([t2] if t2 >= 1 else []), nu


def parte_B():
    for q in range(4, 41):
        for t2 in sorted({0, 1, 2, q, (q * q - 2) // 4, (q * q - 2) // 2}):
            k, r, holes, nu = grilla_tablero(q, t2)
            J = q - 2
            f, q1, W1, free, res, nu1 = ronda1_det(k, r, holes, nu)
            if q1 != ((q - 1) ** 2) // (2 * q - 1):
                falla(f"[HG q_1] q={q}")
            if q < 6:
                CNT["B grillas q<6 (q_1 = 1)"] += (q1 == 1)
                continue
            CNT["B grillas q>=6"] += 1
            if W1 > 1:
                falla(f"[HG W_1] q={q} t2={t2}")
            esperado = [q * q - 4 * q + 2] + [(q - 1) ** 2 - (2 * q - 1) * i for i in range(2, q1 + 1)]
            if nu1[1:] != esperado or min(esperado) < 1:
                falla(f"[HG restos] q={q} t2={t2}")
            f2 = sorted(free, reverse=True)[:q1 + 1]
            if f2 != [k - q1 - j for j in range(q1 + 1)]:
                falla(f"[HG ofertas ronda 2] q={q} t2={t2}: {f2[:4]}")
            if not nu1[1] < f2[1]:
                falla(f"[HG q=0 en ronda 2] q={q}")
            term, rondas = rondas_D(k, r, holes, nu)
            if not term or rondas != 2:
                falla(f"[HG D] q={q} t2={t2} rondas={rondas}")
            if q <= 30:
                ok, ch, razon, W = run_original_D(k, r, holes, nu)
                if not (ok and verify_chains_C1_C2(k, r, holes, nu, ch)):
                    falla(f"[HG cadenas] q={q} t2={t2}")
            CNT["B grillas q>=6 D termina en 2 rondas"] += 1
    rng = random.Random(4)
    for q in range(4, 10):
        for t2 in (1, q, (q * q - 2) // 2):
            m, L = grilla(q, t2, rng)
            T = tablero_MT_desde_rectas(L, 0)
            k, r, holes, nu = grilla_tablero(q, T["holes"][0] if T["holes"] else 0)
            if (T["k"], T["r"], T["holes"], T["nu"]) != (k, r, holes, nu) or not es_espacio_lineal(m, L):
                falla(f"[HG tablero] q={q}")
            CNT["B grillas construidas: tablero = formula"] += 1


def parte_C(T, L, p, etiqueta):
    if not en_subcaso(T) or T["k"] < 2:
        return
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    h = len(holes)
    F = fase1(k, r, holes, nu)
    if not F.get("fase2"):
        return
    W, x1 = F["W"], F["x1"]
    eA = e_A_min(L, p)
    tag = etiqueta.split()[0]
    CNT[f"C {tag} casos con Fase II"] += 1
    if eA < W + x1:
        falla(f"[FA] {etiqueta}")
    fa1 = J <= 1 or nu[2] < k
    fa2 = False
    if not fa1 and F["todo_k"]:
        q1 = sum(1 for i in range(1, J + 1) if nu[i] >= k)
        c = h * (J - 1) + (q1 - 1) * (J - q1) + (q1 - 1) * (q1 - 2) // 2
        E = max(r * (h + 1), -(-(r * k - nu[2]) // 2))
        fa2 = E >= c + k
        if fa2 and (E > eA or W > c):
            falla(f"[FA2] {etiqueta}")
    fa3 = W == 0
    if fa1:
        CNT[f"C {tag} FA1 (nu_2 < k)"] += 1
    elif fa2:
        CNT[f"C {tag} FA2 (HC en RK)"] += 1
    elif fa3:
        CNT[f"C {tag} FA3 (W' = 0)"] += 1
    else:
        CNT[f"C {tag} sin prueba"] += 1
        clave = f"C {tag} sin prueba: margen min de FA"
        CNT[clave] = min(CNT.get(clave, 10 ** 9), eA - W - x1)


def imprime(titulo):
    print(titulo, flush=True)
    for kk in sorted(CNT):
        print(f"   {kk}: {CNT[kk]}", flush=True)


def main():
    rng = random.Random(2026113005)
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            parte_A(T, f"catalogo m={m}")
            parte_C(T, L, p, f"catalogo m={m}")
    imprime("Catalogo |N| <= 10:")
    for q, M, NT in [(4, 13, 300), (5, 18, 300), (7, 25, 200), (7, 40, 150), (8, 40, 100), (9, 50, 80),
                     (11, 60, 60), (13, 80, 30)]:
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 6):
                if sum(1 for x in L if p in x) >= 2:
                    T = tablero_MT_desde_rectas(L, p)
                    parte_A(T, f"PG({q})azar M={M}")
                    parte_C(T, L, p, f"PG({q})azar M={M}")
    for q, NT in [(5, 1500), (7, 1500), (8, 1000), (9, 1000), (11, 600)]:
        pts, R = pg_rectas(q)
        p = pts.index((0, 0, 1))
        Bq = (pts, R, p, [l for l in R if p in l], [l for l in R if p not in l])
        for _ in range(NT):
            sub = gen_pg_g2(q, rng, Bq, rng.choice([2, 3, 4]))
            L = restringir(R, sub)
            if len(sub) >= 4 and max(len(x) for x in L) < len(sub):
                parte_A(tablero_MT_desde_rectas(L, sub.index(p)), f"PG({q})g1chico")
    for q in range(4, 13):
        for t2 in sorted({1, 2, q, (q * q - 2) // 4, (q * q - 2) // 2}):
            m, L = grilla(q, t2, rng)
            parte_A(tablero_MT_desde_rectas(L, 0), f"grilla q={q}")
    imprime("+ Parte A (PG(2,q) y grillas):")
    parte_B()
    imprime("+ Parte B (grillas):")
    for q in (5, 7, 8, 9, 11, 13, 16):
        Bq = base(q)
        pts, R, p, L0, R2 = Bq[:5]
        for _ in range(200 if q <= 11 else 100):
            X = genera_X(q, rng.choice(["azar", "rectas", "rayos", "mixto"]), rng, Bq)
            sub = sorted(set(L0) | set(R2) | set(X))
            L = restringir(R, sub)
            parte_C(tablero_MT_desde_rectas(L, sub.index(p)), L, sub.index(p), f"F2azar q={q}")
    for _ in range(3000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        parte_C(tablero_MT_desde_rectas(L, 0), L, 0, f"abstracto {modo}")
    for familia, q in (("F2", 4), ("F3", 4)):
        Ex = prepara(familia, q)
        R, p, base_, libres = Ex["R"], Ex["p"], Ex["base"], Ex["libres"]
        for mask in range(1 << len(libres)):
            Y = [libres[i] for i in range(len(libres)) if mask >> i & 1]
            sub = sorted(base_ + Y)
            L = restringir(R, sub)
            if max(len(x) for x in L) == len(sub):
                continue
            parte_C(tablero_MT_desde_rectas(L, sub.index(p)), L, sub.index(p), f"{familia}(4)")
    imprime("+ Parte C (Conjetura FA):")
    print("FALLAS:", len(FALLAS), flush=True)


if __name__ == "__main__":
    main()
