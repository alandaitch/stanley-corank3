"""Control computacional del cubo de tres pesos sin rectas arcoiris.
Construye ideales 3D completos de 7 piezas sobre espacios lineales reales con
tres pesos enteros positivos arbitrarios w1 >= w2 >= w3 >= 1, probando:
  - rectas mixtas (2,1), (1,2) y (2,2) simultaneas en las tres parejas de colores,
  - exceso impar doble (y triple) simultaneo via Lema de Unidades Persistentes en Dos Caras,
  - casos con rectas monocromas de tamano >= 3 en Q3 y casos de rango < 3,
  - extension con rectas (1,3) (Teorema B) en (Q1, Q2) combinada con (2,2) en (Q1, Q3) y (Q2, Q3).
Un nucleo y tope de tiempo interno.
7 de diciembre de 2026. Antigravity, a pedido de Alan Daitch.
Ningun humano reviso este codigo.
"""
from collections import Counter
from itertools import accumulate, combinations, product
import signal

from control_tres_mas_uno import (
    cadenas_dprima,
    completar_rectas,
    construir_ideal_dprima,
    controlar_ideal,
    dilatar,
    distribute_nondecreasing,
    exigir,
    ideal_una_cara_T,
    ideal_unidad_persistente,
    opt_inactive_vec,
    split_active_pairs,
    verificar_espacio_lineal,
)


# ---------------------------------------------------------------------------
# 1. Ideales unitarios con unidades persistentes en una o dos caras
# ---------------------------------------------------------------------------

def ideal_persistente_dos_caras(m, ls, r_last, r_first):
    """Construye ideal unitario G^0 de D' (pisos en z = 0..k-1) tal que:
      - contiene (0, m-3-i, i) para 1 <= i <= 2*r_last   (p_ult(s) = 1 en pisos 1..2*r_last+1)
      - contiene (m-3-i, 0, i) para 1 <= i <= 2*r_first  (p_1(s) = 1 en pisos 1..2*r_first+1)
    Si r_last == r_first == 0, usa D' estandar (o vacio si rk < 3).
    """
    if m <= 2 or (ls and max(ls) == m):
        exigir(r_last == 0 and r_first == 0, 'pers_rango_bajo', m, r_last, r_first)
        return set()
    if r_last == 0 and r_first == 0:
        _, _, _, G = construir_ideal_dprima(m, ls, orden_cadenas='default')
        return G

    K, k, C = cadenas_dprima(m, ls)
    marcas = [1 + len(c) for c in C]
    libres_piso1 = m - 1 - sum(marcas)
    need_both = (r_last > 0 and r_first > 0)
    exigir(libres_piso1 >= (2 if need_both else 1), 'libres_piso1_insuf', m, libres_piso1, r_last, r_first)

    if need_both:
        fila = [(None, 1)] + [(i, marcas[i]) for i in range(len(C))] + [(None, 1)] * (libres_piso1 - 1)
    elif r_last > 0:
        fila = [(i, marcas[i]) for i in range(len(C))] + [(None, 1)] * libres_piso1
    else:
        fila = [(None, 1)] * libres_piso1 + [(i, marcas[i]) for i in range(len(C))]

    G = set()
    s_last = 2 * r_last + 1 if r_last > 0 else 0
    s_first = 2 * r_first + 1 if r_first > 0 else 0
    for s in range(1, k + 1):
        pi = [a for _, a in fila]
        exigir(sum(pi) == m - s and len(pi) >= 2, 'piso_2pers', m, s, pi)
        if s <= s_last:
            exigir(fila[-1][0] is None and fila[-1][1] == 1, 'falta_last', m, s, s_last, fila)
        if s <= s_first:
            exigir(fila[0][0] is None and fila[0][1] == 1, 'falta_first', m, s, s_first, fila)
        previo = 0
        for l in accumulate(pi[:-1]):
            G.update((x, y, s - 1) for x in range(m - s - l) for y in range(previo, l))
            previo = l
        if s == k:
            break
        afectados = [z for z, (i, _) in enumerate(fila) if i is not None and s in C[i]]
        if not afectados:
            # Elegir una unidad libre sin romper extremos todavia necesarios en s + 1
            prot_first = (s + 1 <= s_first)
            prot_last = (s + 1 <= s_last)
            cand = [z for z, (i, _) in enumerate(fila)
                    if i is None and not (prot_first and z == 0) and not (prot_last and z == len(fila) - 1)]
            exigir(len(cand) >= 1, 'sin_unidad_borrable', m, s, prot_first, prot_last, fila)
            del fila[cand[0]]
            continue
        nueva = []
        for z, (i, a) in enumerate(fila):
            if z not in afectados:
                nueva.append((i, a))
            else:
                nueva.append((i if a > 2 else None, a - 1))
                if z != afectados[-1]:
                    nueva.append((None, 1))
        fila = nueva

    for i in range(1, 2 * r_last + 1):
        exigir((0, m - 3 - i, i) in G, 'contacto_last', m, i)
    for i in range(1, 2 * r_first + 1):
        exigir((m - 3 - i, 0, i) in G, 'contacto_first', m, i)
    return G


# ---------------------------------------------------------------------------
# 2. Constructor de rebajas 2D para RESULTADO / CUATRO / IMPARES y Teorema B
# ---------------------------------------------------------------------------

def rebajas_dos_mas_dos(n, m, H, V, C, w, a):
    """Devuelve (d[j][i], r_exceso) para una cuadricula n x m con w >= a y
    rectas mixtas de tipos (2,1), (1,2), (2,2) (RESULTADO, CUATRO e IMPARES).
    """
    p, t = n // 2, m // 2
    d = [[0] * m for _ in range(n)]

    # Caso exceso impar (IMPARES.md)
    if C > p * t:
        exigir(n % 2 == 1 and m % 2 == 1, 'exceso_no_impar', n, m, C)
        r = C - p * t
        exigir(H + 2 * r <= p and V + 2 * r <= t, 'cotas_impares', H, V, r, p, t)
        # Columna 0: V flechas verticales en filas pares 0, 2, ..., 2*(V-1)
        for idx in range(V):
            d[0][2 * idx] = a
        # Pares (2k+1, 2k+2) para k = 0..p-1:
        # Fila 0: H + 2*r horizontales en los primeros pares
        for k in range(H + 2 * r):
            d[2 * k + 1][0] = w
        # Filas 1..2t: t cuadrados en cada par
        for k in range(p):
            for u in range(t):
                r_top = 1 + 2 * u
                d[2 * k + 1][r_top] = w + a
                d[2 * k + 2][r_top] = a
                d[2 * k + 1][r_top + 1] = w
                d[2 * k + 2][r_top + 1] = 0
        # Ultimo par (2p-1, 2p): en filas 2, 4, ..., 2r reemplazar (w, 0) -> (w+a, a)
        for u in range(1, r + 1):
            d[2 * p - 1][2 * u] = w + a
            d[2 * p][2 * u] = a
        return d, r

    # Caso C <= p*t (RESULTADO.md / CUATRO.md)
    exigir(H + 2 * C <= m * p and V + 2 * C <= n * t and H + V + 2 * C <= (n * m) // 2,
           'cotas_cuatro', n, m, H, V, C)
    # Distribuir C cuadrados en los p pares (0 <= c_k <= t)
    c_par = [0] * p
    rem_c = C
    for k in range(p):
        add = min(t, rem_c)
        c_par[k] = add
        rem_c -= add
    exigir(rem_c == 0, 'rem_c')

    # Prefijos l_k = m - 2*c_par[k]: distribuir H horizontales (1 primero a pares con l_k impar)
    h_par = [0] * p
    rem_h = H
    for k in range(p):
        lk = m - 2 * c_par[k]
        if rem_h > 0 and lk > 0 and lk % 2 == 1:
            h_par[k] = 1
            rem_h -= 1
    for k in range(p):
        lk = m - 2 * c_par[k]
        add = min(lk - h_par[k], rem_h)
        h_par[k] += add
        rem_h -= add
    exigir(rem_h == 0, 'rem_h')

    v_slots = []
    for k in range(p):
        ck = c_par[k]
        lk = m - 2 * ck
        hk = h_par[k]
        # Cuadrados al pie del par (filas lk .. m-1)
        for u in range(ck):
            row = lk + 2 * u
            d[2 * k][row] = w + a
            d[2 * k + 1][row] = a
            d[2 * k][row + 1] = w
            d[2 * k + 1][row + 1] = 0
        # Horizontales al pie del prefijo (filas lk - hk .. lk - 1)
        for row in range(lk - hk, lk):
            d[2 * k][row] = w
            d[2 * k + 1][row] = 0
        # Verticales disponibles
        for row in range(0, lk - hk - 1, 2):
            v_slots.append((2 * k, row))
        eff_r = (lk - hk) + (1 if hk >= 1 else 0)
        for row in range(0, eff_r - 1, 2):
            v_slots.append((2 * k + 1, row))
    if n % 2 == 1:
        for row in range(0, m - 1, 2):
            v_slots.append((n - 1, row))

    exigir(len(v_slots) >= V, 'v_cap_cuatro', len(v_slots), V)
    for col, row in v_slots[:V]:
        exigir(d[col][row] == 0, 'slot_cuatro', col, row)
        d[col][row] = a
    return d, 0


def rebajas_teorema_B(n, m, H, V3, V, w, a):
    """Devuelve (d[j][i], ew, c_last) para el Teorema B de TRES_MAS_UNO.md."""
    q, d_mod = divmod(m, 3)
    p, eps = divmod(n, 2)
    ew = 0
    if H == 0:
        r = [0] * p
    elif d_mod == 0:
        if H >= 3 * p:
            r = [3] * p
            rem = H - 3 * p
            for i in range(p):
                add = min((m - 3) // 3, rem // 3) * 3
                r[i] += add; rem -= add
            if rem > 0:
                for i in range(p):
                    if r[i] + rem <= m:
                        r[i] += rem; rem = 0; break
            r.sort(reverse=True)
        else:
            n_inact_pack = n - 2 * ((H + m - 1) // m)
            if m % 2 == 1 and V3 < n_inact_pack:
                if H < p:
                    r = [1] * H + [0] * (p - H)
                else:
                    r = [1] * p
                    rem = H - p
                    for i in range(p):
                        if rem >= 2: r[i] += 2; rem -= 2
                    if rem == 1:
                        for i in range(p):
                            if r[i] == 1: r[i] += 1; rem = 0; break
                    r.sort(reverse=True)
            else:
                r = [0] * p
                rem = H
                for i in range(p):
                    add = min(m, (rem // 3) * 3)
                    r[i] += add; rem -= add
                if rem > 0:
                    for i in range(p):
                        if r[i] + rem <= m:
                            r[i] += rem; rem = 0; break
                r.sort(reverse=True)
    else:
        if H >= p:
            R = max(0, H - p * d_mod)
            if eps == 1 and R >= 1 and V3 > n * q - (2 * R + 2) // 3:
                ew = 1
            H_eff = H - ew
            r = [1] * p
            rem = H_eff - p
            if d_mod == 2:
                for i in range(p):
                    if rem > 0 and r[i] < 2:
                        r[i] += 1; rem -= 1
            for i in range(p):
                add = min((m - r[i]) // 3, rem // 3) * 3
                r[i] += add; rem -= add
            if rem > 0:
                for i in range(p):
                    if r[i] + rem <= m:
                        r[i] += rem; rem = 0; break
            r.sort(reverse=True)
        else:
            r = [1] * H + [0] * (p - H)

    free_h, zb, hw = [], [], []
    for k, rk in enumerate(r):
        free_h.append(m - rk); zb.append(False); hw.append(m - rk if rk > 0 else m)
        free_h.append(m - rk)
        zflag = (rk > 0) and not (ew == 1 and k == p - 1 and rk == 1)
        zb.append(zflag)
        hw.append(m - 1 if (ew == 1 and k == p - 1) else m)
    if eps == 1:
        free_h.append(m); zb.append(False); hw.append(m)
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
                B = K_opt * n_inact; A = V3 - B
                Pcaps = [min(C_list[k], 2 * K_opt + 1) for k in range(s)]
            elif V3 <= n_inact * q + cap_act_K:
                A = cap_act_K; B = V3 - A
                Pcaps = [min(C_list[k], 2 * K_opt + 1) for k in range(s)]
            else:
                B = n_inact * q; A = V3 - B
                Pcaps = C_list
            S = distribute_nondecreasing(Pcaps, A)
            c = split_active_pairs(l_list, zb_pair, S) + opt_inactive_vec(m, n_inact, B)

    def calc_req(c_arr):
        return [j for j in range(1, n) if c_arr[j - 1] > c_arr[j] and 3 * c_arr[j] < hw[j]]

    req_cols = calc_req(c)
    if len(req_cols) > V:
        c = sorted(c)
        req_cols = calc_req(c)
    v_caps = [(eff_h[j] - 3 * c[j]) // 2 for j in range(n)]
    v = [0] * n
    rem_v = V
    for j in req_cols:
        v[j] = 1; rem_v -= 1
    for j in range(n):
        add = min(v_caps[j] - v[j], rem_v)
        v[j] += add; rem_v -= add
    exigir(rem_v == 0, 'rem_v_cubo_B')

    d = [[0] * m for _ in range(n)]
    for k, rk in enumerate(r):
        for row in range(m - rk, m):
            d[2 * k][row] = w
    if ew == 1:
        d[n - 2][m - 1] = w
    for j in range(n):
        row = 0
        for _ in range(c[j]):
            d[j][row] = 2 * a
            d[j][row + 1] = a
            row += 3
        for _ in range(v[j]):
            d[j][row] = a
            row += 2
    return d, ew, c[-1]


# ---------------------------------------------------------------------------
# 3. Constructor 3D del Cubo de Tres Pesos (7 piezas)
# ---------------------------------------------------------------------------

def construir_cubo_tres(Q1, Q2, Q3, rectas, w1, w2, w3):
    """Construye el ideal 3D completo de 7 piezas para w1 >= w2 >= w3 >= 1 sin rectas arcoiris."""
    exigir(w1 >= w2 >= w3 >= 1, 'orden_pesos_cubo', w1, w2, w3)
    n1, n2, n3 = len(Q1), len(Q2), len(Q3)
    S1, S2, S3 = set(Q1), set(Q2), set(Q3)
    cnt12 = Counter()
    cnt13 = Counter()
    cnt23 = Counter()
    for F in rectas:
        c1, c2, c3 = len(F & S1), len(F & S2), len(F & S3)
        exigir(not (c1 > 0 and c2 > 0 and c3 > 0), 'recta_arcoiris', F)
        if c1 > 0 and c2 > 0 and c1 + c2 >= 3:
            cnt12[(c1, c2)] += 1
        elif c1 > 0 and c3 > 0 and c1 + c3 >= 3:
            cnt13[(c1, c3)] += 1
        elif c2 > 0 and c3 > 0 and c2 + c3 >= 3:
            cnt23[(c2, c3)] += 1

    # Validar tipos permitidos
    # En (Q1, Q2): o bien (2,1)+(1,2)+(2,2), o bien (1,3)+(2,1)+(1,2) (Teorema B!)
    usa_B_12 = cnt12[(1, 3)] > 0
    if usa_B_12:
        exigir(set(cnt12.keys()).issubset({(1, 3), (2, 1), (1, 2)}), 'tipos_12_B', cnt12)
        d12, ew12, c_last12 = rebajas_teorema_B(n1, n2, cnt12[(2, 1)], cnt12[(1, 3)], cnt12[(1, 2)], w1, w2)
        r12 = 0
    else:
        exigir(set(cnt12.keys()).issubset({(2, 1), (1, 2), (2, 2)}), 'tipos_12', cnt12)
        d12, r12 = rebajas_dos_mas_dos(n1, n2, cnt12[(2, 1)], cnt12[(1, 2)], cnt12[(2, 2)], w1, w2)
        ew12, c_last12 = 0, 0

    exigir(set(cnt13.keys()).issubset({(2, 1), (1, 2), (2, 2)}), 'tipos_13', cnt13)
    exigir(set(cnt23.keys()).issubset({(2, 1), (1, 2), (2, 2)}), 'tipos_23', cnt23)
    d13, r13 = rebajas_dos_mas_dos(n1, n3, cnt13[(2, 1)], cnt13[(1, 2)], cnt13[(2, 2)], w1, w3)
    d23, r23 = rebajas_dos_mas_dos(n2, n3, cnt23[(2, 1)], cnt23[(1, 2)], cnt23[(2, 2)], w2, w3)

    ls1 = [len(F & S1) for F in rectas if len(F & S1) >= 2]
    ls2 = [len(F & S2) for F in rectas if len(F & S2) >= 2]
    ls3 = [len(F & S3) for F in rectas if len(F & S3) >= 2]

    # Pieza exterior Q1: solo pide (n1-3, 0, 0) si ew12 == 1!
    if n1 <= 2 or (ls1 and max(ls1) == n1):
        exigir(ew12 == 0, 'ew12_rango_Q1')
        G1_0 = set()
    elif ew12 == 1:
        G1_0 = ideal_unidad_persistente(n1, ls1, pos='first')
    else:
        _, _, _, G1_0 = construir_ideal_dprima(n1, ls1, orden_cadenas='default')

    # Pieza exterior Q2:
    # - Si usa_B_12: Piece 12 (sobre (x,y), altura z) necesita evitar (0, 3b, n2-3-3b) en x0=0!
    #   ideal_una_cara_T evita (0, n2-3-3b, 3b); permutando (x, y, z) -> (x, z, y) evita (0, 3b, n2-3-3b)!
    # - Si r12 > 0: Piece 12 necesita (0, i, n2-3-i) para 1 <= i <= 2*r12 en x0=0!
    #   ideal_persistente_dos_caras da (0, n2-3-i, i); permutando (x, y, z) -> (x, z, y) da (0, i, n2-3-i)!
    if usa_B_12:
        G2_raw, _ = ideal_una_cara_T(n2, ls2, c_last12)
        G2_0 = {(x, z, y) for x, y, z in G2_raw}
    else:
        G2_raw = ideal_persistente_dos_caras(n2, ls2, r_last=r12, r_first=0)
        G2_0 = {(x, z, y) for x, y, z in G2_raw}

    # Pieza exterior Q3:
    # - Piece 13 necesita (0, n3-3-k, k) para 1 <= k <= 2*r13 -> r_last = r13!
    # - Piece 23 necesita (n3-3-k, 0, k) para 1 <= k <= 2*r23 -> r_first = r23!
    G3_0 = ideal_persistente_dos_caras(n3, ls3, r_last=r13, r_first=r23)

    G1 = dilatar(G1_0, w1)
    G2 = dilatar(G2_0, w2)
    G3 = dilatar(G3_0, w3)
    W1, W2, W3 = n1 * w1, n2 * w2, n3 * w3

    G = set()
    # Pieza 0: Caja central [0, W1) x [0, W2) x [0, W3)
    for x in range(W1):
        for y in range(W2):
            for z in range(W3):
                G.add((x, y, z))
    # Pieza 12: sobre (x, y), altura en z desde W3
    for j in range(n1):
        for i in range(n2):
            h = (n1 - 1 - j) * w1 + (n2 - 1 - i) * w2 - d12[j][i]
            exigir(h >= 0, 'h12_neg', j, i, h)
            for x in range(j * w1, (j + 1) * w1):
                for y in range(i * w2, (i + 1) * w2):
                    for dz in range(h):
                        G.add((x, y, W3 + dz))
    # Pieza 13: sobre (x, z), altura en y desde W2
    for j in range(n1):
        for k in range(n3):
            h = (n1 - 1 - j) * w1 + (n3 - 1 - k) * w3 - d13[j][k]
            exigir(h >= 0, 'h13_neg', j, k, h)
            for x in range(j * w1, (j + 1) * w1):
                for z in range(k * w3, (k + 1) * w3):
                    for dy in range(h):
                        G.add((x, W2 + dy, z))
    # Pieza 23: sobre (y, z), altura en x desde W1
    for i in range(n2):
        for k in range(n3):
            h = (n2 - 1 - i) * w2 + (n3 - 1 - k) * w3 - d23[i][k]
            exigir(h >= 0, 'h23_neg', i, k, h)
            for y in range(i * w2, (i + 1) * w2):
                for z in range(k * w3, (k + 1) * w3):
                    for dx in range(h):
                        G.add((W1 + dx, y, z))
    # Piezas exteriores
    G |= {(x, y + W2, z + W3) for x, y, z in G1}
    G |= {(x + W1, y, z + W3) for x, y, z in G2}
    G |= {(x + W1, y + W2, z) for x, y, z in G3}

    return G, {'r12': r12, 'r13': r13, 'r23': r23, 'usa_B_12': usa_B_12, 'ew12': ew12,
               'c12': dict(cnt12), 'c13': dict(cnt13), 'c23': dict(cnt23)}


# ---------------------------------------------------------------------------
# 4. Casos de prueba reales
# ---------------------------------------------------------------------------

def armar_casos_cubo():
    casos = []

    # Caso 1: TRIPLE EXCESO IMPAR SIMULTANEO (n1=n2=n3=5, C12=C13=C23=5, r12=r13=r23=1!)
    Q1 = [f'a{i}' for i in range(5)]
    Q2 = [f'b{i}' for i in range(5)]
    Q3 = [f'c{i}' for i in range(5)]
    bloques1 = []
    for x in range(5):
        # (Q1, Q2): h=1, i=2, j=4 -> Q1 diff 1, Q2 diff 2
        bloques1.append([Q1[x], Q1[(x + 1) % 5], Q2[(x + 2) % 5], Q2[(x + 4) % 5]])
        # (Q1, Q3): h=2, i=3, j=4 -> Q1 diff 2, Q3 diff 1
        bloques1.append([Q1[x], Q1[(x + 2) % 5], Q3[(x + 3) % 5], Q3[(x + 4) % 5]])
        # (Q2, Q3): h=1, i=2, j=4 -> Q2 diff 1, Q3 diff 2
        bloques1.append([Q2[x], Q2[(x + 1) % 5], Q3[(x + 2) % 5], Q3[(x + 4) % 5]])
    L1 = completar_rectas(Q1 + Q2 + Q3, bloques1)
    casos.append(('Cubo_triple_exceso_5x5x5', Q1, Q2, Q3, L1, [(1, 1, 1), (3, 2, 1), (5, 3, 2)]))

    # Caso 2: Todos los 9 tipos mixtos ((2,1),(1,2),(2,2) en las 3 parejas) + rectas monocromas de 3 y 4!
    Q1 = [f'a{i}' for i in range(6)]
    Q2 = [f'b{i}' for i in range(6)]
    Q3 = [f'c{i}' for i in range(6)]
    bloques2 = [
        # Monocromas grandes (tamano 4 en Q1, tamano 3 en Q2 y Q3!)
        ['a0', 'a1', 'a2', 'a3'],
        ['b0', 'b1', 'b2'], ['b3', 'b4', 'b5'],
        ['c0', 'c1', 'c2'], ['c3', 'c4', 'c5'],
        # (Q1, Q2): cuadrado + (2,1) + (1,2)
        ['a4', 'a5', 'b0', 'b3'], ['a0', 'a4', 'b1'], ['a1', 'b2', 'b4'],
        # (Q1, Q3): cuadrado + (2,1) + (1,2)
        ['a0', 'a5', 'c0', 'c3'], ['a2', 'a4', 'c1'], ['a3', 'c2', 'c4'],
        # (Q2, Q3): cuadrado + (2,1) + (1,2)
        ['b1', 'b5', 'c1', 'c5'], ['b0', 'b4', 'c0'], ['b2', 'c0', 'c4'],
    ]
    L2 = completar_rectas(Q1 + Q2 + Q3, bloques2)
    casos.append(('Cubo_9_tipos_y_mono_6x6x6', Q1, Q2, Q3, L2, [(1, 1, 1), (4, 3, 2), (5, 3, 2)]))

    # Caso 3: Doble exceso impar en Q3 CON rectas monocromas de tamano 3 en Q3! (n1=n2=5, n3=9, r13=r23=1!)
    # En Q3 (9 pts = Z_9): diffs {1, 2} en (Q1, Q3) (C13 = 9 = 2*4 + 1 -> r13 = 1!),
    #   Wait: con n1=5 (p1=2), n3=9 (t=4): p1*t + 1 = 9 cuadrados!
    #   Para 9 cuadrados ciclicos en Z_9 con Q1 de tamano 5 (10 pares = 2 ciclos de 5):
    #   Mejor: n1=5, n2=5, n3=7 (t=3): p1*t + 1 = 7 cuadrados -> 7 pares de Q1 (en K5 hay 10 pares, 3 de ellos sobran,
    #   no es ciclico en 5!).
    #   ¡AUN MAS LIMPIO: n1=n2=n3=9 con r13=1, r23=1 (9 cuadrados de cada uno? No, p*t=16 -> 17 cuadrados!)
    #   Usando sistema(2) de control_impares: m=9, 2 giros -> 18 cuadrados (r=2!), y quedan 9 ternas monocromas en Q3!
    #   Con 9 puntos en cada color: diffs en K9 son {1, 2, 3, 4}:
    #     - (Q1, Q3): usa 2 diffs de Q3 (ej {1, 2}) -> 18 cuadrados (r13 = 2!)
    #     - (Q2, Q3): usa 1 diff de Q3? Con 1 diff son 9 <= 16 (sin exceso).
    #     - Para AMBOS r13 >= 1 y r23 >= 1 en n3=9 con ternas en Q3:
    #       17 + 17 = 34 pares de K9 (max 36 -> quedan solo 2 pares, no alcanza para terna!).
    #     - Con n1=5, n2=5, n3=9: p1=p2=2, t=4 -> C13 = 9, C23 = 9 -> 18 pares de K9 (quedan 18 pares = 6 ternas en Q3!!)!
    #   Construyamos n1=5, n2=5, n3=9 con C13 = 9 (r13=1), C23 = 9 (r23=1) y 3 ternas monocromas en Q3!
    #   En Q1 (5 pts, K5): elegir 9 aristas (todo K5 menos 1 arista {a3, a4})!
    #     Grados en Q1: a0:4, a1:4, a2:4, a3:3, a4:3.
    #   En Q3 (9 pts = Z_9): 9 aristas de diff 1 = C_9 para (Q1, Q3), 9 aristas de diff 2 para (Q2, Q3),
    #   y 3 ternas monocromas de diff 3: {c0, c3, c6}, {c1, c4, c7}, {c2, c5, c8}!!
    #   Solo hay que emparejar las 9 aristas de K5\{a3,a4} con las 9 aristas de diff 1 de Z_9 sin repetir pares cruzados!
    #   Un mini-backtracking deterministico halla el emparejamiento al instante:
    Q1_3 = [f'a{i}' for i in range(5)]
    Q2_3 = [f'b{i}' for i in range(5)]
    Q3_3 = [f'c{i}' for i in range(9)]
    aristas_K5 = [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (3, 4)]
    exigir(len(aristas_K5) == 9, 'aristas_K5')

    def emparejar_9(aristas_Q, aristas_C):
        usados = set()
        sol = [None] * 9
        def bt(idx):
            if idx == 9:
                return True
            u, v = aristas_Q[idx]
            for j in range(9):
                if sol[j] is not None:
                    continue
                x, y = aristas_C[j]
                pares = ((u, x), (u, y), (v, x), (v, y))
                if any(p in usados for p in pares):
                    continue
                for p in pares: usados.add(p)
                sol[j] = (u, v)
                if bt(idx + 1):
                    return True
                sol[j] = None
                for p in pares: usados.remove(p)
            return False
        exigir(bt(0), 'emparejar_9_fallo')
        return sol

    aristas_c1 = [(i, (i + 1) % 9) for i in range(9)]
    aristas_c2 = [(i, (i + 2) % 9) for i in range(9)]
    sol13 = emparejar_9(aristas_K5, aristas_c1)
    sol23 = emparejar_9(aristas_K5, aristas_c2)
    bloques3 = [
        # 3 ternas monocromas de diff 3 en Q3! (asi J(Q3) >= 1, D' tiene cadenas reales!)
        [Q3_3[0], Q3_3[3], Q3_3[6]],
        [Q3_3[1], Q3_3[4], Q3_3[7]],
        [Q3_3[2], Q3_3[5], Q3_3[8]],
        # Ademas 1 terna (2,1) en (Q1, Q2) usando la arista libre {a3, a4}!
        [Q1_3[3], Q1_3[4], Q2_3[0]],
    ]
    for j in range(9):
        u, v = sol13[j]
        x, y = aristas_c1[j]
        bloques3.append([Q1_3[u], Q1_3[v], Q3_3[x], Q3_3[y]])
        u2, v2 = sol23[j]
        x2, y2 = aristas_c2[j]
        bloques3.append([Q2_3[u2], Q2_3[v2], Q3_3[x2], Q3_3[y2]])
    L3 = completar_rectas(Q1_3 + Q2_3 + Q3_3, bloques3)
    casos.append(('Cubo_2exceso_con_J1_5x5x9', Q1_3, Q2_3, Q3_3, L3, [(1, 1, 1), (3, 2, 1)]))

    # Caso 4: Extension con Teorema B ((1,3) + ew=1 en (Q1, Q2)) + doble exceso impar en Q3!
    # Q1: 3 pts (ew12=1!), Q2: 11 pts (B4 ew=1 con 9 ternas (1,3) y 3 pares (2,1), igual que B-2!),
    # Q3: 5 pts con exceso impar en (Q2, Q3) (C23 = 11 = 5*2 + 1? No, n2=11, n3=5 -> p2=5, t3=2 -> C23=11 -> r23=1!)
    # Mas compacto y rapidisimo: Q1=3 pts, Q2=7 pts (B0/B4 sin ew o con Fano: V3=4), Q3=5 pts (C23=7? p2=3, t3=2 -> C23=7 -> r23=1!)
    # Mejor aun: Q1=3 pts, Q2=7 pts (4 ternas (1,3) de Fano en (Q1, Q2) + 2 pares (2,1)), Q3=5 pts con cuadrados y ternas en (Q1,Q3) y (Q2,Q3)!
    # Y ademas un caso con ew12 = 1 real: Q1=7 pts, Q2=7 pts (Fano + ciclicos = B_B4_ew1_r1_7x7!), Q3=3 pts (con (2,1), (1,2), (2,2))!
    Q1_4 = [f'a{i}' for i in range(7)]
    Q2_4 = [f'b{i}' for i in range(7)]
    Q3_4 = [f'c{i}' for i in range(3)]
    bloques4 = []
    # (Q1, Q2) = Fano + 14 pares ciclicos -> ew12 = 1 Y c_last12 = 2!
    for i in range(7):
        bloques4.append([Q1_4[i], Q2_4[i], Q2_4[(i + 1) % 7], Q2_4[(i + 3) % 7]])
    for k in range(7):
        bloques4.append([Q1_4[(k + 1) % 7], Q1_4[(k + 2) % 7], Q2_4[k]])
        bloques4.append([Q1_4[(k + 3) % 7], Q1_4[(k + 5) % 7], Q2_4[k]])
    # En Q1 quedan libres los 7 pares de diff 3: {(i, i+3 mod 7)}!
    # Usar 3 de ellos en (Q1, Q3) con cuadrados y ternas:
    bloques4.append([Q1_4[0], Q1_4[3], Q3_4[0], Q3_4[1]])
    bloques4.append([Q1_4[1], Q1_4[4], Q3_4[2]])
    bloques4.append([Q1_4[2], Q3_4[0], Q3_4[2]])
    # En (Q2, Q3): ternas (1,2) usando pares de Q3 (todos los pares de Q2 ya estan en Fano!)
    bloques4.append([Q2_4[0], Q3_4[1], Q3_4[2]])
    L4 = completar_rectas(Q1_4 + Q2_4 + Q3_4, bloques4)
    casos.append(('Cubo_ext_ThmB_ew1_7x7x3', Q1_4, Q2_4, Q3_4, L4, [(1, 1, 1), (3, 2, 1)]))

    # Caso 5: Casos de rango < 3 en uno o varios colores (n1=3 colineal, n2=2, n3=3 colineal)
    Q1_5 = ['a0', 'a1', 'a2']
    Q2_5 = ['b0', 'b1']
    Q3_5 = ['c0', 'c1', 'c2']
    L5 = completar_rectas(Q1_5 + Q2_5 + Q3_5, [
        ['a0', 'a1', 'a2'],
        ['c0', 'c1', 'c2'],
        ['a0', 'b0', 'b1'],
        ['b0', 'b1', 'c0'],  # espera: {b0, b1} repetido! Cambiar a:
    ][:0])
    L5 = completar_rectas(Q1_5 + Q2_5 + Q3_5, [
        ['a0', 'a1', 'a2'],
        ['c0', 'c1', 'c2'],
        ['a0', 'b0', 'b1'],
    ])
    casos.append(('Cubo_rango2_3x2x3', Q1_5, Q2_5, Q3_5, L5, [(5, 3, 2), (2, 2, 1)]))

    # Caso 6: n1=1, n2=4, n3=4 con cuadrados en (Q2, Q3) y ternas en (Q1, Q2) y (Q1, Q3)
    Q1_6 = ['a0']
    Q2_6 = [f'b{i}' for i in range(4)]
    Q3_6 = [f'c{i}' for i in range(4)]
    L6 = completar_rectas(Q1_6 + Q2_6 + Q3_6, [
        ['a0', 'b0', 'b1'], ['a0', 'b2', 'b3'],
        ['a0', 'c0', 'c1'], ['a0', 'c2', 'c3'],
        ['b0', 'b2', 'c0', 'c2'], ['b1', 'b3', 'c1'],
        ['b0', 'b3', 'c3'], ['b1', 'c0', 'c3'],
    ])
    casos.append(('Cubo_n1_1_1x4x4', Q1_6, Q2_6, Q3_6, L6, [(7, 4, 3), (3, 2, 1)]))

    # Caso 7: Doble exceso impar ASIMETRICO (r13 = 2, r23 = 1) con J(Q3) >= 1 (n1=9, n2=5, n3=9)!
    # En Z_9: 2 giros de cuadrados para (Q1, Q3) (C13 = 18 = 4*4 + 2 -> r13 = 2),
    # 1 ciclo de 9 cuadrados para (Q2, Q3) (C23 = 9 = 2*4 + 1 -> r23 = 1),
    # y 3 ternas monocromas de diff 3 en Q3 ({0,3,6},{1,4,7},{2,5,8})!
    Q1_7 = [f'a{i}' for i in range(9)]
    Q2_7 = [f'b{i}' for i in range(5)]
    Q3_7 = [f'c{i}' for i in range(9)]
    # Buscar 2 giros (h, i, j) en Z_9 usando diffs de Q3 en {1, 2, 4} (dejando 3 libre para ternas y 1 diff para Q2!)
    opts9 = []
    for h in range(1, 5):
        for i, j in combinations(range(1, 9), 2):
            delta = {i, j, (i - h) % 9, (j - h) % 9}
            b_diff = min(j - i, 9 - (j - i))
            if 0 not in delta and len(delta) == 4 and b_diff != 3:
                opts9.append((h, i, j, delta, b_diff))
    par_giros = None
    for idx_a, (h1, i1, j1, d1, b1) in enumerate(opts9):
        for h2, i2, j2, d2, b2 in opts9[idx_a + 1:]:
            if h1 != h2 and b1 != b2 and d1.isdisjoint(d2):
                par_giros = ((h1, i1, j1, b1), (h2, i2, j2, b2))
                break
        if par_giros:
            break
    exigir(par_giros is not None, 'giros_9_no_hallados')
    (h1, i1, j1, b1), (h2, i2, j2, b2) = par_giros
    b_libre = next(d for d in (1, 2, 4) if d not in (b1, b2))
    aristas_c_lib = [(x, (x + b_libre) % 9) for x in range(9)]
    sol23_7 = emparejar_9(aristas_K5, aristas_c_lib)
    bloques7 = [
        [Q3_7[0], Q3_7[3], Q3_7[6]],
        [Q3_7[1], Q3_7[4], Q3_7[7]],
        [Q3_7[2], Q3_7[5], Q3_7[8]],
    ]
    for h, ii, jj in ((h1, i1, j1), (h2, i2, j2)):
        for x in range(9):
            bloques7.append([Q1_7[x], Q1_7[(x + h) % 9], Q3_7[(x + ii) % 9], Q3_7[(x + jj) % 9]])
    for idx in range(9):
        u, v = sol23_7[idx]
        x, y = aristas_c_lib[idx]
        bloques7.append([Q2_7[u], Q2_7[v], Q3_7[x], Q3_7[y]])
    L7 = completar_rectas(Q1_7 + Q2_7 + Q3_7, bloques7)
    casos.append(('Cubo_2exc_asim_r2r1_9x5x9', Q1_7, Q2_7, Q3_7, L7, [(1, 1, 1), (3, 2, 1)]))

    return casos


def main():
    signal.alarm(90)
    casos = armar_casos_cubo()
    tot_ideales = 0
    tot_monomios = 0
    for nombre, Q1, Q2, Q3, L, ternas_pesos in casos:
        verificar_espacio_lineal(Q1 + Q2 + Q3, L)
        for w1, w2, w3 in ternas_pesos:
            pesos = {p: w1 for p in Q1}
            pesos.update({p: w2 for p in Q2})
            pesos.update({p: w3 for p in Q3})
            G, info = construir_cubo_tres(Q1, Q2, Q3, L, w1, w2, w3)
            nm = controlar_ideal(G, pesos, L)
            tot_ideales += 1
            tot_monomios += nm
        print(f"OK {nombre:28s} | {info}", flush=True)

    print("\n--- RESUMEN CUBO TRES PESOS ---")
    print(f"Ideales 3D completos verificados: {tot_ideales}")
    print(f"Monomios totales verificados:     {tot_monomios}")


if __name__ == '__main__':
    main()
