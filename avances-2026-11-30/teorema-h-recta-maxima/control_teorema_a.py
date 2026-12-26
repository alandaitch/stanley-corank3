"""Control de los lemas y del Teorema A (subcaso: p en una recta de longitud maxima).

Para cada par (N, p) del subcaso (r = g_1 >= J + 1, J >= 1) comprueba:
  [R]  Lema R: la ronda 1 de D es valida, q_1 = #{i : nu_i >= k}, y W_1 <= n (h + m - n) <= h m.
  [G]  Lema G (solo instancias geometricas): N_a >= g_2, 2 N_a = k + n_1(a) - nu_2(a), sum_a nu_2(a) <= nu_2,
       e >= g_1 g_2, 2e >= g_1 k - nu_2.
  [F]  Lema F: si hay Fase II, D termina sii mu <= S_par, y 2 (S_par - mu) = e - W' - D_pares.
  [K]  Lema C sobre la ronda 1: las salidas no dependen del orden; formula de cola.
  [C]  Lema C al azar (multiconjuntos): orden, cola y cota n'(h + m' - eta).
  [B]  Lema K y Teorema B: en el regimen k, W' = suma de cola de V' y W' <= n'(h + m' - eta).
  [A]  Teorema A: si nu_2 < k (o J = 1): e >= W_1 + k, D termina y las cadenas cumplen (C1)+(C2).
       Ademas, si g_1 >= 4: e >= (J - 1) h + k.
  [D]  D original termina con (C1)+(C2) (evidencia para todo el subcaso).
Fuentes: catalogo m <= 10, restricciones al azar de PG(2,q), familia F3 (L_0 completa en PG(2,q)),
familia S_q (numerica, todo q <= 60), familia abstracta F1 (g_1 <= 18), espacios abstractos al azar.
Uso: python3 control_teorema_a.py"""
import random
import itertools
from collections import Counter
from bisect import bisect_left
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   pg_rectas, restringir, ronda1, holgura)
from fase1 import fase1
from scan_f1 import perfil as perfil_f1
from abstracto import genera
from caza_abstracta import parametros

CNT = Counter()
FALLAS = []
MIN_CONJ_F = [10 ** 9, None]   # menor e - W' - x_1' al comenzar la Fase II (Conjetura F)


def falla(msg):
    FALLAS.append(msg)
    print("FALLA:", msg, flush=True)


def smallest_fit(rows, vals):
    rows = sorted(rows)
    used = []
    for v in vals:
        pos = bisect_left(rows, v)
        if pos >= len(rows):
            return None
        used.append(rows[pos])
        del rows[pos]
    return sorted(used)


def cola(k, holes, vals):
    Z = set(holes)
    a = Counter(vals)
    Q = W = 0
    for l in range(1, k):
        Q = max(0, Q + a[l] - (0 if l in Z else 1))
        W += Q
    return W


def control_numerico(k, r, holes, nu, e, etiqueta, rng):
    """Controles que solo usan el perfil numerico."""
    J = len(nu) - 1
    h = len(holes)
    assert holgura(k, r, holes, nu) == e, etiqueta
    CNT["casos"] += 1
    # [D]
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    okc = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    if not okc:
        falla(f"[D] D no termina: {etiqueta} {razon}")
        return
    CNT["D_ok"] += 1
    # [R]
    q1, W1, res, nu1, libres = ronda1(k, r, holes, nu)
    assert q1 == sum(1 for i in range(1, J + 1) if nu[i] >= k)
    if q1 >= 1:
        V = [nu[i] for i in range(q1 + 1, J + 1)]
        m = len(V)
        n = len(set(V) & set(holes))
        if not (W1 <= n * (h + m - n) <= h * m):
            falla(f"[R] cota de W_1: {etiqueta} W1={W1} n={n} h={h} m={m}")
        CNT["R_ok"] += 1
        # [K] independencia del orden y cola (sobre la ronda 1)
        filas = [k] * (r - q1 - 1) + [l for l in range(1, k) if l not in set(holes)]
        V2 = V[:]
        rng.shuffle(V2)
        u1 = smallest_fit(filas, V)
        u2 = smallest_fit(filas, V2)
        if u1 != u2 or sum(u1) - sum(V) != W1 or cola(k, holes, V) != W1:
            falla(f"[K] orden/cola: {etiqueta}")
        CNT["K_ok"] += 1
    # [F]
    F = fase1(k, r, holes, nu)
    if F["fase2"]:
        if 2 * (F["Se"] - F["mu"]) != e - F["W"] - F["Dp"]:
            falla(f"[F] identidad S_par: {etiqueta}")
        if not (F["mu"] <= F["Se"]):
            falla(f"[F] D termina pero mu > S_par: {etiqueta}")
        CNT["F_ok"] += 1
        mF = e - F["W"] - F["x1"]
        CNT["conjF_casos"] += 1
        CNT["conjF_viola"] += (mF < 0)
        if mF < MIN_CONJ_F[0]:
            MIN_CONJ_F[0], MIN_CONJ_F[1] = mF, etiqueta
    # [A]
    if J == 1 or nu[2] < k:
        CNT["A_hip"] += 1
        if q1 == 1 and e < W1 + k:
            falla(f"[A] e < W_1 + k: {etiqueta}")
        if r >= 4 and q1 == 1 and e < (J - 1) * h + k:
            falla(f"[A] e < (J-1)h + k con g_1 >= 4: {etiqueta}")
        CNT["A_ok"] += 1
    # [B] regimen k: W' es la suma de cola de V' = {nu_i mod k}, con la cota n'(h + m' - eta)
    if J >= 2 and nu[2] >= k and F["todo_k"]:
        V = [nu[i] % k for i in range(2, J + 1) if nu[i] % k]
        Z = set(holes)
        mp = len(V)
        eta = len(set(V) & Z)
        npr = mp - len(set(v for v in V if v not in Z))
        WK = cola(k, holes, V)
        if F["fase2"] and F["W"] != WK:
            falla(f"[B] W' distinto de la suma de cola: {etiqueta}")
        if WK > npr * (h + mp - eta):
            falla(f"[B] cota n'(h+m'-eta): {etiqueta}")
        if e >= npr * (h + mp - eta) + k:
            CNT["B_hip"] += 1
        if e >= WK + k:
            CNT["Bexacto_hip"] += 1
        CNT["B_RK"] += 1
    CNT[f"q1={min(q1, 3)}"] += 1


def control_lema_c(rng, N=40000):
    """Lema C: independencia del orden, formula de cola y cota n'(h + m' - eta), con multiconjuntos."""
    for _ in range(N):
        k = rng.randint(3, 30)
        holes = rng.sample(range(1, k), rng.randint(0, k - 2))
        Z = set(holes)
        m = rng.randint(1, 12)
        V = [rng.randint(1, k - 1) for _ in range(m)]
        if rng.random() < 0.5:
            V = list(set(V))
        filas = [k] * (len(V) + 1) + [l for l in range(1, k) if l not in Z]
        u1 = smallest_fit(filas, V)
        V2 = V[:]
        rng.shuffle(V2)
        u2 = smallest_fit(filas, V2)
        u3 = smallest_fit(filas, sorted(V, reverse=True))
        W = sum(u3) - sum(V)
        eta = len(set(V) & Z)
        npr = len(V) - len(set(v for v in V if v not in Z))
        if u1 != u2 or u1 != u3 or W != cola(k, holes, V) or W > npr * (len(holes) + len(V) - eta):
            falla(f"[C] k={k} Z={sorted(holes)} V={V}")
        if len(set(V)) == len(V):
            n = len(set(V) & Z)
            if W > n * (len(holes) + len(V) - n) or W > len(holes) * len(V):
                falla(f"[C] cota de conjuntos: k={k} Z={sorted(holes)} V={V}")
        CNT["C_ok"] += 1


def control_grilla_a():
    """Teorema A, caso g_1 >= 5: lambda g_1 (h+1) >= (g_1 - 2) h con lambda = (g_1-3)/(g_1-1), para h <= g_1 - 1.
    Casos g_1 = 4: k + (4h+5)/3 >= k + (J-1)h salvo J = 3, h = 3, que usa max(16, (3k+1)/2) >= k + 6."""
    from fractions import Fraction as Fr
    for g1 in range(5, 200):
        lam = Fr(g1 - 3, g1 - 1)
        for h in range(0, g1):
            if lam * g1 * (h + 1) < (g1 - 2) * h:
                falla(f"[A] grilla g1={g1} h={h}")
            CNT["A_grilla"] += 1
    for h in range(0, 4):
        for J in (2, 3):
            for k in range(h + J + 1, 400):
                cota = max(4 * (h + 1), Fr(3 * k + 1, 2), Fr(4 * (h + 1), 3) + Fr(3 * k + 1, 3))
                if cota < (J - 1) * h + k:
                    falla(f"[A] grilla g1=4 h={h} J={J} k={k}")
                CNT["A_grilla"] += 1


def control_geometrico(m, L, p, etiqueta):
    """Lema G sobre la geometria real (lineas L, punto p)."""
    por_p = [x for x in L if p in x]
    L0 = max(por_p, key=len)
    A = [x for x in L0 if x != p]
    sin_p = [x for x in L if p not in x]
    g2 = max(len(x) - 1 for x in por_p if x != L0) if len(por_p) > 1 else 0
    fuera = set(range(m)) - set(L0)
    k = len(fuera)
    nu2 = sum(max(0, len(F) - 3) for F in sin_p)
    e = len(sin_p)
    suma_nu2a = 0
    for a in A:
        lin = [F for F in sin_p if a in F]
        Na = len(lin)
        n1 = sum(1 for F in lin if len(F) == 2)
        nu2a = sum(max(0, len(F) - 3) for F in lin)
        suma_nu2a += nu2a
        if Na < g2 or 2 * Na != k + n1 - nu2a:
            falla(f"[G] N_a: {etiqueta}")
            return
    if suma_nu2a > nu2 or e < len(A) * g2 or 2 * e < len(A) * k - nu2:
        falla(f"[G] cotas de e: {etiqueta}")
        return
    CNT["G_ok"] += 1


def control_lema_f(rng, N=30000):
    """Lema F en forma pura: nivel 1 solo con filas arbitrarias. D termina sii mu <= S_par."""
    for _ in range(N):
        k = rng.randint(2, 25)
        filas = sorted([k] * rng.randint(0, 5) + rng.sample(range(1, k), rng.randint(0, k - 1)), reverse=True)
        mu = rng.randint(1, 3 * k)
        S_par = sum(filas[2 * j + 1] for j in range(len(filas) // 2))
        libres = sorted(filas)
        nu1 = mu
        ok = True
        while nu1 > 0:
            if len(libres) < 2:
                ok = False
                break
            f0, f1 = libres[-1], libres[-2]
            if nu1 >= f1:
                nu1 -= f1
                del libres[-2:]
            else:
                nu1 = 0
        if ok != (mu <= S_par):
            falla(f"[F] criterio puro: filas={filas} mu={mu}")
        CNT["F_puro"] += 1


def fuente_catalogo(rng):
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if not en_subcaso(T):
                continue
            control_numerico(T["k"], T["r"], T["holes"], T["nu"], T["e"], f"cat m={m}", rng)
            control_geometrico(m, L, p, f"cat m={m}")


def fuente_pg(rng):
    for q, M, NT in [(3, 9, 200), (4, 12, 200), (5, 16, 200), (5, 22, 100), (7, 25, 100), (7, 40, 60),
                     (8, 35, 50), (9, 45, 40)]:
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 4):
                if sum(1 for x in L if p in x) < 2:
                    continue
                T = tablero_MT_desde_rectas(L, p)
                if not en_subcaso(T):
                    continue
                control_numerico(T["k"], T["r"], T["holes"], T["nu"], T["e"], f"PG({q}) M={M}", rng)
                control_geometrico(M, L, p, f"PG({q}) M={M}")


def fuente_f3(rng):
    """S = {p} u L_0 u Y en PG(2,q), L_0 completa: siempre en el subcaso."""
    for q, NT in [(5, 150), (7, 150), (8, 80), (9, 80), (11, 50), (13, 30)]:
        pts, R = pg_rectas(q)
        p = pts.index((0, 0, 1))
        por_p = [l for l in R if p in l]
        L0 = por_p[0]
        sin_p = [l for l in R if p not in l]
        otros = [x for x in range(len(pts)) if x not in L0 and x != p]
        for _ in range(NT):
            Y = set()
            for l in rng.sample(por_p[1:], rng.randint(1, 2)):
                Y |= {x for x in l if x != p and rng.random() < rng.choice([1.0, 0.7])}
            for l in rng.sample(sin_p, rng.randint(0, 3)):
                Y |= {x for x in l if x not in L0 and rng.random() < rng.choice([1.0, 0.8])}
            Y |= {x for x in otros if rng.random() < rng.choice([0.0, 0.03, 0.1, 0.3])}
            sub = sorted(set(L0) | Y)
            L = restringir(R, sub)
            ip = sub.index(p)
            T = tablero_MT_desde_rectas(L, ip)
            if not en_subcaso(T) or T["k"] < 2:
                continue
            control_numerico(T["k"], T["r"], T["holes"], T["nu"], T["e"], f"F3 q={q}", rng)
            control_geometrico(len(sub), L, ip, f"F3 q={q}")


def fuente_sq(rng):
    for q in range(3, 61):
        k = 2 * q - 1
        holes = list(range(q - 1, 0, -1))
        nu = [0, q * (q - 1)] + [q - i for i in range(2, q)]
        control_numerico(k, q, holes, nu, q * q, f"S_{q}", rng)


def fuente_f1(rng):
    for g1 in range(2, 19):
        for g2 in range(2, g1 + 1):
            for t in range(1, g1):
                for T in range(0, t * (g2 - 1) + 1, max(1, (t * (g2 - 1)) // 6)):
                    k, r, holes, nu, e = perfil_f1(g1, g2, t, T)
                    control_numerico(k, r, holes, nu, e, f"F1 {g1},{g2},{t},{T}", rng)


def fuente_abstracta(rng):
    for _ in range(3000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        T = tablero_MT_desde_rectas(L, 0)
        if not en_subcaso(T) or T["k"] < 2:
            continue
        control_numerico(T["k"], T["r"], T["holes"], T["nu"], T["e"], f"abstracto {modo}", rng)
        control_geometrico(m, L, 0, f"abstracto {modo}")


if __name__ == "__main__":
    rng = random.Random(20261130)
    for nombre, f in [("Lema C al azar", control_lema_c), ("grilla Teorema A", lambda rng: control_grilla_a()),
                      ("Lema F puro", control_lema_f), ("catalogo m<=10", fuente_catalogo), ("PG(2,q) al azar", fuente_pg), ("F3 en PG(2,q)", fuente_f3),
                      ("S_q, q<=60", fuente_sq), ("F1 abstracta", fuente_f1), ("abstracta al azar", fuente_abstracta)]:
        antes = Counter(CNT)
        f(rng)
        d = {kk: CNT[kk] - antes.get(kk, 0) for kk in CNT if CNT[kk] - antes.get(kk, 0)}
        print(f"{nombre:22s}: {dict(sorted(d.items()))}", flush=True)
    print("TOTAL:", dict(sorted(CNT.items())))
    print("Conjetura F (e >= W' + x_1' al comenzar la Fase II): menor margen =", MIN_CONJ_F)
    print("FALLAS:", len(FALLAS))
