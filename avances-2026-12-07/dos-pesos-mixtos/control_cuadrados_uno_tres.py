"""Control de Stanley con dos pesos: cuadrados (2,2) junto a rectas (1,3), (2,1) y (1,2).

Verifica sobre espacios lineales concretos:
  - Teorema I: disposición del Teorema B con H' = H + 2C y conversión de pares
    de horizontales apiladas en cuadrados (sin tocar la horizontal superior de cada
    par ni la inferior del último par cuando ew = 1);
  - la estrella de Möbius-Kantor con la media L encadenada en la columna n - 3
    (patrón simbólico válido para todo w >= a) y la unidad (n-3, 0, 0) de G_Q.
Para cada ideal comprueba cierre por divisores, pureza en grado M - 3, serie de
Hilbert exacta por incidencias reales y la cara heredada de COLORES.md.
Un núcleo y tope de tiempo interno.

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.
Ningún humano revisó este código.
"""
import os
import random
import signal
import sys
from collections import Counter
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from control_tres_mas_uno import (exigir, controlar_ideal, completar_rectas,  # noqa: E402
                                  verificar_espacio_lineal, construir_ideal_dprima,
                                  ideal_una_cara_T, ideal_unidad_persistente, dilatar,
                                  opt_inactive_vec, distribute_nondecreasing,
                                  split_active_pairs)


# ---------------------------------------------------------------------------
# 1. Conteo de rectas mixtas
# ---------------------------------------------------------------------------

def contar(Q, T, rectas):
    Qs, Ts = set(Q), set(T)
    cnt = Counter()
    for F in rectas:
        cq, ct = len(F & Qs), len(F & Ts)
        if cq and ct and (cq, ct) != (1, 1):
            exigir((cq, ct) in {(1, 3), (2, 2), (2, 1), (1, 2)}, 'tipo_mixto', cq, ct)
            cnt[(cq, ct)] += 1
    ls_Q = [len(F & Qs) for F in rectas if len(F & Qs) >= 2]
    ls_T = [len(F & Ts) for F in rectas if len(F & Ts) >= 2]
    return cnt[(2, 1)], cnt[(2, 2)], cnt[(1, 2)], cnt[(1, 3)], ls_Q, ls_T


# ---------------------------------------------------------------------------
# 2. Disposición del Teorema B (copia fiel de construir_teorema_B, con H' dado)
# ---------------------------------------------------------------------------

def disposicion_B(n, m, H, V3, V):
    q, d_mod = divmod(m, 3)
    p, eps = divmod(n, 2)
    ew = 0
    if H == 0:
        rama = 'B0'
        r = [0] * p
    elif d_mod == 0:
        if H >= 3 * p:
            rama = 'B1'
            r = [3] * p
            rem = H - 3 * p
            for i in range(p):
                add = min((m - 3) // 3, rem // 3) * 3
                r[i] += add
                rem -= add
            if rem > 0:
                for i in range(p):
                    if r[i] + rem <= m:
                        r[i] += rem
                        rem = 0
                        break
            r.sort(reverse=True)
        else:
            n_inact_pack = n - 2 * ((H + m - 1) // m)
            if m % 2 == 1 and V3 < n_inact_pack:
                rama = 'B2'
                if H < p:
                    r = [1] * H + [0] * (p - H)
                else:
                    r = [1] * p
                    rem = H - p
                    for i in range(p):
                        if rem >= 2:
                            r[i] += 2
                            rem -= 2
                    if rem == 1:
                        for i in range(p):
                            if r[i] == 1:
                                r[i] += 1
                                rem = 0
                                break
                    r.sort(reverse=True)
            else:
                rama = 'B3'
                r = [0] * p
                rem = H
                for i in range(p):
                    add = min(m, (rem // 3) * 3)
                    r[i] += add
                    rem -= add
                if rem > 0:
                    for i in range(p):
                        if r[i] + rem <= m:
                            r[i] += rem
                            rem = 0
                            break
                r.sort(reverse=True)
    else:
        if H >= p:
            rama = 'B4'
            R = max(0, H - p * d_mod)
            if eps == 1 and R >= 1 and V3 > n * q - (2 * R + 2) // 3:
                ew = 1
            r = [1] * p
            rem = H - ew - p
            if d_mod == 2:
                for i in range(p):
                    if rem > 0 and r[i] < 2:
                        r[i] += 1
                        rem -= 1
            for i in range(p):
                add = min((m - r[i]) // 3, rem // 3) * 3
                r[i] += add
                rem -= add
            if rem > 0:
                for i in range(p):
                    if r[i] + rem <= m:
                        r[i] += rem
                        rem = 0
                        break
            r.sort(reverse=True)
        else:
            rama = 'B5'
            r = [1] * H + [0] * (p - H)
    exigir(sum(r) + ew == H and all(0 <= x <= m for x in r), 'reparto_H', r, ew, H)

    free_h, zb, hw = [], [], []
    for k, rk in enumerate(r):
        free_h.append(m - rk)
        zb.append(False)
        hw.append(m - rk if rk > 0 else m)
        free_h.append(m - rk)
        zb.append((rk > 0) and not (ew == 1 and k == p - 1 and rk == 1))
        hw.append(m - 1 if (ew == 1 and k == p - 1) else m)
    if eps == 1:
        free_h.append(m)
        zb.append(False)
        hw.append(m)
    eff_h = [free_h[j] + int(zb[j]) for j in range(n)]

    if H == 0:
        c = opt_inactive_vec(m, n, V3)
    else:
        s = sum(1 for rk in r if rk > 0)
        n_inact = n - 2 * s
        l_list = [m - r[k] for k in range(s)]
        zb_pair = [zb[2 * k + 1] for k in range(s)]
        C_list = [eff_h[2 * k] // 3 + eff_h[2 * k + 1] // 3 for k in range(s)]
        if s == p:
            B = min(q, V3) if eps == 1 else 0
            A = V3 - B
            S = distribute_nondecreasing(C_list, A)
            c = split_active_pairs(l_list, zb_pair, S) + ([B] if eps == 1 else [])
        else:
            K_opt = 2 * (q // 2) if m % 2 == 0 else (q if q % 2 == 1 else q - 1)
            cap_act_K = sum(min(C_list[k], 2 * K_opt + 1) for k in range(s))
            if V3 <= K_opt * n_inact:
                A, B, Pcaps = 0, V3, C_list
            elif V3 <= K_opt * n_inact + cap_act_K:
                B = K_opt * n_inact
                A = V3 - B
                Pcaps = [min(C_list[k], 2 * K_opt + 1) for k in range(s)]
            elif V3 <= n_inact * q + cap_act_K:
                A = cap_act_K
                B = V3 - A
                Pcaps = [min(C_list[k], 2 * K_opt + 1) for k in range(s)]
            else:
                B = n_inact * q
                A = V3 - B
                Pcaps = C_list
            S = distribute_nondecreasing(Pcaps, A)
            c = split_active_pairs(l_list, zb_pair, S) + opt_inactive_vec(m, n_inact, B)

    def calc_req(c_arr):
        cols = []
        for j in range(1, n):
            if c_arr[j - 1] > c_arr[j]:
                exigir(c_arr[j - 1] == c_arr[j] + 1, 'salto>1', c_arr)
                if 3 * c_arr[j] < hw[j]:
                    cols.append(j)
        return cols

    req_cols = calc_req(c)
    if len(req_cols) > V:
        c = sorted(c)
        req_cols = calc_req(c)
        exigir(len(req_cols) == 0, 'orden_con_req')
        rama += '+orden'
    v_caps = [(eff_h[j] - 3 * c[j]) // 2 for j in range(n)]
    exigir(sum(v_caps) >= V, 'capacidad_V', sum(v_caps), V, rama)
    v = [0] * n
    rem_v = V
    for j in req_cols:
        exigir(v_caps[j] >= 1, 'req_sin_lugar', j)
        v[j] = 1
        rem_v -= 1
    for j in range(n):
        add = min(v_caps[j] - v[j], rem_v)
        v[j] += add
        rem_v -= add
    exigir(rem_v == 0, 'resto_V')
    return r, ew, c, v, rama


# ---------------------------------------------------------------------------
# 3. Teorema I: conversión de horizontales apiladas en cuadrados
# ---------------------------------------------------------------------------

def conversiones_disponibles(r, ew, p):
    """K = suma sobre pares activos de floor(max(0, r_k - 1 - e_k) / 2)."""
    return sum(max(0, rk - 1 - (1 if (ew and k == p - 1) else 0)) // 2
               for k, rk in enumerate(r) if rk > 0)


def matriz_teorema_I(n, m, H, C, V3, V, w, a):
    """Matriz de rebajas d[j][i] del Teorema I. Exige K >= C (forma fina)."""
    p = n // 2
    r, ew, c, v, rama = disposicion_B(n, m, H + 2 * C, V3, V)
    s = sum(1 for x in r if x > 0)
    exigir(conversiones_disponibles(r, ew, p) >= C, 'hipotesis_I', r, ew, C)
    d = [[0] * m for _ in range(n)]
    for k, rk in enumerate(r):
        for i in range(m - rk, m):
            d[2 * k][i] = w
    if ew:
        d[n - 2][m - 1] = w
    for j in range(n):
        i = 0
        for _ in range(c[j]):
            exigir(d[j][i] == 0 and d[j][i + 1] == 0 and d[j][i + 2] == 0, 'solape_terna', j, i)
            d[j][i], d[j][i + 1] = 2 * a, a
            i += 3
        for _ in range(v[j]):
            exigir(d[j][i] == 0 and d[j][i + 1] == 0, 'solape_par', j, i)
            d[j][i] = a
            i += 2
    resto = C
    for k, rk in enumerate(r):
        if rk == 0:
            continue
        i = m - rk + 1                      # se conserva la horizontal superior
        tope = m - 1 - (1 if (ew and k == p - 1) else 0)
        while resto > 0 and i + 1 <= tope:
            exigir(d[2 * k][i] == w and d[2 * k][i + 1] == w
                   and d[2 * k + 1][i] == 0 and d[2 * k + 1][i + 1] == 0, 'conv', k, i)
            d[2 * k][i] = w + a
            d[2 * k + 1][i] = a
            resto -= 1
            i += 2
    exigir(resto == 0, 'faltan_cuadrados', resto)
    return d, {'rama': rama, 'ew': ew, 's': s, 'c_ult': c[-1], 'unidadQ': bool(ew)}


# ---------------------------------------------------------------------------
# 4. Ideal 3D desde una matriz de rebajas
# ---------------------------------------------------------------------------

def multiconjunto(d, w, a):
    """Multiconjunto de valores numéricos de rebaja no nulos."""
    cnt = Counter()
    for col in d:
        for x in col:
            if x:
                cnt[x] += 1
    return cnt


def ideal_desde_matriz(d, n, m, w, a, ls_Q, ls_T, c_ult, unidadQ):
    """Pieza central + G_Q dilatado en z >= A + G_T dilatado en x >= W.
    G_T evita (0, m-3-3b, 3b) para b < c_ult (Lema 3). G_Q contiene (n-3, 0, 0) si unidadQ."""
    G_T0, _ = ideal_una_cara_T(m, ls_T, c_ult)
    if n <= 2 or (ls_Q and max(ls_Q) == n):
        exigir(not unidadQ, 'unidad_sin_rango3')
        G_Q0 = set()
    elif unidadQ:
        G_Q0 = ideal_unidad_persistente(n, ls_Q, pos='first')
    else:
        G_Q0 = construir_ideal_dprima(n, ls_Q, orden_cadenas='default')[3]
    W, A = n * w, m * a
    G = set()
    for j in range(n):
        for i in range(m):
            h = (n - 1 - j) * w + (m - 1 - i) * a - d[j][i]
            exigir(h >= 0, 'altura_negativa', j, i, h)
            for x in range(j * w, (j + 1) * w):
                for z in range(i * a, (i + 1) * a):
                    for y in range(h):
                        G.add((x, y, z))
    G |= {(x, y, z + A) for x, y, z in dilatar(G_Q0, w)}
    G |= {(x + W, y, z) for x, y, z in dilatar(G_T0, a)}
    # Cara heredada de COLORES.md (misma cota que control_tres_mas_uno.py)
    for _, y, z in G:
        if z < A:
            i = z // a
            cota = W + (m - 2 - i) * a if i < m - 1 else (n - 1) * w
        else:
            cota = max(0, (n - 2 - (z - A) // w) * w)
        exigir(y < cota, 'cara_colores', y, z, cota)
    return G


def controlar(Q, T, rectas, d, w, a, c_ult, unidadQ, H, C, V, V3):
    """Compara el multiconjunto de rebajas y verifica el ideal 3D completo."""
    n, m = len(Q), len(T)
    _, _, _, _, ls_Q, ls_T = contar(Q, T, rectas)
    esperado = Counter()
    for valor, k in ((w, H + C), (a, V + C + V3), (w + a, C), (2 * a, V3)):
        esperado[valor] += k
    exigir(multiconjunto(d, w, a) == +esperado, 'multiconjunto', w, a)
    G = ideal_desde_matriz(d, n, m, w, a, ls_Q, ls_T, c_ult, unidadQ)
    pesos = {x: w for x in Q}
    pesos.update({x: a for x in T})
    return controlar_ideal(G, pesos, rectas)


# ---------------------------------------------------------------------------
# 5. Espacios lineales de prueba
# ---------------------------------------------------------------------------

def espacio_aleatorio(n, m, semilla, intentos, pesos_tipo):
    """Agrega rectas mixtas de tipos (2,2), (1,3), (2,1), (1,2) y monocromas de tres
    puntos sin repetir pares; completa con rectas de dos puntos."""
    rng = random.Random(semilla)
    Q = [f'q{i}' for i in range(n)]
    T = [f't{i}' for i in range(m)]
    usados = set()
    grandes = []
    tipos = ['22', '13', '21', '12', 'Q3', 'T3']
    for _ in range(intentos):
        tp = rng.choices(tipos, weights=pesos_tipo)[0]
        nq, nt = {'22': (2, 2), '13': (1, 3), '21': (2, 1), '12': (1, 2),
                  'Q3': (3, 0), 'T3': (0, 3)}[tp]
        if nq > n or nt > m:
            continue
        F = rng.sample(Q, nq) + rng.sample(T, nt)
        pares = [frozenset(x) for x in combinations(F, 2)]
        if any(x in usados for x in pares):
            continue
        usados.update(pares)
        grandes.append(F)
    return Q, T, completar_rectas(Q + T, grandes)


def estrella_mk(colineales=False):
    """Estrella de Möbius-Kantor: n = 5, m = 8, C = 4, V3 = 8, H = V = 0.
    T = Z_8 con las rectas {i, i+1, i+3}. Los pares {b, b+4} quedan libres.
    Cuadrado {q0, q_h, t_b, t_(b+4)} con b = h - 1; la hoja q_h toma las
    ternas i = b + 2 y i = b + 6, disjuntas y fuera de {b, b+4}."""
    Q = [f'q{i}' for i in range(5)]
    T = [f't{i}' for i in range(8)]
    lineas_mk = {i: [i % 8, (i + 1) % 8, (i + 3) % 8] for i in range(8)}
    grandes, usadas = [], []
    for hoja in range(1, 5):
        b = hoja - 1
        grandes.append([Q[0], Q[hoja], T[b], T[b + 4]])
        for i in ((b + 2) % 8, (b + 6) % 8):
            exigir(not set(lineas_mk[i]) & {b, b + 4}, 'mk_terna', hoja, i)
            grandes.append([Q[hoja]] + [T[t] for t in lineas_mk[i]])
            usadas.append(i)
    exigir(sorted(usadas) == list(range(8)), 'mk_lineas', usadas)
    if colineales:
        grandes.append(Q[1:5])
    return Q, T, completar_rectas(Q + T, grandes)


def estrella_mk_ew():
    """Caso con ew = 1: n = 5, m = 8, H = 6, C = 1, V = 0, V3 = 8.
    q0, q1, q2 toman las ternas disjuntas (0,4), (1,5), (2,6) de Möbius-Kantor.
    q3 toma la terna 3; q4 toma la terna 7; el cuadrado es {q3, q4, t1, t5}.
    Las horizontales unen q3 y q4 con los dos puntos sobrantes de cada q_i."""
    Q = [f'q{i}' for i in range(5)]
    T = [f't{i}' for i in range(8)]
    L = {i: [i % 8, (i + 1) % 8, (i + 3) % 8] for i in range(8)}
    grandes = []
    for qi, (i, j) in enumerate([(0, 4), (1, 5), (2, 6)]):
        grandes.append([Q[qi]] + [T[t] for t in L[i]])
        grandes.append([Q[qi]] + [T[t] for t in L[j]])
    grandes.append([Q[3]] + [T[t] for t in L[3]])
    grandes.append([Q[4]] + [T[t] for t in L[7]])
    grandes.append([Q[3], Q[4], T[1], T[5]])
    for qi, (t3, t4) in enumerate([(2, 6), (7, 3), (0, 4)]):
        grandes.append([Q[qi], Q[3], T[t3]])
        grandes.append([Q[qi], Q[4], T[t4]])
    return Q, T, completar_rectas(Q + T, grandes)


def sistema_ternas(m, rng):
    """Empaquetamiento de ternas en range(m): sistemas conocidos o voraz al azar."""
    if m == 7 and rng.random() < 0.7:
        return [[i % 7, (i + 1) % 7, (i + 3) % 7] for i in range(7)]
    if m == 8 and rng.random() < 0.7:
        return [[i % 8, (i + 1) % 8, (i + 3) % 8] for i in range(8)]
    if m == 9 and rng.random() < 0.7:
        pts = [(x, y) for x in range(3) for y in range(3)]
        idx = {p: k for k, p in enumerate(pts)}
        rectas = set()
        for p in pts:
            for dx, dy in [(0, 1), (1, 0), (1, 1), (1, 2)]:
                rectas.add(frozenset(idx[((p[0] + k * dx) % 3, (p[1] + k * dy) % 3)]
                                     for k in range(3)))
        return [sorted(r) for r in rectas]
    if m == 10 and rng.random() < 0.5:
        pares = list(combinations(range(5), 2))
        idx = {p: k for k, p in enumerate(pares)}
        return [[idx[x] for x in combinations(tr, 2)] for tr in combinations(range(5), 3)]
    if m == 13 and rng.random() < 0.7:
        return [sorted({(b + i) % 13 for b in base}) for base in ([0, 1, 4], [0, 2, 7])
                for i in range(13)]
    usados, ternas = set(), []
    cand = list(combinations(range(m), 3))
    rng.shuffle(cand)
    for tr in cand:
        pr = [frozenset(x) for x in combinations(tr, 2)]
        if not any(x in usados for x in pr):
            usados.update(pr)
            ternas.append(list(tr))
    return ternas


def espacio_estructurado(n, m, semilla):
    """Muchas rectas (1,3): asigna ternas de un empaquetamiento de T a puntos de Q
    con vecindades disjuntas; luego agrega (2,2), (2,1), (1,2) y monocromas al azar."""
    rng = random.Random(semilla)
    Q = [f'q{i}' for i in range(n)]
    T = [f't{i}' for i in range(m)]
    usados, grandes = set(), []
    vec = {x: set() for x in Q}

    def agregar(F):
        pr = [frozenset(x) for x in combinations(F, 2)]
        if any(x in usados for x in pr):
            return False
        usados.update(pr)
        grandes.append(F)
        for x in F:
            if x in vec:
                vec[x].update(y for y in F if y in T)
        return True

    p13 = rng.uniform(0.5, 1.0)
    ternas = sistema_ternas(m, rng)
    rng.shuffle(ternas)
    for tr in ternas:
        trn = [T[t] for t in tr]
        libres = [x for x in Q if not vec[x] & set(trn)]
        if libres and rng.random() < p13:
            agregar([rng.choice(libres)] + trn)
        elif rng.random() < 0.3:
            agregar(trn)
    pesos_tipo = [rng.randint(1, 4), rng.randint(3, 9), rng.randint(0, 3), rng.randint(0, 1)]
    for _ in range(4 * n * m):
        tp = rng.choices(['22', '21', '12', 'Q3'], weights=pesos_tipo)[0]
        nq, nt = {'22': (2, 2), '21': (2, 1), '12': (1, 2), 'Q3': (3, 0)}[tp]
        if nq > n or nt > m:
            continue
        agregar(rng.sample(Q, nq) + rng.sample(T, nt))
    return Q, T, completar_rectas(Q + T, grandes)


# Patrón simbólico de la estrella con la media L encadenada (columnas j, filas i).
# 0 = sin rebaja, 1 = a, 2 = 2a, 3 = w, 4 = w + a. Encontrado con z3 y válido para
# w/a = 3/2 y w/a = 7/2 a la vez, luego para toda razón w/a >= 1.
PATRON_MK = [[2, 1, 0, 2, 1, 0, 4, 3],
             [1, 0, 2, 1, 0, 2, 1, 0],
             [1, 0, 1, 0, 4, 3, 4, 3],
             [2, 1, 0, 2, 1, 0, 4, 3],
             [2, 1, 0, 2, 1, 0, 1, 0]]


# Valores como formas lineales (alfa, beta) = alfa*w + beta*a.
FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}


def cumple_siempre(alfa, beta):
    """alfa*t + beta <= 0 para todo t = w/a >= 1."""
    return alfa <= 0 and alfa + beta <= 0


def verificar_patron_uniforme(P, n, m, filas2a, unidadQ):
    """Reglas locales de la cuadrícula para toda razón w/a >= 1 (modelo de una cuadrícula):
    monotonía d_L - d_R <= w y d_T - d_B <= a; pureza por igualdad universal
    (derecha d - w o abajo d - a); última columna <= a (2a en filas2a), pureza solo
    por abajo; fila inferior <= w, w con la unidad de G_Q solo en la columna unidadQ."""
    for j in range(n):
        for i in range(m):
            al, be = FORMA[P[j][i]]
            if j + 1 < n:
                a2, b2 = FORMA[P[j + 1][i]]
                exigir(cumple_siempre(al - a2 - 1, be - b2), 'unif_horizontal', j, i)
            if i + 1 < m:
                a2, b2 = FORMA[P[j][i + 1]]
                exigir(cumple_siempre(al - a2, be - b2 - 1), 'unif_vertical', j, i)
            if j == n - 1:
                tope = 2 if i in filas2a else 1
                exigir(cumple_siempre(al, be - tope), 'unif_ultima_columna', i)
            if i == m - 1:
                exigir(cumple_siempre(al - 1, be), 'unif_fila_inferior', j)
            if (al, be) == (0, 0):
                continue
            ok = False
            if j + 1 < n and (al, be) == tuple(x + y for x, y in zip(FORMA[P[j + 1][i]], (1, 0))):
                ok = True
            if i + 1 < m and (al, be) == tuple(x + y for x, y in zip(FORMA[P[j][i + 1]], (0, 1))):
                ok = True
            if i == m - 1 and j == unidadQ and (al, be) == (1, 0):
                ok = True
            exigir(ok, 'unif_pureza', j, i, P[j][i])
    return True


def matriz_patron(P, w, a):
    return [[[0, a, 2 * a, w, w + a][t] for t in col] for col in P]


# ---------------------------------------------------------------------------
# 6. Programa principal
# ---------------------------------------------------------------------------

def main():
    signal.alarm(int(sys.argv[1]) if len(sys.argv) > 1 else 600)
    pares_pesos = [(1, 1), (2, 1), (3, 2), (5, 2), (7, 2)]
    tot_ideales = tot_mon = 0
    ramas = Counter()

    # (a) Estrella MK con media L encadenada y unidad de G_Q
    verificar_patron_uniforme(PATRON_MK, 5, 8, filas2a=(0, 3), unidadQ=2)
    try:
        verificar_patron_uniforme(PATRON_MK, 5, 8, filas2a=(0, 3), unidadQ=None)
        exigir(False, 'el_patron_no_deberia_valer_sin_unidad')
    except AssertionError as e:
        exigir(e.args[0][0] == 'unif_pureza', 'falla_esperada', e.args)
    print("OK patrón MK: reglas uniformes para todo w >= a (con unidad de G_Q)", flush=True)
    for colin in (False, True):
        Q, T, L = estrella_mk(colin)
        H, C, V, V3, ls_Q, ls_T = contar(Q, T, L)
        exigir((H, C, V, V3) == (0, 4, 0, 8), 'mk_conteo', H, C, V, V3)
        for w, a in pares_pesos:
            d = matriz_patron(PATRON_MK, w, a)
            nm = controlar(Q, T, L, d, w, a, 2, True, H, C, V, V3)
            tot_ideales += 1
            tot_mon += nm
        print(f"OK estrella MK colineales={colin}", flush=True)

    # (a') Caso explícito con ew = 1 (Teorema I)
    Q, T, L = estrella_mk_ew()
    H, C, V, V3, ls_Q, ls_T = contar(Q, T, L)
    exigir((H, C, V, V3) == (6, 1, 0, 8), 'mk_ew_conteo', H, C, V, V3)
    for w, a in pares_pesos:
        d, info = matriz_teorema_I(5, 8, H, C, V3, V, w, a)
        exigir(info['ew'] == 1, 'mk_ew_sin_ew', info)
        nm = controlar(Q, T, L, d, w, a, info['c_ult'], info['unidadQ'], H, C, V, V3)
        tot_ideales += 1
        tot_mon += nm
    ramas['B4+ew'] += 1
    print(f"OK I estrella con ew {info}", flush=True)

    # (b) Teorema I sobre espacios aleatorios con H >= 2s + 2ew
    vistos = set()
    corolario = 0
    semilla = 0
    objetivo = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    while len(vistos) < objetivo and semilla < 200000:
        semilla += 1
        rng = random.Random(semilla)
        if semilla % 2:
            n = rng.randint(2, 7)
            m = rng.randint(3, 9)
            pesos_tipo = [rng.randint(1, 4), rng.randint(1, 4), rng.randint(3, 9),
                          rng.randint(0, 3), rng.randint(0, 2), rng.randint(0, 2)]
            Q, T, L = espacio_aleatorio(n, m, semilla, 4 * n * m, pesos_tipo)
        else:
            n = rng.randint(3, 9)
            m = rng.choice([6, 7, 7, 8, 8, 9, 9, 10, 11, 13])
            Q, T, L = espacio_estructurado(n, m, semilla)
        H, C, V, V3, ls_Q, ls_T = contar(Q, T, L)
        if C == 0 or V3 == 0:
            continue
        r, ew, c, v, rama = disposicion_B(n, m, H + 2 * C, V3, V)
        if conversiones_disponibles(r, ew, n // 2) < C:
            continue
        clave = (n, m, H, C, V, V3, tuple(sorted(ls_Q)), tuple(sorted(ls_T)))
        if clave in vistos:
            continue
        vistos.add(clave)
        if H >= 2 * (n // 2) + 2 * (n % 2):
            corolario += 1
        for w, a in pares_pesos:
            d, info = matriz_teorema_I(n, m, H, C, V3, V, w, a)
            nm = controlar(Q, T, L, d, w, a, info['c_ult'], info['unidadQ'], H, C, V, V3)
            tot_ideales += 1
            tot_mon += nm
        ramas[info['rama'] + ('+ew' if info['ew'] else '')] += 1
        print(f"OK I n={n} m={m} H={H} C={C} V={V} V3={V3} {info}", flush=True)

    print("\n--- RESUMEN ---")
    print(f"Ideales 3D completos verificados: {tot_ideales}")
    print(f"Monomios totales verificados:     {tot_mon}")
    print(f"Ramas del Teorema B usadas:       {dict(ramas)}")
    print(f"Casos del Teorema I (forma fina): {len(vistos)}; con H >= 2p + 2eps: {corolario}")


if __name__ == '__main__':
    main()
