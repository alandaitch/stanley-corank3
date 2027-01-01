"""Control computacional de Stanley con dos pesos y rectas mixtas (3,1)+(2,1)+(1,2) o (1,3)+(2,1)+(1,2).
Construye ideales 3D completos sobre espacios lineales reales y verifica:
  - cierre por divisores,
  - pureza en grado M - 3,
  - funcion de Hilbert exacta por incidencias reales,
  - todas las ramas del Lema de Dos Caras, Lema de Unidad Persistente, Teorema A y Teorema B,
  - cara heredada de COLORES.md para todos los casos del Teorema B.
Un nucleo y tope de tiempo interno.
7 de diciembre de 2026. Antigravity, a pedido de Alan Daitch.
Ningun humano reviso este codigo.
"""
from collections import Counter
from itertools import accumulate, combinations, product
import signal
import sys


def exigir(ok, *ctx):
    if not ok:
        raise AssertionError(ctx)


# ---------------------------------------------------------------------------
# 1. Verificador independiente de ideal puro + serie de Hilbert por incidencias
# ---------------------------------------------------------------------------

def controlar_ideal(G, pesos, rectas):
    """Verifica cierre por divisores, pureza en M - 3 y serie de Hilbert exacta."""
    M = sum(pesos.values())
    hist = Counter()
    for x, y, z in G:
        exigir((x == 0 or (x - 1, y, z) in G)
               and (y == 0 or (x, y - 1, z) in G)
               and (z == 0 or (x, y, z - 1) in G),
               'cierre', x, y, z)
        deg = x + y + z
        exigir(deg <= M - 3 and (
            deg == M - 3
            or (x + 1, y, z) in G
            or (x, y + 1, z) in G
            or (x, y, z + 1) in G
        ), 'pureza', x, y, z, M)
        hist[deg] += 1

    masas, grados = Counter(), Counter()
    for F in rectas:
        S = F.intersection(pesos)
        if len(S) >= 2:
            masas[sum(pesos[p] for p in S)] += 1
            grados.update(S)
    esperado = Counter({0: 1})
    for m_val, c in masas.items():
        esperado[M - m_val] -= c
    for p, g in grados.items():
        esperado[M - pesos[p]] += g - 1

    for d in range(M - 2):
        obs = hist[d] - 3 * hist[d - 1] + 3 * hist[d - 2] - hist[d - 3]
        exigir(obs == esperado[d], 'hilbert', d, obs, esperado[d])
    return len(G)


def verificar_espacio_lineal(P, rectas):
    """Verifica que (P, rectas) es un espacio lineal simple (todo par en una unica recta)."""
    n = len(P)
    Pset = set(P)
    pares = Counter()
    for F in rectas:
        exigir(len(F) >= 2 and F.issubset(Pset), 'recta_invalida', F)
        for a, b in combinations(F, 2):
            pares[frozenset((a, b))] += 1
    exigir(len(pares) == n * (n - 1) // 2 and set(pares.values()) == {1},
           'no_espacio_lineal', len(pares), n * (n - 1) // 2)


def completar_rectas(P, rectas_grandes):
    """Completa un conjunto de rectas (>=3 puntos, interseccion <=1) con todas las rectas de 2 puntos."""
    cubiertos = set()
    L = []
    for F in rectas_grandes:
        fs = frozenset(F)
        if len(fs) >= 3:
            for a, b in combinations(fs, 2):
                par = frozenset((a, b))
                exigir(par not in cubiertos, 'par_duplicado', par)
                cubiertos.add(par)
            L.append(fs)
    for a, b in combinations(P, 2):
        par = frozenset((a, b))
        if par not in cubiertos:
            L.append(par)
    verificar_espacio_lineal(P, L)
    return L


# ---------------------------------------------------------------------------
# 2. D', Lema de Dos Caras y Lema de Unidad Persistente
# ---------------------------------------------------------------------------

def cadenas_dprima(W, ls):
    """Ejecuta D' sobre las longitudes de rectas ls (>=2) de un matroide simple de rango 3."""
    K = max(ls)
    k = W - K
    resto = sorted(ls, reverse=True)[1:]
    if not resto or max(resto) <= 2:
        return K, k, []
    R = [sum(max(0, z - 1 - i) for z in resto) for i in range(1, max(resto) - 1)]
    need = R.copy()
    libres = list(range(1, k)) + [k] * K
    salida = []
    while any(need):
        p = len(need)
        exigir(len(libres) > p, 'filas_dprima', W, K, p)
        oferta = [min(k, libres[-1 - p] + p - i) for i in range(1, p + 1)]
        idx = next((i for i in range(p) if need[i] < oferta[i]), p)
        pagado = oferta[:idx] + [a for a in need[idx:] if a]
        if idx:
            del libres[-idx - 1:]
        for i in range(idx, p):
            if need[i]:
                for _ in range(2 if i == 0 else 1):
                    libres.remove(next(x for x in libres if x >= need[i]))
        need = [need[i] - oferta[i] for i in range(idx)]
        salida.append(pagado)
    for i, a in enumerate(R):
        exigir(sum(v[i] for v in salida if len(v) > i) == a, 'demanda_dprima', i)
    return K, k, salida


def construir_ideal_dprima(W, ls, orden_cadenas='default'):
    """Construye el ideal unitario G^0 de D' con pisos en z = 0..k-1.
    Modos de orden_cadenas en el piso 1:
      - 'default': ch0 al final (evita x=0), ch1 al principio si existe (evita y=0)
      - 'unit_last': coloca una unidad libre al final (da (0, W-3, 0) en G^0)
      - 'unit_first': coloca una unidad libre al principio (da (W-3, 0, 0) en G^0)
      - 'units_both': coloca una unidad libre al principio Y una al final (si hay <=1 cadena y >=2 libres)
    """
    K, k, C = cadenas_dprima(W, ls)
    marcas = [1 + len(c) for c in C]
    libres_piso1 = W - 1 - sum(marcas)
    exigir(libres_piso1 >= 0, 'masa_piso1', W, marcas)

    if orden_cadenas == 'default':
        fila = []
        if len(C) >= 2:
            fila.append((1, marcas[1]))
            for i in range(2, len(C)):
                fila.append((i, marcas[i]))
            fila += [(None, 1)] * libres_piso1
            fila.append((0, marcas[0]))
        elif len(C) == 1:
            fila = [(None, 1)] * libres_piso1 + [(0, marcas[0])]
        else:
            fila = [(None, 1)] * libres_piso1
    elif orden_cadenas == 'unit_last':
        exigir(libres_piso1 >= 1, 'sin_unidad_libre_last', W, marcas)
        fila = [(i, marcas[i]) for i in range(len(C))] + [(None, 1)] * libres_piso1
    elif orden_cadenas == 'unit_first':
        exigir(libres_piso1 >= 1, 'sin_unidad_libre_first', W, marcas)
        fila = [(None, 1)] * libres_piso1 + [(i, marcas[i]) for i in range(len(C))]
    elif orden_cadenas == 'units_both':
        exigir(libres_piso1 >= 2, 'sin_dos_unidades_libres', W, marcas)
        fila = [(None, 1)] + [(i, marcas[i]) for i in range(len(C))] + [(None, 1)] * (libres_piso1 - 1)
    else:
        raise ValueError(orden_cadenas)

    G = set()
    for s in range(1, k + 1):
        pi = [a for _, a in fila]
        exigir(sum(pi) == W - s and len(pi) >= 2, 'piso_dprima', W, s, pi)
        previo = 0
        for l in accumulate(pi[:-1]):
            G.update((x, y, s - 1) for x in range(W - s - l) for y in range(previo, l))
            previo = l
        if s == k:
            break
        afectados = [z for z, (i, _) in enumerate(fila) if i is not None and s in C[i]]
        if not afectados:
            # Eliminar una unidad libre cuidando de preservar los extremos deseados!
            if orden_cadenas == 'unit_last':
                # Borrar la primera unidad libre que no sea la ultima si hay >1, o la ultima solo si no queda otra
                idx_u = next(z for z, (i, _) in enumerate(fila) if i is None)
            elif orden_cadenas == 'unit_first':
                idx_u = next(z for z in range(len(fila) - 1, -1, -1) if fila[z][0] is None)
            elif orden_cadenas == 'units_both':
                # Borrar una unidad libre interior (no indice 0 ni -1)
                idx_u = next((z for z in range(1, len(fila) - 1) if fila[z][0] is None), None)
                exigir(idx_u is not None, 'units_both_agotado', s, fila)
            else:
                idx_u = next(z for z, (i, _) in enumerate(fila) if i is None)
            del fila[idx_u]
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
    return K, k, C, G


def ideal_dos_caras(n, ls, q1, q2):
    """Lema de Dos Caras para Q de tamano n >= 3 (rectas de tamano >=2 en ls).
    Devuelve (G_Q0, sigma, caso_tag) donde:
      - Si rk(Q) < 3 (ej. n <= 3 colineal): G_Q0 = set(), sigma = 0.
      - Si rk(Q) == 3: G_Q0 es ideal puro unitario de grado n-3 con serie H_Q(y) tal que:
        * evita (3t, n-3-3t, 0) para 0 <= t < q1,
        * evita (3u + sigma, 0, n-3-3u-sigma) para 0 <= u < q2,
        con sigma in {0, 2} (sigma = 2 solo en Caso 2 cuando k'-1 == 0 mod 3 y q2 > 0).
    """
    if n <= 2 or (ls and max(ls) == n):
        return set(), 0, 'rango<3'
    K = max(ls)
    k = n - K
    L3 = sum(1 for z in ls if z == 3)
    exigir(q1 + q2 <= L3, 'q1+q2>L3', q1, q2, L3)

    # Caso 1: K == 3 (matroide pavimento, todas las rectas tienen tamano <= 3)
    if K == 3:
        d = n - 3
        Sz = {(3 * t, d - 3 * t, 0) for t in range(q1)}
        Sy = {(3 * u, 0, d - 3 * u) for u in range(q2)}
        forb = Sz | Sy
        c_z = d % 3
        c_y = (-d) % 3
        r_color = next(c for c in (0, 1, 2) if c != c_z and c != c_y)
        # Borrar exactamente L3 monomios de grado d con (y - z) % 3 != r_color, incluyendo forb
        top = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
        elig = [m for m in top if (m[1] - m[2]) % 3 != r_color and m not in forb]
        exigir(len(forb) + len(elig) >= L3, 'pavimento_cap', n, L3, len(forb), len(elig))
        borrar = forb | set(elig[:L3 - len(forb)])
        G = {(x, y, z) for x in range(d + 1) for y in range(d + 1 - x) for z in range(d + 1 - x - y)
             if (x, y, z) not in borrar}
        return G, 0, 'Caso1_pavimento'

    # K >= 4: calcular R1(Q)
    resto = sorted(ls, reverse=True)[1:]
    R1 = sum(max(0, z - 2) for z in resto)

    # Caso 2: R1 >= 2k - 1
    if R1 >= 2 * k - 1:
        _, _, C, G_raw = construir_ideal_dprima(n, ls, orden_cadenas='default')
        # Permutacion (u, v, w) -> (x0, y0, z0) = (w, v, u)
        G = {(w, v, u) for u, v, w in G_raw}
        exigir(len(C) >= 2 and C[0][0] == k and C[1][0] >= k - 1, 'caso2_cadenas', k, C[:2])
        sigma = 2 if (q2 > 0 and C[1][0] == k - 1 and (k - 1) % 3 == 0) else 0
        return G, sigma, f'Caso2_denso_sigma{sigma}'

    # Caso 3: R1 < 2k - 1
    rz = sum(1 for t in range(q1) if 3 * t < k)
    ry = sum(1 for u in range(q2) if 3 * u < k)

    def romper_ternas(ls_orig, r):
        """Reemplaza r rectas de tamano 3 por 3r rectas de tamano 2."""
        out = []
        rotas = 0
        for z in ls_orig:
            if z == 3 and rotas < r:
                out.extend([2, 2, 2])
                rotas += 1
            else:
                out.append(z)
        exigir(rotas == r, 'no_suficientes_ternas', r, rotas)
        return out

    # Subcaso 3A: R1 - (rz + ry) < k
    if R1 - (rz + ry) < k:
        r = rz + ry
        ls_r = romper_ternas(ls, r)
        _, _, C_r, G_raw = construir_ideal_dprima(n, ls_r, orden_cadenas='units_both')
        exigir(len(C_r) <= 1, 'subcaso3A_cadenas', C_r)
        G = {(w, v, u) for u, v, w in G_raw}
        d = n - 3
        for t in range(q1):
            if 3 * t < k:
                pt = (3 * t, d - 3 * t, 0)
                exigir(pt in G, '3A_falta_z', pt)
                G.remove(pt)
        for u in range(q2):
            if 3 * u < k:
                pt = (3 * u, 0, d - 3 * u)
                exigir(pt in G, '3A_falta_y', pt)
                G.remove(pt)
        return G, 0, 'Caso3A_escaso'

    # Subcaso 3B: R1 - (rz + ry) >= k (TVI discreto en r*)
    def f_func(r_val):
        lam = R1 - r_val - k
        return sum(1 for u in range(q2) if lam <= 3 * u < k)

    r_max = min(q2, R1 - k)
    r_star = None
    for r_val in range(r_max + 1):
        if f_func(r_val) == r_val:
            r_star = r_val
            break
    exigir(r_star is not None, 'tvi_fallo', R1, k, q2, [f_func(x) - x for x in range(r_max + 1)])
    ls_r = romper_ternas(ls, r_star)
    _, _, C_r, G_raw = construir_ideal_dprima(n, ls_r, orden_cadenas='default')
    lam_star = R1 - r_star - k
    exigir(C_r[0][0] == k and (lam_star == 0 or (len(C_r) >= 2 and C_r[1][0] == lam_star)),
           'subcaso3B_cadenas', lam_star, k, C_r)
    G = {(w, v, u) for u, v, w in G_raw}
    d = n - 3
    for u in range(q2):
        if lam_star <= 3 * u < k:
            pt = (3 * u, 0, d - 3 * u)
            exigir(pt in G, '3B_falta_y', pt, lam_star)
            G.remove(pt)
    return G, 0, f'Caso3B_TVI_r{r_star}'


def ideal_una_cara_T(m, ls, c_last):
    """Lema de Una Cara para T (evita (0, m-3-3b, 3b) para 0 <= b < c_last)."""
    G_perm, sigma, tag = ideal_dos_caras(m, ls, c_last, 0)
    exigir(sigma == 0, 'una_cara_sigma')
    # ideal_dos_caras evita (3t, m-3-3t, 0); permutar (x, y, z) -> (z, y, x) evita (0, m-3-3t, 3t)!
    G = {(z, y, x) for x, y, z in G_perm}
    return G, tag


def ideal_unidad_persistente(m, ls, pos='last'):
    """Construye ideal unitario de D' con unidad libre en el extremo elegido:
       pos='last'  -> contiene (0, m-3, 0)
       pos='first' -> contiene (m-3, 0, 0)
    """
    exigir(m >= 3 and max(ls) < m, 'pers_rango', m, ls)
    if pos == 'last':
        _, _, _, G = construir_ideal_dprima(m, ls, orden_cadenas='unit_last')
        exigir((0, m - 3, 0) in G, 'pers_falta_last', m)
        return G
    else:
        _, _, _, G = construir_ideal_dprima(m, ls, orden_cadenas='unit_first')
        exigir((m - 3, 0, 0) in G, 'pers_falta_first', m)
        return G


def dilatar(G0, peso):
    return {(x * peso + dx, y * peso + dy, z * peso + dz)
            for x, y, z in G0 for dx, dy, dz in product(range(peso), repeat=3)}


# ---------------------------------------------------------------------------
# 3. Construccion 3D completa del Teorema A: (3,1)+(2,1)+(1,2) con w >= a
# ---------------------------------------------------------------------------

def llenar_cuadricula_A(n, m0, q, h3, h, v_target, w, a, shift_triples=0, pers_col=False):
    """Construye la matriz de rebajas d[j][i] (n x m0) para una cuadricula del Teorema A.
    shift_triples in {0, 2}: si es 2, coloca una pareja en cols (0,1) y las q ternas en (2..3q+1).
    pers_col=True: permite un bloque vertical extra en col n-1 (filas 0,1 = a,a; luego 0,a,0,...).
    """
    p2 = (n - 3 * q) // 2
    rem_col = (n - 3 * q) % 2
    # Orden de bloques de columnas:
    # Si shift_triples == 2: 1 par, luego q ternas, luego p2-1 pares, luego rem_col suelta.
    # Si shift_triples == 0: q ternas, luego p2 pares, luego rem_col suelta.
    triples_cols = []
    pairs_cols = []
    single_cols = []
    if shift_triples == 2:
        exigir(p2 >= 1, 'shift_sin_par', n, q)
        pairs_cols.append((0, 1))
        col = 2
        for _ in range(q):
            triples_cols.append((col, col + 1, col + 2))
            col += 3
        for _ in range(p2 - 1):
            pairs_cols.append((col, col + 1))
            col += 2
    else:
        col = 0
        for _ in range(q):
            triples_cols.append((col, col + 1, col + 2))
            col += 3
        for _ in range(p2):
            pairs_cols.append((col, col + 1))
            col += 2
    if rem_col:
        single_cols.append(col)
        col += 1
    exigir(col == n, 'col_count')

    # Distribuir h3 en los q bloques de ternas (max l_k pares)
    r = [0] * q
    if q > 0 and h3 > 0:
        rem = h3
        if m0 % 2 == 1:
            for i in range(min(q, rem)):
                r[i] = 1
                rem -= 1
            for i in range(q):
                if r[i] == 1 and rem >= 2:
                    add = min((m0 - r[i]) // 2, rem // 2) * 2
                    r[i] += add
                    rem -= add
            for i in range(q):
                if rem > 0 and r[i] < m0:
                    add = min(m0 - r[i], rem)
                    r[i] += add
                    rem -= add
        else:
            for i in range(q):
                add = min(m0 // 2, rem // 2) * 2
                r[i] += add
                rem -= add
            for i in range(q):
                if rem > 0 and r[i] < m0:
                    add = min(m0 - r[i], rem)
                    r[i] += add
                    rem -= add
        exigir(rem == 0, 'h3_rem', h3, m0, q)
    # Poner primero las ternas con r_k > 0 para que las borraduras de G_Q0 sean 0..q'-1 consecutivas!
    r.sort(reverse=True)
    q_act = sum(1 for x in r if x > 0)

    # Distribuir h en los p2 pares y en los prefijos l_k = m0 - r_k de las q ternas:
    # Primero dar 1 a cada grupo impar (pares si m0 impar, ternas con l_k impar) para el bono +1!
    h_pairs = [0] * p2
    h_tri = [0] * q
    rem_h = h
    if m0 % 2 == 1:
        for i in range(p2):
            if rem_h > 0 and m0 > 0:
                h_pairs[i] += 1
                rem_h -= 1
    for i in range(q):
        lk = m0 - r[i]
        if rem_h > 0 and lk > 0 and lk % 2 == 1:
            h_tri[i] += 1
            rem_h -= 1
    for i in range(p2):
        add = min(m0 - h_pairs[i], rem_h)
        h_pairs[i] += add
        rem_h -= add
    for i in range(q):
        lk = m0 - r[i]
        add = min(lk - h_tri[i], rem_h)
        h_tri[i] += add
        rem_h -= add
    exigir(rem_h == 0, 'h_rem', h, m0, q, h3)

    # Construir rebajas d[j][i]
    d = [[0] * m0 for _ in range(n)]
    v_slots = []  # lista de (col, row) disponibles para rebaja 'a'

    # 1. Ternas
    for idx, (c0, c1, c2) in enumerate(triples_cols):
        rk = r[idx]
        lk = m0 - rk
        sk = h_tri[idx]
        # (2w, w, 0) en filas lk .. m0-1
        for row in range(lk, m0):
            d[c0][row] = 2 * w
            d[c1][row] = w
            d[c2][row] = 0
        # (w, 0) en filas lk - sk .. lk - 1 en cols (c0, c1)
        for row in range(lk - sk, lk):
            d[c0][row] = w
            d[c1][row] = 0
        # Verticales (a, 0):
        # c0: filas 0 .. lk - sk - 1 (sin 0 debajo)
        for row in range(0, lk - sk - 1, 2):
            v_slots.append((c0, row))
        # c1: filas 0 .. lk - sk - 1 (CON 0 debajo si sk >= 1!)
        eff1 = (lk - sk) + (1 if sk >= 1 else 0)
        for row in range(0, eff1 - 1, 2):
            v_slots.append((c1, row))
        # c2: filas 0 .. lk - 1 (CON 0 debajo si rk >= 1!)
        eff2 = lk + (1 if rk >= 1 else 0)
        for row in range(0, eff2 - 1, 2):
            v_slots.append((c2, row))

    # 2. Pares
    for idx, (c0, c1) in enumerate(pairs_cols):
        sk = h_pairs[idx]
        for row in range(m0 - sk, m0):
            d[c0][row] = w
            d[c1][row] = 0
        for row in range(0, m0 - sk - 1, 2):
            v_slots.append((c0, row))
        if pers_col and c1 == n - 1 and sk == 0 and m0 % 2 == 1 and m0 >= 3:
            for row in range(1, m0 - 1, 2):
                v_slots.append((c1, row))
            v_slots.append((c1, 0))
        else:
            eff1 = (m0 - sk) + (1 if sk >= 1 else 0)
            for row in range(0, eff1 - 1, 2):
                v_slots.append((c1, row))

    # 3. Columna suelta (si existe)
    for c0 in single_cols:
        if pers_col and c0 == n - 1 and m0 % 2 == 1 and m0 >= 3:
            for row in range(1, m0 - 1, 2):
                v_slots.append((c0, row))
            v_slots.append((c0, 0))
        else:
            for row in range(0, m0 - 1, 2):
                v_slots.append((c0, row))

    exigir(len(v_slots) >= v_target, 'v_cap_A', len(v_slots), v_target, n, m0, q, h3, h, pers_col)
    used_pers = False
    for (c0, row) in v_slots[:v_target]:
        exigir(d[c0][row] == 0, 'slot_ocupado', c0, row)
        d[c0][row] = a
        if pers_col and c0 == n - 1 and row == 0:
            used_pers = True
    return d, q_act, used_pers


def construir_teorema_A(Q, T, rectas, w, a):
    """Construye el ideal 3D completo del Teorema A (w >= a, rectas mixtas en {(3,1),(2,1),(1,2)})."""
    exigir(w >= a >= 1, 'orden_pesos_A', w, a)
    n, m = len(Q), len(T)
    Qset, Tset = set(Q), set(T)
    H3 = H = V = 0
    for F in rectas:
        cq, ct = len(F & Qset), len(F & Tset)
        if cq > 0 and ct > 0:
            if (cq, ct) == (3, 1):
                H3 += 1
            elif (cq, ct) == (2, 1):
                H += 1
            elif (cq, ct) == (1, 2):
                V += 1
            elif (cq, ct) != (1, 1):
                raise AssertionError(('recta_mixta_invalida_A', cq, ct))
    exigir(H3 >= 1, 'usar_resultado_si_H3=0')

    ls_Q = [len(F & Qset) for F in rectas if len(F & Qset) >= 2]
    ls_T = [len(F & Tset) for F in rectas if len(F & Tset) >= 2]
    rmax = n // 3
    q_spread = min(H3, rmax)

    # Elegir rama exacta del Teorema A
    pers_needed = False
    if H == 0:
        rama = 'A0_H=0'
        m1, m2, q1, q2, h3_1, h3_2, h1, h2 = m, 0, q_spread, 0, H3, 0, 0, 0
        # Verificar si necesita unidad persistente
        # Calcular capacidad base
        if m % 2 == 1 and n - 3 * q_spread >= 1:
            delta = (H3 - q_spread) % 2
            v_base = (n * m - 3 * H3 - (n - 3 * q_spread) - delta) // 2
            if V > v_base:
                pers_needed = True
    elif m == 1:
        rama = 'A1_m=1'
        m1, m2, q1, q2, h3_1, h3_2, h1, h2 = 1, 0, H3, 0, H3, 0, H, 0
    else:
        P_spread = m * ((n - 3 * q_spread) // 2) + (m * q_spread - H3)
        # Split concavo
        if n % 2 == 0:
            K2 = 2 * (rmax // 2)
            if H3 <= K2 * m:
                k = (H3 - 1) // (2 * m)
                q2_c, q1_c = 2 * k, 2 * k + 2
                m1_c = (H3 - 2 * k * m + 1) // 2
                m2_c = m - m1_c
                h3_1_c = H3 - m2_c * q2_c
                eta = m1_c * q1_c - h3_1_c
            else:
                q1_c, q2_c = rmax, rmax - 1
                m1_c = H3 - q2_c * m
                m2_c = m - m1_c
                h3_1_c = m1_c * q1_c
                eta = 0
        else:
            if H3 <= m:
                q1_c, q2_c, m1_c, m2_c, h3_1_c, eta = 1, 0, m, 0, H3, m - H3
            else:
                K_odd = rmax if rmax % 2 == 1 else rmax - 1
                if H3 <= K_odd * m:
                    k = (H3 - m - 1) // (2 * m)
                    q2_c, q1_c = 2 * k + 1, 2 * k + 3
                    m1_c = (H3 - q2_c * m + 1) // 2
                    m2_c = m - m1_c
                    h3_1_c = H3 - m2_c * q2_c
                    eta = m1_c * q1_c - h3_1_c
                else:
                    q1_c, q2_c = rmax, rmax - 1
                    m1_c = H3 - q2_c * m
                    m2_c = m - m1_c
                    h3_1_c = m1_c * q1_c
                    eta = 0
        p1_c = (n - 3 * q1_c) // 2
        p2_c = (n - 3 * q2_c) // 2
        O1 = p1_c * (m1_c % 2) + eta
        O2 = p2_c * (m2_c % 2)
        P1 = m1_c * p1_c + eta

        if H <= P_spread:
            rama = 'A1_Rama1_unica'
            m1, m2, q1, q2, h3_1, h3_2, h1, h2 = m, 0, q_spread, 0, H3, 0, H, 0
        elif m2_c > 0 and H >= O1 + O2:
            rama = 'A1_Rama2_eje_partido'
            m1, m2, q1, q2 = m1_c, m2_c, q1_c, q2_c
            h3_1, h3_2 = h3_1_c, H3 - h3_1_c
            h1 = min(P1, H - O2)
            h2 = H - h1
        else:
            rama = 'A1_Rama3_unica_q1'
            m1, m2, q1, q2, h3_1, h3_2, h1, h2 = m, 0, q1_c, 0, H3, 0, H, 0

    # Calcular q1_act, q2_act EXACTOS a partir de la distribucion de r_k (siempre <= min(q, h3)!)
    def count_r_pos(m0, q0, h30):
        if m0 == 0 or q0 == 0 or h30 == 0:
            return 0
        if m0 % 2 == 1:
            return min(q0, h30)
        # m0 par: primero pares de 2 hasta m0 por terna, luego el resto de 1
        r = [0] * q0
        rem = h30
        for i in range(q0):
            add = min(m0 // 2, rem // 2) * 2
            r[i] += add; rem -= add
        for i in range(q0):
            if rem > 0 and r[i] < m0:
                add = min(m0 - r[i], rem); r[i] += add; rem -= add
        return sum(1 for x in r if x > 0)

    q1_act = count_r_pos(m1, q1, h3_1)
    q2_act = count_r_pos(m2, q2, h3_2)
    exigir(m2 == 0 or q1_act > q2_act, 'q1_act<=q2_act', q1_act, q2_act)

    G_Q0, sigma, tag_Q = ideal_dos_caras(n, ls_Q, q1_act, q2_act)
    # Construir G_T0 (con unidad persistente si pers_needed)
    if m <= 2 or (ls_T and max(ls_T) == m):
        exigir(not pers_needed, 'pers_sin_rango3_T')
        G_T0 = set()
    elif pers_needed:
        G_T0 = ideal_unidad_persistente(m, ls_T, pos='last')
    else:
        _, _, _, G_T0 = construir_ideal_dprima(m, ls_T, orden_cadenas='default')

    G_Q = dilatar(G_Q0, w)
    G_T = dilatar(G_T0, a)
    W = n * w
    A1 = m1 * a
    A2 = m2 * a

    # Armar rebajas de Grid 1 (y Grid 2 si m2 > 0)
    if m2 == 0:
        d1, qa1, used_p = llenar_cuadricula_A(n, m1, q1, h3_1, h1, V, w, a, shift_triples=0, pers_col=pers_needed)
        exigir(qa1 == q1_act, 'qa1_mismatch')
        G = set()
        for j in range(n):
            for i in range(m1):
                h_ji = (n - 1 - j) * w + (m1 - 1 - i) * a - d1[j][i]
                exigir(h_ji >= 0, 'altura_neg_A1', j, i, h_ji)
                for x in range(j * w, (j + 1) * w):
                    for z in range(i * a, (i + 1) * a):
                        for y in range(h_ji):
                            G.add((x, y, z))
        G |= {(x, y, z + A1) for x, y, z in G_Q}
        G |= {(x + W, y, z) for x, y, z in G_T}
    else:
        # Repartir V entre Grid 1 y Grid 2 segun capacidades
        # Primero probar cuanta capacidad tiene Grid 1
        d1_full, qa1, _ = llenar_cuadricula_A(n, m1, q1, h3_1, h1, 0, w, a, shift_triples=0)
        # Calcular max v1, max v2 directo con llenar_cuadricula_A
        def max_v_grid(m0, q0, h30, h0):
            # Recalcular exacto
            p2 = (n - 3 * q0) // 2
            rem_c = (n - 3 * q0) % 2
            r = [0] * q0
            if q0 > 0 and h30 > 0:
                rem = h30
                if m0 % 2 == 1:
                    for i in range(min(q0, rem)): r[i] = 1; rem -= 1
                    for i in range(q0):
                        if r[i] == 1 and rem >= 2:
                            add = min((m0 - r[i]) // 2, rem // 2) * 2; r[i] += add; rem -= add
                    for i in range(q0):
                        if rem > 0 and r[i] < m0:
                            add = min(m0 - r[i], rem); r[i] += add; rem -= add
                else:
                    for i in range(q0):
                        add = min(m0 // 2, rem // 2) * 2; r[i] += add; rem -= add
                    for i in range(q0):
                        if rem > 0 and r[i] < m0:
                            add = min(m0 - r[i], rem); r[i] += add; rem -= add
            base_v = rem_c * (m0 // 2) + p2 * (2 * (m0 // 2))
            num_odd = p2 * (m0 % 2)
            for rk in r:
                lk = m0 - rk
                if rk == 0:
                    base_v += 3 * (m0 // 2)
                    if m0 % 2 == 1: num_odd += 1
                else:
                    base_v += (3 * lk) // 2
                    if lk % 2 == 1: num_odd += 1
            return base_v - h0 + min(h0, num_odd)

        v1_cap = max_v_grid(m1, q1, h3_1, h1)
        v2_cap = max_v_grid(m2, q2, h3_2, h2)
        exigir(v1_cap + v2_cap >= V, 'split_v_cap', v1_cap, v2_cap, V)
        v1 = min(V, v1_cap)
        v2 = V - v1
        d1, qa1, _ = llenar_cuadricula_A(n, m1, q1, h3_1, h1, v1, w, a, shift_triples=0)
        d2, qa2, _ = llenar_cuadricula_A(n, m2, q2, h3_2, h2, v2, w, a, shift_triples=sigma)
        exigir(qa1 == q1_act and qa2 == q2_act, 'qa_split', qa1, q1_act, qa2, q2_act)

        G = set()
        # 1. Caja central [0, W) x [0, A2) x [0, A1)
        for x in range(W):
            for y in range(A2):
                for z in range(A1):
                    G.add((x, y, z))
        # 2. Cuadricula 1 sobre (x, z), altura en y desde A2
        for j in range(n):
            for i in range(m1):
                h_ji = (n - 1 - j) * w + (m1 - 1 - i) * a - d1[j][i]
                exigir(h_ji >= 0, 'altura_neg_G1', j, i, h_ji)
                for x in range(j * w, (j + 1) * w):
                    for z in range(i * a, (i + 1) * a):
                        for dy in range(h_ji):
                            G.add((x, A2 + dy, z))
        # 3. Cuadricula 2 sobre (x, y), altura en z desde A1
        for j in range(n):
            for k in range(m2):
                h_jk = (n - 1 - j) * w + (m2 - 1 - k) * a - d2[j][k]
                exigir(h_jk >= 0, 'altura_neg_G2', j, k, h_jk)
                for x in range(j * w, (j + 1) * w):
                    for y in range(k * a, (k + 1) * a):
                        for dz in range(h_jk):
                            G.add((x, y, A1 + dz))
        # 4. Piezas exteriores
        G |= {(x, y + A2, z + A1) for x, y, z in G_Q}
        G |= {(x + W, y, z) for x, y, z in G_T}

    return G, {'rama': rama, 'tag_Q': tag_Q, 'sigma': sigma, 'pers': pers_needed,
               'H3': H3, 'H': H, 'V': V, 'm1': m1, 'm2': m2, 'q1': q1_act, 'q2': q2_act}


# ---------------------------------------------------------------------------
# 4. Construccion 3D completa del Teorema B: (1,3)+(2,1)+(1,2) con w >= a
# ---------------------------------------------------------------------------

def opt_inactive_vec(m, n_inact, B):
    if n_inact == 0:
        return []
    q = m // 3
    if m % 2 == 0:
        K = 2 * (q // 2)
        if B <= K * n_inact:
            pairs2 = B // 2
            full, extra = divmod(pairs2, n_inact)
            c = [2 * (full + (1 if j >= n_inact - extra else 0)) for j in range(n_inact)]
            if B % 2 == 1:
                for j in range(n_inact - 1, -1, -1):
                    if c[j] < q and (j == n_inact - 1 or c[j] + 1 <= c[j + 1]):
                        c[j] += 1
                        break
            return c
        ex = B - K * n_inact
        return [K] * (n_inact - ex) + [q] * ex
    else:
        if B <= n_inact:
            return [0] * (n_inact - B) + [1] * B
        K = q if q % 2 == 1 else q - 1
        if B <= K * n_inact:
            rem = B - n_inact
            pairs2 = rem // 2
            full, extra = divmod(pairs2, n_inact)
            c = [1 + 2 * (full + (1 if j >= n_inact - extra else 0)) for j in range(n_inact)]
            if rem % 2 == 1:
                for j in range(n_inact - 1, -1, -1):
                    if c[j] < q and (j == n_inact - 1 or c[j] + 1 <= c[j + 1]):
                        c[j] += 1
                        break
            return c
        ex = B - K * n_inact
        return [K] * (n_inact - ex) + [q] * ex


def distribute_nondecreasing(caps, total):
    s = len(caps)
    if s == 0:
        return []
    lo, hi = 0, caps[-1]
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sum(min(x, mid) for x in caps) <= total:
            lo = mid
        else:
            hi = mid - 1
    S = [min(x, lo) for x in caps]
    rem = total - sum(S)
    for k in range(s - 1, -1, -1):
        if rem > 0 and S[k] < caps[k]:
            S[k] += 1
            rem -= 1
    exigir(rem == 0, 'dist_nd_rem', rem)
    return S


def split_active_pairs(l_list, zb_flags, S):
    c = []
    for k, Sk in enumerate(S):
        lk = l_list[k]
        u = Sk // 2
        if zb_flags[k]:
            if Sk % 2 == 0:
                c.extend([u, u])
            elif u % 2 == lk % 2:
                c.extend([u, u + 1])
            else:
                c.extend([u + 1, u])
        else:
            c.extend([u, u] if Sk % 2 == 0 else [u, u + 1])
    return c


def construir_teorema_B(Q, T, rectas, w, a):
    """Construye el ideal 3D completo del Teorema B (w >= a, rectas mixtas en {(1,3),(2,1),(1,2)})."""
    exigir(w >= a >= 1, 'orden_pesos_B', w, a)
    n, m = len(Q), len(T)
    Qset, Tset = set(Q), set(T)
    V3 = H = V = 0
    for F in rectas:
        cq, ct = len(F & Qset), len(F & Tset)
        if cq > 0 and ct > 0:
            if (cq, ct) == (1, 3):
                V3 += 1
            elif (cq, ct) == (2, 1):
                H += 1
            elif (cq, ct) == (1, 2):
                V += 1
            elif (cq, ct) != (1, 1):
                raise AssertionError(('recta_mixta_invalida_B', cq, ct))
    exigir(V3 >= 1, 'usar_resultado_si_V3=0')

    ls_Q = [len(F & Qset) for F in rectas if len(F & Qset) >= 2]
    ls_T = [len(F & Tset) for F in rectas if len(F & Tset) >= 2]
    q, d_mod = divmod(m, 3)
    p, eps = divmod(n, 2)

    ew = 0
    if H == 0:
        rama = 'B0_H=0'
        r = [0] * p
    elif d_mod == 0:
        if H >= 3 * p:
            rama = 'B1_d0_H>=3p'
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
                rama = 'B2_d0_impar_V3chico'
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
                rama = 'B3_d0_pack3'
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
            rama = 'B4_d>=1_H>=p'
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
            rama = 'B5_d>=1_H<p'
            r = [1] * H + [0] * (p - H)

    # Construir eff_h, hw, zb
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

    # Asignar c_0..c_{n-1}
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

    # Calcular req(c) y pasar a sorted(c) si V < req(c)
    def calc_req(c_arr):
        req_cols = []
        for j in range(1, n):
            if c_arr[j - 1] > c_arr[j]:
                exigir(c_arr[j - 1] == c_arr[j] + 1, 'salto>1', c_arr)
                if 3 * c_arr[j] < hw[j]:
                    req_cols.append(j)
        return req_cols

    used_sort = False
    req_cols = calc_req(c)
    if len(req_cols) > V:
        c = sorted(c)
        req_cols = calc_req(c)
        exigir(len(req_cols) == 0, 'sorted_tiene_req')
        used_sort = True

    # Asignar v_j (primero 1 a cada columna en req_cols, luego el resto hasta V)
    v_caps = [(eff_h[j] - 3 * c[j]) // 2 for j in range(n)]
    exigir(sum(v_caps) >= V, 'v_cap_B', sum(v_caps), V, rama, c, eff_h)
    v = [0] * n
    rem_v = V
    for j in req_cols:
        exigir(v_caps[j] >= 1, 'req_sin_vcap', j)
        v[j] = 1
        rem_v -= 1
    for j in range(n):
        add = min(v_caps[j] - v[j], rem_v)
        v[j] += add
        rem_v -= add
    exigir(rem_v == 0, 'rem_v_B')

    # Construir matriz de rebajas d[j][i] (n x m)
    d = [[0] * m for _ in range(n)]
    # 1. Horizontales (w, 0) en pares
    for k, rk in enumerate(r):
        for row in range(m - rk, m):
            d[2 * k][row] = w
            d[2 * k + 1][row] = 0
    # 2. Extra w en fila m-1, cols (n-2, n-1) si ew == 1
    if ew == 1:
        exigir(eps == 1 and r[-1] >= 1, 'ew_invalido')
        d[n - 2][m - 1] = w
        d[n - 1][m - 1] = 0
    # 3. Verticales (2a, a, 0)^T y (a, 0)^T en cada columna
    for j in range(n):
        row = 0
        for _ in range(c[j]):
            exigir(d[j][row] == 0 and d[j][row + 1] == 0, 'solape_2a', j, row)
            d[j][row] = 2 * a
            d[j][row + 1] = a
            row += 3
        for _ in range(v[j]):
            exigir(d[j][row] == 0, 'solape_a', j, row)
            d[j][row] = a
            row += 2

    # Piezas exteriores: G_T0 por Lema de Una Cara; G_Q0 con unidad persistente si ew == 1
    G_T0, tag_T = ideal_una_cara_T(m, ls_T, c[-1])
    if n <= 2 or (ls_Q and max(ls_Q) == n):
        exigir(ew == 0, 'ew_sin_rango3_Q')
        G_Q0 = set()
    elif ew == 1:
        G_Q0 = ideal_unidad_persistente(n, ls_Q, pos='first')
    else:
        _, _, _, G_Q0 = construir_ideal_dprima(n, ls_Q, orden_cadenas='default')

    G_Q = dilatar(G_Q0, w)
    G_T = dilatar(G_T0, a)
    W, A = n * w, m * a

    G = set()
    for j in range(n):
        for i in range(m):
            h_ji = (n - 1 - j) * w + (m - 1 - i) * a - d[j][i]
            exigir(h_ji >= 0, 'altura_neg_B', j, i, h_ji)
            for x in range(j * w, (j + 1) * w):
                for z in range(i * a, (i + 1) * a):
                    for y in range(h_ji):
                        G.add((x, y, z))
    G |= {(x, y, z + A) for x, y, z in G_Q}
    G |= {(x + W, y, z) for x, y, z in G_T}

    # Verificar cara heredada de COLORES.md (palabra [a]*m + [w]*n en (z, y), toda fusion disjunta!)
    D = W + A
    # En cada z, la cota minima sobre todas las fusiones adyacentes de [a]*m + [w]*n es:
    #   si z in [i*a, (i+1)*a) con i < m-1: D - (i+2)*a = W + (m-2-i)*a  (fusion con siguiente a)
    #   si z in [(m-1)*a, m*a):             D - (m*a + w) = (n-1)*w      (fusion frontera a+w!)
    #   si z in [A + j*w, A + (j+1)*w) con j < n-1: D - (A + (j+2)*w) = (n-2-j)*w
    #   si z in [A + (n-1)*w, D):           0
    # Wait: check exact formula in COLORES.md line 22-24:
    # Para z in [i*a, (i+1)*a), altura sin fusiones es W + (m-1-i)*a; con fusion pierde a lo sumo w (si i=m-1) o a (si i<m-1)!
    # La cota uniforme conservadora de COLORES.md es:
    #   i < m-1:  (n-1)*w + (m-1-i)*a  (<= W + (m-2-i)*a pues w >= a!)
    #   i == m-1: (n-1)*w
    #   j < n-1:  (n-2-j)*w
    #   j == n-1: 0 (no hay monomios con z >= A + (n-1)*w!)
    for _, y, z in G:
        if z < A:
            i = z // a
            if i < m - 1:
                cota = W + (m - 2 - i) * a
            else:
                cota = (n - 1) * w
        else:
            j = (z - A) // w
            cota = max(0, (n - 2 - j) * w)
        exigir(y < cota, 'cara_colores_B', y, z, cota)

    return G, {'rama': rama + ('+sort' if used_sort else ''), 'tag_T': tag_T, 'ew': ew,
               'V3': V3, 'H': H, 'V': V, 'c_last': c[-1], 'req': len(req_cols)}


# ---------------------------------------------------------------------------
# 5. Constructores de espacios lineales reales (cubre todas las ramas y casos)
# ---------------------------------------------------------------------------

def pg2(p):
    P = [(1, x, y) for x in range(p) for y in range(p)] + [(0, 1, y) for y in range(p)] + [(0, 0, 1)]
    L = [frozenset(v for v in P if (v[0]*z[0] + v[1]*z[1] + v[2]*z[2]) % p == 0) for z in P]
    return P, L


def ag2(p):
    P = [(x, y) for x in range(p) for y in range(p)]
    L = list({frozenset(((x + i * dx) % p, (y + i * dy) % p) for i in range(p))
              for (x, y), (x2, y2) in combinations(P, 2)
              for dx, dy in [((x2 - x) % p, (y2 - y) % p)]})
    return P, L


def inducir(P, L, sub):
    S = set(sub)
    return list(sub), [F & S for F in L if len(F & S) >= 2]


def armar_casos_prueba():
    """Devuelve lista de casos reales (nombre, tipo, Q, T, rectas, pares_de_pesos)."""
    casos = []

    # --- A-1: Contraejemplo de cuadricula unica (n=6, m=2, H3=1, H=4 -> Rama 2 eje partido!) ---
    Q = [f'q{i}' for i in range(6)]
    T = ['t0', 't1']
    L = completar_rectas(Q + T, [
        ['q0', 'q1', 'q2', 't0'],
        ['q3', 'q4', 't0'],
        ['q0', 'q3', 't1'],
        ['q1', 'q4', 't1'],
        ['q2', 'q5', 't1'],
    ])
    casos.append(('A_contraej_6x2_split', 'A', Q, T, L, [(3, 1), (2, 1), (3, 2), (1, 1)]))

    # --- A-2: Caso A0 (H=0) FORZANDO unidad persistente en G_T^0 (n=5, m=5, H3=2, H=0, V=9) ---
    Q = [f'q{i}' for i in range(5)]
    T = [f't{i}' for i in range(5)]
    # Q tiene 2 ternas compartiendo q0: {q0,q1,q2} y {q0,q3,q4}
    # T en posicion general (10 pares); 9 pares en (1,2) distribuidos 1,2,2,2,2 en q0..q4
    L = completar_rectas(Q + T, [
        ['q0', 'q1', 'q2', 't0'],
        ['q0', 'q3', 'q4', 't1'],
        ['q0', 't2', 't3'],
        ['q1', 't1', 't2'], ['q1', 't3', 't4'],
        ['q2', 't1', 't3'], ['q2', 't2', 't4'],
        ['q3', 't0', 't2'], ['q3', 't3', 't4'],  # wait: {t3,t4} repetido! Cambiar:
    ][:0])
    # Elegir 9 pares disjuntos de T={0..4} asignados a q0..q4 evitando t0 en q0,q1,q2 y t1 en q0,q3,q4:
    #   q0 (evita t0, t1): {t2, t3}
    #   q1 (evita t0): {t1, t2}, {t3, t4}
    #   q2 (evita t0): {t1, t3}, {t2, t4}
    #   q3 (evita t1): {t0, t2}, {t0, t3}? No, en q3 deben ser disjuntos en T! {t0, t2}, {t3, t4} choca {t3,t4}!
    #   Reasignar 9 pares distintos de K5 (falta solo {t0, t1}):
    #   q0: {t2, t4}
    #   q1: {t1, t2}, {t3, t4}
    #   q2: {t1, t3}, {t1, t4}? No, q2 necesita 2 pares disjuntos! {t1, t4}, {t2, t3}!
    #   q3: {t0, t2}, {t1, t3} -> choca t1! Mejor: q3: {t0, t3}, {t2, t4}? choca {t2,t4}!
    #   Solucion limpia: buscar emparejamiento de 9 aristas de K5 evitando {t0,t1}
    #   q0 evita t0,t1 -> {t2,t3}
    #   q1 evita t0 -> {t1,t2}, {t3,t4}
    #   q2 evita t0 -> {t1,t4}, {t2,t4}? no, {t1,t3}, {t2,t4}
    #   Quedan aristas: {t0,t2}, {t0,t3}, {t0,t4}, {t1,t4}
    #   Poner {t0,t2}, {t1,t4} en q3? No, q3 evita t1!
    #   Hacer las 2 ternas en el MISMO t0? No, q0 esta en ambas, asi que deben ir a t0 y t1 distintos!
    #   Con t0 en {q0,q1,q2} y t1 en {q0,q3,q4}: los 4 pares con t0 solo pueden ir a q3, q4 (1 cada uno -> max 2!).
    #   Por eso con m=5, K5 tiene 4 pares con t0 y solo q3, q4 libres de t0 -> max 2 pares con t0 -> max V = 10 - 2 = 8!
    #   Para V=9 (y n=5, m=5, H3=2, H=0), basta que las 2 ternas de Q sean DISJUNTAS? No, n=5 < 6!
    #   Con n=4, m=5? L3(4)=1. Con n=7, m=5, H3=3, H=0, V=13? No, L2(5)=10!
    #   Con n=5, m=7, H3=2, H=0, V=14: 3(2)+2(14)=34<=35, q=1, s=2, delta=1 -> v_base=(35-6-2-1)/2=13 < 14!
    #   En K7 (21 pares): q0 evita t0,t1 (2 pares), q1,q2 evitan t0 (3 pares cada uno), q3,q4 evitan t1 (3 pares cada uno):
    #   2 + 3 + 3 + 3 + 3 = 14 pares DISJUNTOS de K7!!
    Q = [f'q{i}' for i in range(5)]
    T = [f't{i}' for i in range(7)]
    # 14 aristas de K7 repartidas en emparejamientos por q0..q4:
    # q0 (sin t0,t1): (t2,t3), (t4,t5)
    # q1 (sin t0):    (t1,t2), (t3,t4), (t5,t6)
    # q2 (sin t0):    (t1,t3), (t2,t4), (t5,t6)? choca! -> (t1,t3), (t2,t5), (t4,t6)
    # q3 (sin t1):    (t0,t2), (t3,t5), (t4,t6)? choca! -> (t0,t2), (t3,t5), (t4,t6)-> no: usar (t0,t2), (t3,t6), (t4,t5)? choca!
    #   aristas usadas hasta q2: {23,45, 12,34,56, 13,25,46} (8 aristas).
    #   libres sin t1: {02,03,04,05,06, 24,26,35,36}
    #   q3: (t0,t2), (t3,t5), (t4,t6) -> 46 usada! Mejor q2: (t1,t4), (t2,t6), (t3,t5)
    #   usadas hasta q2: {23,45, 12,34,56, 14,26,35}.
    #   libres sin t1: {02,03,04,05,06, 24,25,36,46}
    #   q3: (t0,t3), (t2,t4), (t5,t6)->56 usada! Mejor: (t0,t5), (t2,t4), (t3,t6) -> TODAS LIBRES Y DISJUNTAS!
    #   q4: (t0,t2), (t3,t4)->34 usada! Libres sin t1 ahora: {02,04,06, 25, 46} -> (t0,t4), (t2,t5), (t3,t6)->36 usada!
    #   Cambiar q0 a (t2,t6), (t3,t5), q1: (t1,t2), (t3,t4), (t5,t6), q2: (t1,t3), (t2,t4), (t5,t6)->no:
    #   Usar 1-factorizacion de K6 sobre {t0,t2,t3,t4,t5,t6} (tiene 5 emparejamientos perfectos de 3 aristas = 15 aristas!):
    #     M0: (0,2),(3,6),(4,5) -> q3!
    #     M1: (0,3),(2,4),(5,6) -> q4!
    #     M2: (0,4),(2,5),(3,6)-> wait: 1-factorizacion de K6 en Z5 U {inf}:
    #       F_k = {(inf, k), (k+1, k+4), (k+2, k+3)} mod 5!
    #       Mapear inf->t0, 0..4 -> t2,t3,t4,t5,t6:
    #       F0: (t0,t2),(t3,t6),(t4,t5) -> q3
    #       F1: (t0,t3),(t4,t2),(t5,t6) -> q4
    #       F2: (t0,t4),(t5,t3),(t6,t2) -> q0 usa (t5,t3),(t6,t2) (sin t0!)
    #       F3: (t0,t5),(t6,t4),(t2,t3) -> q1 usa (t1,t5),(t6,t4),(t2,t3) (reemplaza t0 por t1!)
    #       F4: (t0,t6),(t2,t5),(t3,t4) -> q2 usa (t1,t6),(t2,t5),(t3,t4) (reemplaza t0 por t1!)
    L = completar_rectas(Q + T, [
        ['q0', 'q1', 'q2', 't0'],
        ['q0', 'q3', 'q4', 't1'],
        ['q0', 't5', 't3'], ['q0', 't6', 't2'],
        ['q1', 't1', 't5'], ['q1', 't6', 't4'], ['q1', 't2', 't3'],
        ['q2', 't1', 't6'], ['q2', 't2', 't5'], ['q2', 't3', 't4'],
        ['q3', 't0', 't2'], ['q3', 't3', 't6'], ['q3', 't4', 't5'],
        ['q4', 't0', 't3'], ['q4', 't4', 't2'], ['q4', 't5', 't6'],
    ])
    casos.append(('A_H0_persistente_5x7', 'A', Q, T, L, [(2, 1), (3, 2)]))

    # --- A-3: Rango 2 en Q (n=3 colineal, m=4) ---
    Q = ['q0', 'q1', 'q2']
    T = ['t0', 't1', 't2', 't3']
    L = completar_rectas(Q + T, [
        ['q0', 'q1', 'q2', 't0'],
        ['q0', 't1', 't2'],
        ['q1', 't1', 't3'],
        ['q2', 't2', 't3'],
    ])
    casos.append(('A_Q_rango2_3x4', 'A', Q, T, L, [(3, 1), (2, 2)]))

    # --- A-4: Caso 1 pavimento (Q = AG(2,3), n=9, K'=3) + Rama 2 eje partido con q1>0 y q2>0! ---
    # AG(2,3) tiene 9 puntos y 12 rectas de 3 (4 clases paralelas de 3 rectas).
    # Tomar m=3, H3=7 (q1=3, q2=1, m1=2, m2=1 -> Rama 2 con AMBAS caras activas: q1_act=3, q2_act=1!)
    # y H=3 (en t2, con q2=1 quedan 6 puntos de Q -> 3 pares!).
    P_ag, L_ag = ag2(3)
    Q = [f'q{i}' for i in range(9)]
    mapa = {P_ag[i]: Q[i] for i in range(9)}
    # Agrupar las 12 rectas en 4 clases paralelas de 3
    clases = []
    usadas = set()
    for F in L_ag:
        if F in usadas: continue
        cl = [F] + [F2 for F2 in L_ag if F2 != F and not (F & F2)]
        # Tomar 3 rectas disjuntas
        cl3 = [F]
        for F2 in L_ag:
            if all(not (F2 & X) for X in cl3):
                cl3.append(F2)
        for X in cl3: usadas.add(X)
        clases.append([[mapa[p] for p in X] for X in cl3])
    exigir(len(clases) == 4, 'ag23_clases', len(clases))
    T = ['t0', 't1', 't2']
    rectas_A4 = []
    # t0 lleva las 3 ternas de clase 0 (cubre todos los 9 puntos de Q!)
    for tr in clases[0]: rectas_A4.append(tr + ['t0'])
    # t1 lleva las 3 ternas de clase 1
    for tr in clases[1]: rectas_A4.append(tr + ['t1'])
    # t2 lleva 1 terna de clase 2, y en los 6 puntos restantes de Q (las otras 2 ternas de clase 2)
    # elegimos 3 pares usando pares de la clase 3 que no esten en clase 0,1,2?
    # No: cualquier par dentro de una terna de clase 2 YA esta en clase 2 (terna de Q), no puede ser (2,1)!
    # Los pares de clase 3 son ternas de Q! Ningun par de AG(2,3) es recta de tamano 2!
    # Excelente: para tener H=3 pares en t2, rompemos 3 ternas de clase 3 (no las incluimos como ternas de Q)!
    # Asi Q sigue teniendo K'=3 (pavimento!) con 9 ternas (clases 0, 1, 2), y las parejas de clase 3 son rectas de 2!
    rectas_A4.append(clases[2][0] + ['t2'])
    # Las otras 2 ternas de clase 2 (no unidas a t2) quedan como ternas monocromaticas de Q:
    rectas_A4.append(clases[2][1])
    rectas_A4.append(clases[2][2])
    # Los 6 puntos fuera de clases[2][0]: emparejarlos tomando 3 pares de clase 3 (que no choquen con clases 0,1,2)
    rest6 = [p for tr in clases[2][1:] for p in tr]
    pares_t2 = []
    for tr in clases[3]:
        sub = [p for p in tr if p in rest6]
        exigir(len(sub) == 2, 'cruce_clases', sub)
        pares_t2.append(sub)
    for par in pares_t2:
        rectas_A4.append(par + ['t2'])
    L = completar_rectas(Q + T, rectas_A4)
    casos.append(('A_Caso1_pav_split_9x3', 'A', Q, T, L, [(2, 1), (3, 2)]))

    # --- A-5: Caso 2 denso CON shift sigma=2 (K'=4, k'=7 -> k'-1=6 == 0 mod 3!, n=11, q1_act=3, q2_act=1) ---
    # Subconjunto de PG(2,3) (13 pts, 13 rectas de 4): quitamos 2 puntos -> n=11 pts!
    # En PG(2,3) menos 2 puntos {p_a, p_b}:
    #   - la recta por {p_a, p_b} queda de tamano 2
    #   - 3 rectas por p_a (sin p_b) quedan de tamano 3
    #   - 3 rectas por p_b (sin p_a) quedan de tamano 3
    #   - 6 rectas sin p_a ni p_b quedan de tamano 4!
    # Entonces K'=4, k'=7 (k'-1 = 6 == 0 mod 3!), R1 = 5*2 + 6*1 = 16 >= 2*7 - 1 = 13 -> CASO 2 DENSO!!
    # Ademas L3(Q) = 6!
    P_pg, L_pg = pg2(3)
    Q_pg = P_pg[:-2]  # 11 puntos
    _, LQ_pg = inducir(P_pg, L_pg, Q_pg)
    Q = [f'q{i}' for i in range(11)]
    mp = {Q_pg[i]: Q[i] for i in range(11)}
    ternas_Q = [[mp[x] for x in F] for F in LQ_pg if len(F) == 3]
    cuart_Q = [[mp[x] for x in F] for F in LQ_pg if len(F) == 4]
    pares_Q = [[mp[x] for x in F] for F in LQ_pg if len(F) == 2]
    exigir(len(ternas_Q) == 6 and len(cuart_Q) == 6 and len(pares_Q) == 1, 'pg23_menos2')
    # En PG(2,3)-2, las 6 ternas son 3 por p_a (disjuntas entre si!) y 3 por p_b (disjuntas entre si!).
    # Agruparlas en las 2 familias disjuntas de 3 ternas:
    fam1 = [ternas_Q[0]]
    for tr in ternas_Q[1:]:
        if all(not (set(tr) & set(x)) for x in fam1):
            fam1.append(tr)
    fam2 = [tr for tr in ternas_Q if tr not in fam1]
    exigir(len(fam1) == 3 and len(fam2) == 3, 'dos_familias_ternas')
    # m=2, T={t0, t1}: t0 recibe las 3 ternas de fam1 (H3_0 = 3); t1 recibe 1 terna de fam2 (H3_1 = 1)
    # mas el unico par de pares_Q (si es disjunto de esa terna!) -> elegir terna de fam2 disjunta de pares_Q[0]
    par0 = set(pares_Q[0])
    # De hecho la recta pares_Q[0] corta a cada recta por p_b en p_b (fuera de Q!), asi que es DISJUNTA de todas las ternas!
    # Esperar: si H=1 en m=2, n=11, H3=4 -> q_spread=3, P_spread=2*(2//2)+(6-4)=4 >= 1 (Rama 1).
    # Para forzar RAMA 2 (eje partido) con q1_act=3, q2_act=1 y sigma=2:
    # Necesitamos H > P_spread!
    # En n=11, m=2, H3=4: q_spread=3 -> P_spread = 2*1 + (6-4) = 4. Para H > 4 necesitamos >= 5 pares en Q!
    # Rompamos 2 rectas de 4 de PG(2,3)-2? No, mantengamos K'=4 y R1 >= 13:
    # En PG(2,3)-2, R1 = 16 >= 13; si rompemos 1 recta de 4 (pasa de 4 a seis pares), R1 baja en 2 -> R1 = 14 >= 13 (sigue Caso 2!)
    # y ganamos 6 pares! Rompamos 2 rectas de 3? No, necesitamos 4 ternas.
    # Con 1 recta de 4 rota (6 pares) + pares_Q[0] (1 par) = 7 pares!
    # En m=2, t0 lleva fam1 (3 ternas -> 9 pts, sobran 2 pts que forman pares_Q[0] -> +1 par en t0!),
    # t1 lleva fam2[0] (1 terna -> 3 pts, sobran 8 pts); si rompemos una recta de 4 que NO corta a fam2[0]?
    # En PG(2,3) toda recta corta a toda otra en 1 pt, asi que una recta de 4 tiene 3 pts fuera de fam2[0] -> solo 1 par en t1.
    # Mejor: m=3, H3=6 (3 en t0, 3 en t1) no -> m=3, H3=5 (3 en t0, 1 en t1, 1 en t2):
    # En n=11, m=3, H3=5: q1_c=3, q2_c=1, m1_c=1, m2_c=2 -> h3_1=3, h3_2=2 -> q1_act=3, q2_act=1!!
    # P_spread(q=3) = 3*1 + (9 - 5) = 7; O1 + O2 = 1 + 0 = 1!
    # Si rompemos 1 recta de 4 (R1 = 14 >= 13, sigue Caso 2 denso!), y ademas agregamos T con m=3 y H >= 8?
    # Espera: en PG(2,3)-2 con 1 recta de 4 rota hay 7 pares, en m=3 se pueden reutilizar? No, cada par de Q va en A LO SUMO 1 recta (2,1)!
    # Entonces H <= #pares(Q)! Para H >= 8 necesitamos >= 8 pares en Q!
    # Construyamos Q directamente con n=11, K'=4, k'=7 (k'-1=6 == 0 mod 3!), R1 >= 13, L3 >= 4 y >= 10 pares:
    # ¡Facil! En Q de 11 puntos: 1 recta maxima L0 de 4 pts, y otras 3 rectas de 4 (aportan 3*2=6 a R1),
    # mas 7 ternas (aportan 7 a R1 -> R1 = 13 = 2*7 - 1, Caso 2 DENSO!).
    # Conteo de pares en K11 = 55: 4 rectas de 4 usan 24, 7 ternas usan 21 -> quedan 55 - 45 = 10 pares!!
    # Tomamos PG(2,3)-2 (6 rectas de 4, 6 ternas, 1 par) y rompemos 2 rectas de 4 en 2 ternas + 6 pares?
    # Mejor: en PG(2,3)-2, en 2 rectas de 4 {a,b,c,d}, reemplazamos {a,b,c,d} por {a,b,c} (1 terna) + 3 pares {a,d},{b,d},{c,d}!
    # Cada reemplazo baja R1 en 1 (de 2 a 1) y suma 3 pares y 1 terna!
    # Haciendolo en 3 rectas de 4: R1 = 16 - 3 = 13 >= 13 (CASO 2 DENSO!), quedan 3 rectas de 4 (K'=4!),
    # 9 ternas, y 1 + 9 = 10 pares!!
    # Verifiquemos: m=2, H3=4 (3 en t0, 1 en t1), H=5 (> P_spread=4!):
    #   t0: fam1 (3 ternas) + pares_Q[0] (1 par -> 11 pts cubiertos!)
    #   t1: fam2[0] (1 terna) + 4 pares disjuntos entre los 8 pts fuera de fam2[0]!
    #   De las 3 rectas de 4 degradadas, cada una da 3 pares hacia un punto d_i; eligiendo d_i fuera de fam2[0]
    #   es trivial sacar 4 pares disjuntos!
    f2_0 = set(fam2[0])
    # Degradar 3 rectas de 4 de cuart_Q (sin tocar la primera, que sera la recta maxima L0)
    nuevas_grandes = list(cuart_Q[:3]) + list(ternas_Q)
    pares_extra = []
    for F4 in cuart_Q[3:]:
        # Elegir d fuera de f2_0 si existe
        out = [x for x in F4 if x not in f2_0]
        inn = [x for x in F4 if x in f2_0]
        # Si queremos muchos pares disjuntos fuera de f2_0, elegimos d in out y tomamos terna con inn
        # Espera: los 3 pares son {d, x} para x in F4\{d}. Si inn tiene 1 pt, 2 pares quedan fuera de f2_0!
        d_pt = out[0]
        tr3 = [x for x in F4 if x != d_pt]
        nuevas_grandes.append(tr3)
        for x in tr3:
            if x not in f2_0:
                pares_extra.append([d_pt, x])
    # Buscar 4 pares disjuntos entre pares_extra + pares_Q fuera de f2_0 (o 3 + 1 de pares_Q -> wait: t0 usa pares_Q[0])
    # Si degradamos 3 rectas de 4 y elegimos 3 pares disjuntos para t1, eso da H = 1 + 3 = 4 <= P_spread=4.
    # Para H = 5 (> P_spread=4), necesitamos 4 pares disjuntos en t1 (fuera de f2_0)!
    # Con 3 estrellas de grado 2 cada una, max matching es <= 3! Degrademos una 4ta recta de 4?
    # Si degradamos 4 rectas de 4: R1 = 16 - 4 = 12 < 13 (ya no es Caso 2!).
    # En lugar de reemplazar {a,b,c,d} por {a,b,c}, ¿y si m=3 con H3=5 y H=8?
    # O MEJOR: usar PG(2,3) COMPLETO (n=13, K'=4, k'=9 -> k'-1=8 != 0 mod 3) o n=11 con K'=4, k'=7 (1 recta de 4 maxima + 3 de 4 + 7 ternas)?
    # Espera! En PG(2,3)-2, sin degradar a estrella: simplemente elegir 2 pares disjuntos {a,b}, {c,d} de una recta de 4?
    # Si rompemos 1 recta de 4 completamente (en 6 pares), R1 baja en 2 (de 16 a 14); si rompemos OTRA en {a,b,c} + 3 pares, R1 baja en 1 (a 13 >= 13)!
    # De la recta rota en 6 pares (3 pts fuera de f2_0 -> 1 par), mas 1 de la otra -> solo 2 pares!
    # ¿Por que? Porque con solo 2 rectas rotas salen <= 2 pares disjuntos!
    # Con m=2, H3=4, H=5 en n=11: t0 tiene 1 par, t1 tiene 4 pares disjuntos (necesita 4 pares disjuntos en 8 pts de Q).
    # En 8 pts de Q, los 4 pares disjuntos usan 8 pts (ninguno en f2_0) — asi que podemos elegir 4 pares disjuntos de Q
    # y LUEGO construir Q con 3 rectas de 4 + 7 ternas que EVITEN esos 4 pares + par0!
    # Aun mas facil: PG(2,3) menos 1 punto = AG(2,3) + 3 pts en infinito (n=12, K'=4, k'=8 -> no);
    # O AG(2,4) menos 5 pts = n=11 (K'=4, k'=7 -> k'-1=6 == 0 mod 3!)!
    # Mejor aun: tomar n=11 con K'=4, k'=7: en PG(2,3) (n=13) quitar 2 puntos da R1=16; pero con m=4, H3=8 (q1=3, q2=1, m1=2, m2=2 -> H3=8!),
    # en n=11, m=4, H3=8? L3(Q)=6 < 8. Con m=3, H3=6: q1=3, q2=1, m1=2, m2=1 -> NO, 6 = 2*3 + 1*0?
    # Chequeemos n=11, m=3, H3=5: q_spread=3, P_spread=3*1+(9-5)=7; q1=3, q2=1, m1=1, m2=2 -> Pmax = 1*1 + 2*4 = 9!
    # Ahi con H=8 > P_spread=7 (1 en t0, 4 en t1, 3 en t2 -> 8 pares en Q!), como tenemos 3 puntos de T, los pares de t1 y t2 NO necesitan ser disjuntos entre si!
    # ¡GENIAL! En PG(2,3)-2, degradando 3 rectas de 4 en terna+3 pares (R1 = 16 - 3 = 13 = 2k'-1, CASO 2 DENSO!), tenemos 10 pares en Q!
    # Repartamos 8 de esos 10 pares en t0, t1, t2 (con 3 ternas en t0, 1 terna en t1, 1 terna en t2)!
    #   - Cada una de las 3 rectas de 4 degradadas da 3 pares en estrella (1 por punto de T!).
    #   - En 3 puntos de T (t0, t1, t2) podemos usar LOS 3 PARES DE CADA ESTRELLA (uno en t0, uno en t1, uno en t2)!
    #   - ¡Exacto! Probemos con las 3 rectas de 4 degradadas + pares_Q[0]: 10 pares disponibles, necesitamos 8!
    #   Espera: en t0 las 3 ternas de fam1 ya usan 9 pts de Q, dejando solo 2 pts (pares_Q[0] -> 1 par en t0).
    #   En t1 (1 terna de fam2): quedan 8 pts -> caben 3 pares (uno de cada estrella!) -> 1 + 3 = 4!
    #   En t2 (1 terna de fam2): quedan 8 pts -> caben 3 pares (uno de cada estrella!) -> 1 + 3 + 3 = 7 <= P_spread=7!
    #   Falta SOLO 1 par (H=8)! Pongamos m=4 con H3=6 (3 en t0, 1 en t1, 1 en t2, 1 en t3)!
    #   Chequear n=11, m=4, H3=6: q_spread=3, P_spread = 4*1 + (12-6) = 10; q1=3, q2=1, m1=1, m2=3 -> Pmax = 1*1 + 3*4 = 13!
    #   Con t0 (3 ternas + 1 par), t1 (1 terna + 3 pares), t2 (1 terna + 3 pares), t3 (1 terna + 3 pares) = 10 pares?
    #   ¡Con 3 rectas de 4 degradadas en estrella solo hay 9+1=10 pares en total!
    #   ¿Y si n=10? k'=6 -> k'-1=5 != 0 mod 3.
    #   ¿Y si n=14 (K'=4, k'=10 -> k'-1=9 == 0 mod 3!) o n=8 (K'=4, k'=4 -> k'-1=3 == 0 mod 3!!)?
    #   OH!! n=8, K'=4, k'=4 -> k' - 1 = 3 == 0 (mod 3)!!
    #   ¡CHEQUEEMOS n=8, K'=4, k'=4!!
    #   Necesitamos R1 >= 2*4 - 1 = 7!
    #   1 recta maxima L0 = {q0,q1,q2,q3} (tamano 4), y k'=4 pts exteriores {q4,q5,q6,q7}:
    #   Pongamos 1 recta secundaria de 4: {q4,q5,q6,q7} (aporta 2 a R1) -> no, mejor 5 ternas (aportan 5 a R1) + 1 recta de 4 (aporta 2) = R1 = 7!
    #   Conteo de pares de K8 = 28: L0 usa 6, {q4,q5,q6,q7} usa 6 -> quedan 16 pares entre L0 y {q4,q5,q6,q7} (bipartito K_{4,4})!
    #   Espera: ninguna terna puede usar 2 pts de L0 ni 2 pts de {q4,q5,q6,q7} -> no caben ternas!
    #   Mejor: 2 rectas de 4 que se cortan en q0: L0={0,1,2,3}, L1={0,4,5,6} (usa 12 pares; R1 += 2).
    #   Queda q7 + pares entre {1,2,3} y {4,5,6} (9 pares) + 7 pares con q7 = 16 pares!
    #   Poner 5 ternas: {1,4,7}, {2,5,7}, {3,6,7} (3 ternas por q7 -> usa 9 pares) — quedan 7 pares!
    #   No caben mas ternas (todo triangulo usaria 2 de L0 o 2 de L1)!
    #   Entonces para n=8, K'=4: L0={0,1,2,3} (6 pares), quedan 22 pares -> max ternas entre {0,1,2,3} y {4,5,6,7}:
    #   Cada terna usa 1 de L0 y 2 de {4,5,6,7} (max 6 ternas, una por cada par de {4,5,6,7}!) -> R1 = 6 < 7!
    #   Excelente! Por eso para n=8 no existe K'=4, R1>=7; el primer ejemplo es n=11 (k'=7, k'-1=6)!
    #   Y en n=11 (PG(2,3)-2, R1=16), para tener m=2, H3=4, H=5 (Rama 2 con q1=2, q2=0? No, n=11 es impar: q1=3, q2=1, m1=1, m2=1!):
    #   CHEQUEA n=11, m=2, H3=4:
    #     K_odd = 3, H3 = 4 > m = 2: k=0 -> q2=1, q1=3, m1=(4-2+1)//2=1, m2=1, h3_1=3, h3_2=1!
    #     P_spread = 2*1 + (6 - 4) = 4; O1 + O2 = 1 + 4 = 5!
    #     Con H=5: t0 lleva 3 ternas + 1 par (11 pts), t1 lleva 1 terna + 4 pares (11 pts)!
    #   ¡Y EN n=11 con K'=4, R1 >= 13, SI PODEMOS TENER 4 PARES DISJUNTOS EN t1!
    #   ¿Como? En PG(2,3) menos 2 puntos? No: en K11 = 55 pares, si usamos:
    #     - L0 = {0,1,2,3} (max, 6 pares)
    #     - L1 = {0,4,5,6}, L2 = {1,4,7,8}, L3 = {2,5,7,9}, L4 = {3,6,8,10}? Revisemos pares!
    #   Aun mas directo: tomamos AG(2,4) (16 pts, 20 rectas de 4) y quitamos 5 puntos!
    #   En AG(2,4), cualquier recta tiene 4 pts; quitamos 5 pts (ninguna recta pierde 4, varias pierden 1 o 2):
    #   En particular, quitamos 4 puntos de una recta + 1 punto exterior = 5 pts -> quedan 11 pts!
    #   En los 11 pts de AG(2,4) menos (recta R0 + pt p0):
    #     - R0 desaparece.
    #     - Las 3 paralelas a R0: 1 pasa por p0 (queda de 3), 2 no pasan por p0 (quedan de 4!).
    #     - Las 16 rectas no paralelas a R0: cada una corta a R0 en 1 pt (pierde 1 -> queda de 3),
    #       y 4 de ellas pasan por p0 (pierden 2 -> quedan de 2!! ¡4 PARES DISJUNTOS QUE CUBREN 8 PUNTOS? No, pasan por p0!).
    #     - ¡PERO ESPERA! Como las 4 rectas que pasan por p0 se cortaban SOLO EN p0 (que fue borrado!),
    #       EN Q SON **4 PARES COMPLETAMENTE DISJUNTOS ENTRE SI** (cubren 8 de los 11 puntos, exactamente los 8 fuera de la paralela por p0 que es una terna!!)!
    #     - ¡¡GENIALIDAD PURA!! VERIFIQUEMOS R1 EN AG(2,4) - (R0 U {p0})!!
    #       * Rectas de tamano 4: 2 (1 maxima L0, 1 secundaria -> aporta 2 a R1)
    #       * Rectas de tamano 3: 1 (paralela por p0) + 12 (no paralelas sin p0) = 13 ternas! (aporta 13 a R1!)
    #       * R1 = 2 + 13 = 15 >= 2*7 - 1 = 13 -> **CASO 2 DENSO!!**
    #       * k' = 11 - 4 = 7 -> **k' - 1 = 6 == 0 (mod 3) -> DISPARA SHIFT sigma = 2!!**
    #       * En t1: la terna paralela por p0 (3 pts) + los 4 pares disjuntos (8 pts) -> **H3_1 = 1, H_1 = 4!!**
    #       * En t0: una clase paralela de 4 rectas no paralelas a R0? Tiene 3 ternas (sin p0) + 1 par (la de p0)!
    #         Wait: esa par ya la usamos en t1, asi que en t0 usamos las 3 ternas de esa clase paralela + 0 pares,
    #         y si necesitamos H = 5 (para H > P_spread = 4): en t0 usamos 3 ternas de OTRA clase paralela + su par?
    #         NO: los 4 pares son de las 4 clases paralelas distintas! Así que t0 usa 3 ternas de clase C1 (y NO su par),
    #         t1 usa la terna paralela + 3 pares de C2, C3, C4 + 1 par de C1 (eso da H=4 en t1, H=0 en t0 -> total H=4).
    #         Para H=5 (> P_spread=4!), simplemente rompemos 1 terna que no usamos (de las 13 ternas!) en 3 pares (R1=14>=13!),
    #         y ponemos 1 de esos pares en t0 (en los 2 pts libres de t0? En t0 los 2 pts libres son el par de C1!).
    #         Espera: si t0 usa el par de C1, entonces t1 usa los 3 pares de C2,C3,C4 + 1 par de la terna rota!
    #         ¡SI!! Una terna de C1 tiene 1 pt en cada par de C2,C3,C4? No, tiene 3 pts; los 2 pts de C1 estan en 2 rectas distintas...
    #         Mas facil: en m=3 (t0, t1, t2): t0=3 ternas de C1, t1=3 ternas de C2, t2=terna paralela + 4 pares!
    #         Ahi n=11, m=3, H3=7 (q1=3, q2=1, m1=2, m2=1 -> Rama 2!), P_spread=3*1+(9-7)=5, O1+O2=0+4=4, H=4?
    #         Espera: con H=6 (> P_spread=5): t0 lleva C1 (3 ternas + par de C1), t1 lleva C2 (3 ternas + par de C2),
    #         t2 lleva terna paralela + pares de C3, C4 + 2 pares de ternas rotas? ¡Rompemos 2 ternas de C3/C4 -> R1 = 13 >= 13!!
    #         Aun mas simple: en m=3, H3=7 -> P_spread = 5. Con t0=3 ternas+1 par (C1), t1=3 ternas+1 par (C2),
    #         t2=terna paralela + 2 pares (C3, C4) + 2 pares disjuntos (de 2 ternas rotas en los 4 pts de C1 U C2):
    #         TOTAL H3 = 7, H = 6 > P_spread = 5, R1 = 13 = 2*7 - 1 -> CASO 2 DENSO + RAMA 2 + SHIFT sigma=2!!
    # Construyamos AG(2,4) sobre F_4 = {0,1,2,3}!
    def add4(x, y): return x ^ y
    def mul4(x, y):
        a = (x << 1) ^ (7 if x >= 2 else 0)
        return (x if y & 1 else 0) ^ (a if y & 2 else 0)
    P16 = [(x, y) for x in range(4) for y in range(4)]
    L20 = []
    # Verticales x = c
    for c in range(4):
        L20.append(frozenset((c, y) for y in range(4)))
    # y = m*x + b
    for slope in range(4):
        for b in range(4):
            L20.append(frozenset((x, add4(mul4(slope, x), b)) for x in range(4)))
    # Quitar R0 = {(x, 0)} (slope=0, b=0) y p0 = (0, 1)
    R0 = frozenset((x, 0) for x in range(4))
    p0 = (0, 1)
    Q11_raw = [p for p in P16 if p not in R0 and p != p0]
    exigir(len(Q11_raw) == 11, 'ag24_11')
    _, L11_raw = inducir(P16, L20, Q11_raw)
    Q = [f'q{i}' for i in range(11)]
    mp = {Q11_raw[i]: Q[i] for i in range(11)}
    L11 = [frozenset(mp[p] for p in F) for F in L11_raw]
    # Identificar las 4 clases paralelas no-R0 (x=c y slope=1,2,3) y la terna paralela a R0 {(x,1) sin p0}
    terna_par = frozenset(mp[(x, 1)] for x in range(1, 4))
    # Clase vertical (x=0..3): x=0 tiene 2 pts {(0,2),(0,3)} (par C0!), x=1,2,3 son 3 ternas!
    c0_ternas = [frozenset(mp[(c, y)] for y in range(1, 4)) for c in (1, 2, 3)]
    c0_par = frozenset(mp[(0, y)] for y in (2, 3))
    # Clase slope=1: y = x + b; pasa por p0=(0,1) cuando b=1 -> par c1_par!
    c1_ternas = [frozenset(mp[(x, add4(x, b))] for x in range(4) if add4(x, b) != 0) for b in (0, 2, 3)]
    c1_par = frozenset(mp[(x, add4(x, 1))] for x in range(4) if add4(x, 1) != 0 and (x, add4(x, 1)) != p0)
    # Clase slope=2: pasa por (0,1) cuando b=1 -> c2_par!
    c2_par = frozenset(mp[(x, add4(mul4(2, x), 1))] for x in range(4)
                       if add4(mul4(2, x), 1) != 0 and (x, add4(mul4(2, x), 1)) != p0)
    # Clase slope=3: pasa por (0,1) cuando b=1 -> c3_par!
    c3_par = frozenset(mp[(x, add4(mul4(3, x), 1))] for x in range(4)
                       if add4(mul4(3, x), 1) != 0 and (x, add4(mul4(3, x), 1)) != p0)
    # Para t2: ya tenemos terna_par (3 pts) + c2_par (2 pts) + c3_par (2 pts) = 7 pts; quedan 4 pts = c0_par U c1_par!
    # Romper 2 ternas de slope=2 y slope=3 que contengan un par dentro de c0_par U c1_par!
    rest4 = c0_par | c1_par
    exigir(len(rest4) == 4 and len(terna_par | c2_par | c3_par | rest4) == 11, 'particion_11')
    # Buscar 2 pares disjuntos en rest4 que NO sean c0_par ni c1_par, y que esten en ternas distintas (no en c0_ternas, c1_ternas, terna_par)!
    c0_list = list(c0_par)
    c1_list = list(c1_par)
    # Emparejar cruzado: p_a = {c0[0], c1[0]}, p_b = {c0[1], c1[1]}
    p_a = frozenset((c0_list[0], c1_list[0]))
    p_b = frozenset((c0_list[1], c1_list[1]))
    # Encontrar que rectas de L11 contienen p_a y p_b (verificar que son ternas fuera de c0_ternas, c1_ternas, terna_par!)
    F_a = next(F for F in L11 if p_a.issubset(F))
    F_b = next(F for F in L11 if p_b.issubset(F))
    if len(F_a) != 3 or len(F_b) != 3 or F_a == F_b or F_a in c0_ternas + c1_ternas or F_b in c0_ternas + c1_ternas:
        p_a = frozenset((c0_list[0], c1_list[1]))
        p_b = frozenset((c0_list[1], c1_list[0]))
        F_a = next(F for F in L11 if p_a.issubset(F))
        F_b = next(F for F in L11 if p_b.issubset(F))
    exigir(len(F_a) == 3 and len(F_b) == 3 and F_a != F_b
           and F_a not in c0_ternas + c1_ternas and F_b not in c0_ternas + c1_ternas, 'romper_2_ternas_ag24')
    # Armar rectas de Q + T (T = {t0, t1, t2})
    T = ['t0', 't1', 't2']
    grandes_Q = [F for F in L11 if len(F) >= 3 and F != F_a and F != F_b]
    rectas_A5 = []
    for F in grandes_Q:
        if F in c0_ternas:
            rectas_A5.append(list(F) + ['t0'])
        elif F in c1_ternas:
            rectas_A5.append(list(F) + ['t1'])
        elif F == terna_par:
            rectas_A5.append(list(F) + ['t2'])
        else:
            rectas_A5.append(list(F))
    rectas_A5.append(list(c0_par) + ['t0'])
    rectas_A5.append(list(c1_par) + ['t1'])
    rectas_A5.append(list(c2_par) + ['t2'])
    rectas_A5.append(list(c3_par) + ['t2'])
    rectas_A5.append(list(p_a) + ['t2'])
    rectas_A5.append(list(p_b) + ['t2'])
    L = completar_rectas(Q + T, rectas_A5)
    casos.append(('A_Caso2_denso_sigma2_11x3', 'A', Q, T, L, [(2, 1), (1, 1)]))

    # --- A-6: Caso 3A escaso (K'=4, n=9, k'=5, R1=3 < 5 -> Subcaso 3A!) + Rama 1 ---
    Q = [f'q{i}' for i in range(9)]
    T = ['t0', 't1']
    # L0 = {q0,q1,q2,q3} (K'=4), 3 ternas secundarias (R1 = 3 < k' = 5 -> Caso 3A!)
    L = completar_rectas(Q + T, [
        ['q0', 'q1', 'q2', 'q3'],
        ['q0', 'q4', 'q5', 't0'],
        ['q1', 'q6', 'q7', 't0'],
        ['q2', 'q4', 'q6', 't1'],
        ['q2', 'q8', 't0'],
        ['q5', 'q7', 't1'],
        ['q3', 't0', 't1'],
    ])
    casos.append(('A_Caso3A_escaso_9x2', 'A', Q, T, L, [(2, 1), (3, 2)]))

    # --- A-7: Caso 3B TVI discreto (K'=4, n=9, k'=5, R1=7 in [5, 8], r* >= 1!) + Rama 2 eje partido ---
    # L0 = {q0,q1,q2,q3} (K'=4, k'=5), 1 secundaria de 4: {q0,q4,q5,q6} (aporta 2) + 5 ternas (aportan 5 -> R1=7 in [5,8]!)
    # Con q1_act = 2, q2_act = 1 (en m=3: H3=4 -> q1=3, q2=1? No, n=9 -> q1=3, q2=1, m1=1, m2=2;
    # mejor m=2, H3=5 -> q1=3, q2=1 no: en n=9, m=2, H3=4 -> k=0, q2=1, q1=3, m1=1, m2=1, h3_1=3, h3_2=1 -> q1_act=3, q2_act=1!
    # Con q2_act=1: u=0 -> 3u=0; lam(0) = R1 - k = 7 - 5 = 2 > 0 -> f(0)=0 -> r*=0!
    # Para r* >= 1 necesitamos q2_act >= 2 (u=1 -> 3u = 3 in [lam, k-1]!) o lam(0) == 0 (R1 == k)!
    # ¡CHEQUEA R1 == k = 5 con q1_act=2, q2_act=1!!
    #   R1 = 5, k = 5 -> lam(0) = 0 <= 3*0 = 0 < 5 -> f(0) = 1 > 0!
    #   Wait: si r_z + r_y = 2 + 1 = 3, entonces R1 - (r_z + r_y) = 5 - 3 = 2 < 5 -> cae en 3A!
    # Para caer en 3B con r* >= 1 necesitamos:
    #   R1 - (rz + ry) >= k  Y  f(0) >= 1 (es decir existe 0 <= u < q2_act con R1 - k <= 3u < k)!
    # ¡Facil! Tomar n=10, K'=4, k'=6: rz <= 2, ry <= 2.
    #   q1_act = 3 (3t = 0, 3 < 6 -> rz = 2), q2_act = 2 (3u = 0, 3 < 6 -> ry = 2)!
    #   No: en n=10, K2=2 -> q1=2, q2=0 (no tiene q2=2).
    #   Tomar n=12, K'=4, k'=8 (rmax = 4, K2 = 4):
    #     q2 = 2, q1 = 4 (3t in {0,3,6} -> rz=3; 3u in {0,3} -> ry=2)!
    #     Elegir R1 = 13? Wait: 13 < 2*8 - 1 = 15, R1 - (3+2) = 8 >= k = 8 -> SUBCASO 3B!!
    #     lam(0) = 13 - 8 = 5: {3u : 5 <= 3u < 8} = {6} (requiere q2_act >= 3!).
    #     Si R1 = 11 (con q1_act=2, q2_act=1? No, rz=2, ry=1 -> 11 - 3 = 8 >= 8 -> SUBCASO 3B!!):
    #       lam(0) = 11 - 8 = 3!
    #       Con q2_act = 2 (3u in {0, 3}): ry = 2, rz = 2 (para q1_act=2), R1 = 12:
    #       12 - 4 = 8 >= 8, lam(0) = 4 > 3!
    #       Con R1 = 11, q1_act = 2, q2_act = 2? 11 - 4 = 7 < 8 (cae en 3A!).
    #     ¡Mejor: n=13, K'=4, k'=9 -> 2k'-1 = 17!
    #       Con q1_act = 3 (3t = 0,3,6 -> rz=3), q2_act = 2 (3u = 0,3 -> ry=2) -> rz + ry = 5!
    #       Elegir R1 = 14 (14 - 5 = 9 >= 9 -> SUBCASO 3B!!): lam(0) = 14 - 9 = 5! No incluye 3!
    #       Elegir q2_act = 3 (n=15, K'=4, k'=11, q1=5, q2=3, rz=4, ry=3 -> rz+ry=7, R1=18: lam(0)=7, 3u=9? NO: u=0,1,2 -> 3u=0,3,6 < 7!).
    #       ¡ESPERA! Cuando q1_act = 4, q2_act = 2 en n=12, k'=8: q2_act=2 tiene u=0,1 (max 3u = 3)!
    #       Para que 3(q2_act - 1) >= R1 - k >= rz + ry >= 2*q2_act - 1:
    #         Necesitamos 3*q2_act - 3 >= rz + ry!
    #         Con q1_act = q2_act + 2 (si 3*q1_act <= k): rz = q2_act + 2, ry = q2_act -> rz + ry = 2*q2_act + 2!
    #         Entonces 3*q2_act - 3 >= 2*q2_act + 2 <=> q2_act >= 5!
    #         ¡O si 3*(q1_act - 1) >= k (por ej. q1_act = 4, k = 8 -> rz = 3)!
    #         Con q1_act = 3, q2_act = 2, k = 6 (n=10, K'=4): rz=2, ry=2 -> rz+ry=4, 3*(2-1)=3 < 4.
    #         Con q1_act = 4, q2_act = 3, k = 9 (n=13, K'=4, tail: q1=4, q2=3!):
    #           rz = 3 (0,3,6), ry = 3 (0,3,6) -> rz + ry = 6!
    #           R1 = 15 (15 - 6 = 9 >= k = 9, y 15 < 2*9 - 1 = 17 -> SUBCASO 3B!!):
    #           lam(0) = 15 - 9 = 6 <= 3*2 = 6 < 9 -> f(0) = 1!!
    #           r = 1: lam(1) = 5 -> f(1) = 1 == r* -> **r* = 1 EXACTAMENTE!!**
    #   ¡WOW! Probemos Directamente ideal_dos_caras en un caso real n=13, K'=4, R1=15, q1=4, q2=3 (r*=1)
    #   (como test unitario del Lema de Dos Caras, ademas de incrustarlo en un Teorema A con n=13, m=2!)
    #   En n=13, K'=4: PG(2,3) tiene 13 pts, 13 rectas de 4 (R1 = 12*2 = 24).
    #   Si degradamos 9 rectas de 4 secundarias en (1 terna + 3 pares): R1 = 24 - 9 = 15!!
    #   Quedan 1 recta maxima de 4 + 3 secundarias de 4 + 9 ternas + 27 pares!
    #   ¡Y 9 ternas >= 4 + 3 = 7!
    P_pg, L_pg = pg2(3)
    Q13 = [f'q{i}' for i in range(13)]
    mp13 = {P_pg[i]: Q13[i] for i in range(13)}
    L_pg_named = [[mp13[x] for x in F] for F in L_pg]
    # L_pg_named[0] = max (4), L_pg_named[1..3] = 3 secundarias de 4, L_pg_named[4..12] = 9 ternas (borrando 1 pt de c/u)
    ternas13 = [F[:3] for F in L_pg_named[4:]]
    rectas_Q13 = completar_rectas(Q13, L_pg_named[:4] + ternas13)
    # Verificar ls de Q13 (R1 = 3*2 + 9*1 = 15!)
    # Armar Teorema A con m=2 (t0, t1), H3=7 (4 ternas en t0? No, 4*3=12<=13! Buscamos 4 ternas disjuntas en ternas13?
    # En PG(2,3) dos rectas siempre se cortan en 1 pt, pero al borrar 1 pt de cada una pueden ser disjuntas!
    # Para probar TVI r*=1 en ideal_dos_caras directamente (y en Teorema A con w=1,a=1 para que sea rapidisimo!):
    # Hagamos test directo de ideal_dos_caras en Q13 (verifica ideal puro + Hilbert + avoidance!),
    # Y en Teorema A armemos n=13, m=2 con H3=7 usando 4 ternas disjuntas en t0 y 3 en t1 (construidas directo):
    #   L0 = {0,1,2,3}, L1={0,4,5,6}, L2={1,4,7,8}, L3={2,5,7,9} (4 rectas de 4 -> R1 += 6)
    #   + 9 ternas (R1 = 15): 4 disjuntas para t0: {3,4,10}, {0,7,11}, {1,5,12}, {2,6,8}? Revisar choques:
    #     (0,7) libre, (1,5) libre, (2,6) libre, (3,4) libre!
    #     3 disjuntas para t1: {3,5,11}, {0,8,9}, {1,6,10} -> todos libres!
    #     + 2 ternas mas (para llegar a 9): {2,4,12}, {3,7,12}? (7,12) libre, (3,12) libre, (3,7) libre!
    #   Chequear pares duplicados en esas 4 de 4 + 9 ternas!
    T2 = ['t0', 't1']
    # Para m=2, n=13, H3=7: tail! q1=4, q2=3, m1=1, m2=1, h3_1=4, h3_2=3!
    # P_spread(q=4) = 2*0 + (8-7) = 1; O1+O2 = 0 + 2 = 2! Con H=2 (2 pares en t1, en los 4 pts fuera de sus 3 ternas!)
    # Los 4 pts de Q13 fuera de {3,5,11},{0,8,9},{1,6,10} son {2,4,7,12}: {2,7} libre, {4,12} en terna {2,4,12} -> usar {2,4,11}? no!
    # Cambiar ultimas 2 ternas a {0,10,12}, {1,9,11} -> entonces en {2,4,7,12} quedan libres {2,4} y {7,12}!
    # Verificar:
    #   L0={0,1,2,3}, L1={0,4,5,6}, L2={1,4,7,8}, L3={2,5,7,9}
    #   t0 (4 ternas): {3,4,10}, {0,7,11}, {1,5,12}, {2,6,8}
    #   t1 (3 ternas): {3,5,11}, {0,8,9}, {1,6,10}
    #   otras 2 ternas: {0,10,12}, {1,9,11}
    #   t1 (2 pares en {2,4,7,12}): {2,4}, {7,12} -> {2,4} libre? L0={0,1,2,3},L1={0,4,5,6},L2={1,4,7,8},L3={2,5,7,9} -> SI!
    #   {7,12} libre? SI!
    #   {0,10,12}: (0,10) libre, (0,12) libre, (10,12) libre!
    #   {1,9,11}: (1,9) libre, (1,11) libre, (9,11) libre!
    L_A7 = completar_rectas(Q13 + T2, [
        ['q0', 'q1', 'q2', 'q3'],
        ['q0', 'q4', 'q5', 'q6'],
        ['q1', 'q4', 'q7', 'q8'],
        ['q2', 'q5', 'q7', 'q9'],
        ['q3', 'q4', 'q10', 't0'],
        ['q0', 'q7', 'q11', 't0'],
        ['q1', 'q5', 'q12', 't0'],
        ['q2', 'q6', 'q8', 't0'],
        ['q3', 'q5', 'q11', 't1'],
        ['q0', 'q8', 'q9', 't1'],
        ['q1', 'q6', 'q10', 't1'],
        ['q0', 'q10', 'q12'],
        ['q1', 'q9', 'q11'],
        ['q2', 'q4', 't1'],
        ['q7', 'q12', 't1'],
    ])
    casos.append(('A_Caso3B_TVI_tail_13x2', 'A', Q13, T2, L_A7, [(1, 1), (2, 1)]))

    # --- A-8: Rama 3 del Teorema A (P_spread < H < O1 + O2)! ---
    # Ejemplo minimo donde se activa Rama 3: n=6, m=3, H3=2, H=3?
    # Chequeemos: n=6, m=3, H3=2 -> q_spread=2, P_spread = 3*0 + (6-2) = 4 (no).
    # n=8, m=3, H3=2 -> q_spread=2, P_spread = 3*1 + (6-2) = 7; q1=2, q2=0, m1=1, m2=2 -> O1+O2 = 1+0=1 (no).
    # n=8, m=2, H3=3 -> q_spread=2, P_spread = 2*1 + (4-3) = 3; q1=2, q2=0, m1=2, m2=0 -> m2=0!
    # Con n=8, m=2, H3=3, H=4: P_spread = 3 < H = 4 <= P_one(2) = 3? No, P_one(2) = 3!
    # Necesitamos q_spread > q1! O sea H3 >= q1 + 1 y q_max >= q1 + 1!
    # Ejemplo: n=9 (rmax=3, odd), m=3, H3=2 -> q_spread=2, P_spread = 3*1 + (6-2) = 7;
    #   q1=1, m2=0 -> Pmax = 3*3 + (3-2) = 10! Con H=8 -> P_spread=7 < H=8 <= 10 -> RAMA 3!!
    # ¡Facilisimo de realizar! Q = 9 pts con 2 ternas {0,1,2}, {3,4,5}, T = {t0,t1,t2}:
    #   t0: {0,1,2} + 3 pares ({3,6},{4,7},{5,8})
    #   t1: {3,4,5} + 3 pares ({0,6},{1,7},{2,8})
    #   t2: 2 pares ({0,7},{1,8}) -> total H3=2, H=8, V=0!
    Q9 = [f'q{i}' for i in range(9)]
    T3 = ['t0', 't1', 't2']
    L_A8 = completar_rectas(Q9 + T3, [
        ['q0', 'q1', 'q2', 't0'], ['q3', 'q6', 't0'], ['q4', 'q7', 't0'], ['q5', 'q8', 't0'],
        ['q3', 'q4', 'q5', 't1'], ['q0', 'q6', 't1'], ['q1', 'q7', 't1'], ['q2', 'q8', 't1'],
        ['q0', 'q7', 't2'], ['q1', 'q8', 't2'],
    ])
    casos.append(('A_Rama3_9x3', 'A', Q9, T3, L_A8, [(2, 1), (3, 2)]))

    # --- B-1: Rama B0 (H=0) con regimen a < w < 2a Y w >= 2a ---
    Q4 = [f'q{i}' for i in range(4)]
    T7 = [f't{i}' for i in range(7)]
    # T = Fano PG(2,2) (7 ternas); 5 ternas en (1,3) repartidas 2,1,1,1 en q0..q3 -> c no trivial!
    fano = [[0,1,3],[1,2,4],[2,3,5],[3,4,6],[4,5,0],[5,6,1],[6,0,2]]
    # Dos ternas disjuntas en Fano no existen (todo par de rectas se corta en 1 pt!), asi que cada q lleva <= 1 terna de Fano!
    # Con 4 ternas de Fano en q0..q3 (1 c/u) + V=4 pares? En Fano no hay pares libres!
    # Rompamos 2 rectas de Fano en pares -> quedan 5 ternas y 6 pares!
    # Mejor: T = AG(2,3) menos 1 pt (8 pts, 8 ternas, 4 pares) -> q0 lleva 2 ternas disjuntas!
    # En 7 pts, 2 ternas disjuntas {0,1,2}, {3,4,5}, mas {0,3,6}, {1,4,6}, {2,5,6} (5 ternas!)
    L_B1 = completar_rectas(Q4 + T7, [
        ['q0', 't0', 't1', 't2'], ['q0', 't3', 't4', 't5'],
        ['q1', 't0', 't3', 't6'], ['q1', 't1', 't5'], ['q1', 't2', 't4'],
        ['q2', 't1', 't4', 't6'], ['q2', 't0', 't5'], ['q2', 't2', 't3'],
        ['q3', 't2', 't5', 't6'], ['q3', 't0', 't4'], ['q3', 't1', 't3'],
    ])
    casos.append(('B_B0_H0_4x7', 'B', Q4, T7, L_B1, [(3, 2), (3, 1), (2, 2)]))

    # --- B-2: Rama B4 FORZANDO ew=1 (unidad persistente (n-3,0,0) en G_Q^0!) ---
    # n=5 (impar, p=2), m=7 (d=1, q=2), H=7 (R=5 == 2 mod 3), V3=7!
    # Chequeo: n*q - ceil(2*5/3) = 10 - 4 = 6 < 7 = V3 -> FORZADO ew = 1!!
    # Realizable: Q = 5 pts en pos general (10 pares -> usamos 7 pares en H=7), T = 7 pts con 7 ternas (NO Fano,
    # necesitamos 2 pares de ternas disjuntas para q0 y q1 -> 7 pts: {0,1,2},{3,4,5} en q0; {0,3,6},{1,4,6} chocan en 6!
    # Para 2 ternas disjuntas en q0 Y 2 en q1 sobre 7 pts:
    #   q0: {0,1,2}, {3,4,5}  (libre: t6 -> 1 arista de Q en t6)
    #   q1: {0,3,6}, {1,4,5}? choca (4,5)! -> {1,5,?} necesita 3 pts sin repetir par con {0,1,2},{3,4,5},{0,3,6}:
    #       pares libres de {1,2,4,5}: (1,4),(1,5),(2,4),(2,5) — no hay triangulo!
    #   Para 2 ternas disjuntas en q0 y 2 en q1 basta m=8 (d=2, q=2, n=5, p=2):
    #     R = H - 2*2 = H - 4; para ew=1 basta R = 1 (H = 5) y V3 = 10!! No, 3(10)+10 = 40 = 5*8!
    #     Chequeo n=5, m=8 (d=2, q=2): R = 5 - 4 = 1 -> ceil(2/3) = 1 -> n*q - 1 = 9 < 10 = V3 -> FORZADO ew = 1!!
    #     Realizable con m=8, V3=10? En 8 pts, L3(8) <= floor(8*3/3) = 8 < 10!
    #   Con n=3, m=8 (d=2, q=2, p=1): H = 3 (R = 3 - 2 = 1 -> ceil(2/3) = 1), V3 = 6 <= L3(8) = 8!
    #     3(6) + 2(3) = 24 = 3*8!! n*q - ceil(2R/3) = 6 - 1 = 5 < 6 = V3 -> **FORZADO ew = 1!!**
    #     ¡REALIZABLE CON 3 PUNTOS EN Q Y 8 EN T!!
    #     Cada punto q0, q1, q2 lleva 2 ternas disjuntas de T (usa 6 pts de T, deja 2 pts de T para sus 2 aristas de K3!):
    #     En T = {t0..t7} (8 pts):
    #       q0 (evita t6, t7): {t0,t1,t2}, {t3,t4,t5}
    #       q1 (evita t0, t7): {t1,t3,t6}, {t2,t4,t6}? choca t6! -> {t1,t3,t6}, {t2,t5,t6}? no!
    #         Los 6 pts de q1 son {t1,t2,t3,t4,t5,t6}: 2 ternas disjuntas evitando pares de {012, 345}:
    #         ¡{t1,t3,t6} y {t2,t4,t?}! Necesita 2 ternas con 1 pt en {1,2}, 1 en {3,4,5}, 1 en {6}? Solo hay un t6!
    #         Asi que para q1, los 2 pts libres de q1 (donde van sus 2 pares de Q) deben estar en {t0..t5}, NO t6 y t7!
    #       ¡Facil! Las 3 rectas (2,1) van a t6, t7, y t0:
    #         {q0, q1, t7}, {q0, q2, t6}, {q1, q2, t5}!
    #       Entonces:
    #         q0 (libre de t6, t7): 2 ternas en {0,1,2,3,4,5} -> {0,1,2}, {3,4,5}
    #         q1 (libre de t5, t7): 2 ternas en {0,1,2,3,4,6} -> {0,3,6}, {1,4,?}? Quedan {1,2,4}: (1,2) ya usada!
    #       Poner 1 pt de cada terna de q0 en los 2 libres!
    #       Mejor: en T = AG(2,3) (9 pts) menos 1 pt = 8 pts (4 clases paralelas, cada una tiene 2 ternas + 1 par!):
    #       Clase 0: T0a, T0b (y par P0) -> dar T0a, T0b a q0; sus 2 pts libres son P0!
    #       Clase 1: T1a, T1b (y par P1) -> dar T1a, T1b a q1; sus 2 pts libres son P1!
    #       Clase 2: T2a, T2b (y par P2) -> dar T2a, T2b a q2; sus 2 pts libres son P2!
    #       ¡P0, P1, P2 son 3 rectas por el punto borrado de AG(2,3), asi que son DISJUNTAS (no se cortan en T)!
    #       Necesitamos que P0 corte a P1 (para {q0,q1,t}), P0 a P2, P1 a P2!
    #       En 8 pts = Z_8: simplemente 3 pares de ternas en AG(2,3) con un punto distinto borrado? No:
    #       ¡T = 8 puntos, 6 ternas sin choques con 3 puntos comunes de los complementos!:
    #       Sea t_01 = t7, t_02 = t6, t_12 = t5:
    #         q0 evita {t6, t7} -> 6 pts {0,1,2,3,4,5}
    #         q1 evita {t5, t7} -> 6 pts {0,1,2,3,4,6}
    #         q2 evita {t5, t6} -> 6 pts {0,1,2,3,4,7}
    #       En {0,1,2,3,4} (5 pts, 10 pares) + {5,6,7} (3 pts):
    #         q0: {0,1,5}, {2,3,4}  (usa 01,05,15, 23,24,34)
    #         q1: {0,2,6}, {1,3,4}? (3,4) usada! -> {0,2,6} + {1,3,?}: sin 5 ni 7 solo queda 4!
    #       Por doble conteo: en {0,1,2,3,4} cada par de ternas usa 1 terna dentro de {0..4} (3 pares de K5) + 1 terna con {5/6/7} (1 par de K5) = 4 pares de K5;
    #       3*4 = 12 > 10 = C(5,2)! ¡Por eso 3 pts comunes de complementos no caben en m=8!
    #   ¡SOLUCION INMEDIATA: n=3, m=10 (d=1, q=3, p=1) o n=3, m=11 (d=2, q=3, p=1)!
    #   Con n=3, m=11 (d=2, q=3, p=1), H=3 (R = 3 - 2 = 1 -> ceil(2/3)=1), V3 = 9 <= L3(11) = 18:
    #     3(9) + 2(3) = 33 = 3*11!! n*q - 1 = 8 < 9 = V3 -> **FORZADO ew = 1!!**
    #     En {0..7} (8 pts, 28 pares) + {8,9,10} (3 pts): cada q_i usa 3 ternas en 9 pts = 2 ternas en {0..7} (6 pares) + 1 terna con su pt extra (1 par) = 7 pares de K8;
    #     3*7 = 21 <= 28!! ¡SOBRAN 7 PARES!
    #     Construyamos las 9 ternas explicitas en T = {t0..t10}:
    #       {q0,q1,t10}, {q0,q2,t9}, {q1,q2,t8}:
    #       q0 (en {0..8}):   {0,1,2}, {3,4,5}, {6,7,8}
    #       q1 (en {0..7,9}): {0,3,6}, {1,4,7}, {2,5,9}
    #       q2 (en {0..7,10}):{0,4,10}, {1,3,7}? (3,7) libre! {2,5,6}? (2,5) usada!
    #         Usar cuadrado latino 3x3 sobre {0..8}:
    #           filas:    {0,1,2}, {3,4,5}, {6,7,8} -> q0 (sin 9,10)!
    #           columnas: {0,3,6}, {1,4,7}, {2,5,8} -> reemplazar 8 por 9: {0,3,6}, {1,4,7}, {2,5,9} -> q1 (sin 8,10)!
    #           diag1:    {0,4,8}, {1,5,6}, {2,3,7} -> reemplazar 8 por 10: {0,4,10}, {1,5,6}, {2,3,7} -> q2 (sin 8,9)!
    #         ¡CERO PARES REPETIDOS! (Son 3 clases paralelas de AG(2,3) con 8 reemplazado por 9 y 10!)
    Q3 = ['q0', 'q1', 'q2']
    T11 = [f't{i}' for i in range(11)]
    L_B2 = completar_rectas(Q3 + T11, [
        ['q0', 'q1', 't10'], ['q0', 'q2', 't9'], ['q1', 'q2', 't8'],
        ['q0', 't0', 't1', 't2'], ['q0', 't3', 't4', 't5'], ['q0', 't6', 't7', 't8'],
        ['q1', 't0', 't3', 't6'], ['q1', 't1', 't4', 't7'], ['q1', 't2', 't5', 't9'],
        ['q2', 't0', 't4', 't10'], ['q2', 't1', 't5', 't6'], ['q2', 't2', 't3', 't7'],
    ])
    casos.append(('B_B4_ew1_persistente_3x11', 'B', Q3, T11, L_B2, [(2, 1), (3, 2)]))

    # --- B-3: Rama B4 con saltos c_{j-1} = c_j + 1 en regimen a < w < 2a! ---
    # n=3, m=7 (d=1, q=2), H=1, V3=5, V=2 -> c = [2, 1, 2], req = 1 <= 2 = V!
    # Regimen w=3, a=2 (a < w < 2a) prueba 2a - a = a <= w en col 0 -> col 1!
    Q3 = ['q0', 'q1', 'q2']
    T7 = [f't{i}' for i in range(7)]
    # 5 ternas en T7 (2 en q0, 2 en q1, 1 en q2): q0 tiene {0,1,2},{3,4,5}, q1 tiene {0,3,6},{1,4,?}? No, en 7 pts solo caben 2 disjuntas en 1 punto!
    # Con {q0,q1,t6}: q0 usa 2 ternas en {0..5}, q1 usa 1 terna + 1 par en {0..5}, q2 usa 2 ternas en {0..6}!
    # Exacto: q0: {0,1,2},{3,4,5}; q2: {0,3,6},{1,4,?} -> no, en 7 pts 2 ternas disjuntas + 2 ternas disjuntas = 4 ternas de K_{3,3} no!
    # Con {q1,q2,t6}, q0: {0,1,2},{3,4,5} (V3+=2); q1: {0,3,6} (no, evita t6!) -> q1: {0,3,4}? (3,4) usada!
    # En 7 pts, max ternas con H=1, V3=5, V=2: 1 terna en q0, 2 en q1, 2 en q2 -> mismo!
    # Usar V3=5 con grados (2, 2, 1) requiere 2 conjuntos de 2 ternas disjuntas en 7 pts:
    #   S1 = {0,1,2},{3,4,5}; S2 = {0,3,6},{1,4,5}? (4,5) usada!
    #   ¡Imposible en 7 pts tener dos pares de ternas disjuntas! (Bipartito K_{3,3} no tiene K3!)
    #   ¡Usar n=3, m=10 (d=1, q=3), H=1, V3=8, V=2 -> c = [3, 2, 3], req = 1 <= 2 = V!!
    #   Chequeo: m=10, r=[1], eff_h=[9, 10, 10], caps=[3, 3, 3], H=1, V3=8, V=2 ->
    #   B4(d=1, H=1 >= p=1): c_last=3, A=5 en par (9,10) -> S=[5], u=2 (par), l=9 (impar) -> c=[3, 2, 3]!!
    #   ¡DISPARA SALTO 3 -> 2 EN COL 0 -> COL 1 CON req = 1 <= 2 = V!
    #   Realizable en T10 = AG(2,3) (9 pts) U {t9}:
    #     q0: clase 0 de AG(2,3) = {0,1,2},{3,4,5},{6,7,8} (3 ternas!)
    #     q1: clase 1 = {0,3,6},{1,4,7},{2,5,8} (3 ternas!)
    #     q2: 2 ternas de clase 2 ({0,4,8},{1,5,6}) + 2 pares ({2,9},{3,7})? No, (3,7) esta en clase 3!
    #     Y {q0, q1, t9} (H = 1, t9 libre de q0 y q1!!)!
    #     Verificar V=2 en q2: {2,9} libre, {3,7} libre -> H=1, V3=8, V=2!
    #     (Y para disparar +sort en el MISMO matroide, omitir los 2 pares -> V=0 < req=1 -> DISPARA sorted(c) = [2,3,3]!!)
    T10 = [f't{i}' for i in range(10)]
    L_B3_conV = completar_rectas(Q3 + T10, [
        ['q0', 'q1', 't9'],
        ['q0', 't0', 't1', 't2'], ['q0', 't3', 't4', 't5'], ['q0', 't6', 't7', 't8'],
        ['q1', 't0', 't3', 't6'], ['q1', 't1', 't4', 't7'], ['q1', 't2', 't5', 't8'],
        ['q2', 't0', 't4', 't8'], ['q2', 't1', 't5', 't6'],
        ['q2', 't2', 't9'], ['q2', 't3', 't7'],
    ])
    casos.append(('B_B4_salto_req1_3x10', 'B', Q3, T10, L_B3_conV, [(3, 2), (2, 1)]))

    # El mismo con V=0 para disparar +sort!
    L_B3_sort = completar_rectas(Q3 + T10, [
        ['q0', 'q1', 't9'],
        ['q0', 't0', 't1', 't2'], ['q0', 't3', 't4', 't5'], ['q0', 't6', 't7', 't8'],
        ['q1', 't0', 't3', 't6'], ['q1', 't1', 't4', 't7'], ['q1', 't2', 't5', 't8'],
        ['q2', 't0', 't4', 't8'], ['q2', 't1', 't5', 't6'],
    ])
    casos.append(('B_B4_sorted_fallback_3x10', 'B', Q3, T10, L_B3_sort, [(3, 2), (2, 1)]))

    # --- B-4: Rama B1 (d=0, H >= 3p), Rama B2 (d=0, m impar, V3 chico), Rama B3 (d=0, pack3) ---
    # B1: n=2 (p=1), m=6 (d=0), H=4 >= 3p=3, V3=1, V=1 -> 3(1)+2(4)+2(1)=13? No, 2*6=12 -> H=3, V3=1, V=1!
    Q2 = ['q0', 'q1']
    T6 = [f't{i}' for i in range(6)]
    # No: H <= C(2,2) = 1 en n=2! Necesitamos n=4 (p=2, C(4,2)=6 >= 3p=6!), m=6, H=6, V3=2, V=2!
    # 3(2) + 2(6) + 2(2) = 22 <= 24 = 4*6!
    Q4 = [f'q{i}' for i in range(4)]
    # 6 pares de Q4 van a t0..t5: en K4 hay 3 emparejamientos perfectos de 2 pares:
    #   {q0,q1,t0}, {q2,q3,t1}, {q0,q2,t2}, {q1,q3,t3}, {q0,q3,t4}, {q1,q2,t5}
    # Cada q_i usa 3 pts de T6 en H, dejando 3 pts libres de T6!
    #   q0 libre: {t1,t3,t5} -> terna (1,3)!
    #   q1 libre: {t1,t2,t4} -> terna (1,3)! (corta a {1,3,5} solo en t1 -> OK!)
    #   q2 libre: {t0,t3,t4} -> par {t0,t3} (V+=1)!
    #   q3 libre: {t0,t2,t5} -> par {t0,t2} (V+=1)!
    L_B4 = completar_rectas(Q4 + T6, [
        ['q0', 'q1', 't0'], ['q2', 'q3', 't1'],
        ['q0', 'q2', 't2'], ['q1', 'q3', 't3'],
        ['q0', 'q3', 't4'], ['q1', 'q2', 't5'],
        ['q0', 't1', 't3', 't5'],
        ['q1', 't1', 't2', 't4'],
        ['q2', 't0', 't3'],
        ['q3', 't0', 't2'],
    ])
    casos.append(('B_B1_d0_H>=3p_4x6', 'B', Q4, T6, L_B4, [(3, 2), (2, 1)]))

    # B2 (d=0, m=9 impar, H=3 < 3p=6, V3=1 < n_inact_pack=2!): n=4, m=9, H=3, V3=1, V=11
    Q4 = [f'q{i}' for i in range(4)]
    T9 = [f't{i}' for i in range(9)]
    # H=3: {q0,q1,t0},{q0,q2,t1},{q1,q2,t2}; V3=1: {q3,t0,t1,t2}; V=10 pares en {t3..t8} etc.
    L_B5 = completar_rectas(Q4 + T9, [
        ['q0', 'q1', 't0'], ['q0', 'q2', 't1'], ['q1', 'q2', 't2'],
        ['q3', 't0', 't1', 't2'],
        ['q0', 't3', 't4'], ['q0', 't5', 't6'], ['q0', 't7', 't8'],
        ['q1', 't3', 't5'], ['q1', 't4', 't7'], ['q1', 't6', 't8'],
        ['q2', 't3', 't6'], ['q2', 't4', 't8'], ['q2', 't5', 't7'],
        ['q3', 't3', 't7'], ['q3', 't4', 't6'], ['q3', 't5', 't8'],
    ])
    casos.append(('B_B2_d0_impar_V3chico_4x9', 'B', Q4, T9, L_B5, [(3, 2), (2, 1)]))

    # B3 (d=0, m=9, H=3 < 3p=6, V3=9 >= n_inact_pack=2!): n=4, m=9, H=3, V3=9, V=0
    # T = AG(2,3) (4 clases paralelas de 3 ternas = 12 ternas!):
    #   q0: clase 0 (3 ternas); q1: clase 1 (3 ternas); q2: 2 ternas de clase 2 (sobran 3 pts -> {t2,t4,t6}? no, la 3ra terna!);
    #   Con H=3 necesitamos 3 pares de Q: {q0,q1,t?}, {q0,q2,t?}, {q1,q2,t?} -> mejor usar q2 y q3 con 2 ternas cada uno,
    #   pero q0 usa los 9 pts -> no deja pt libre para H!
    #   Asi que con V3=9 en 4x9: grados (2, 2, 2, 3) -> q0,q1,q2 usan 6 pts (dejan 3 libres c/u para H!), q3 usa 9 pts (3 ternas)!
    #   q3 = clase 0 ({012, 345, 678});
    #   q0 = 2 ternas de clase 1 ({036, 147}), libres {2,5,8};
    #   q1 = 2 ternas de clase 2 ({048, 156}), libres {2,3,7};
    #   q2 = 2 ternas de clase 3 ({057, 138}), libres {2,4,6};
    #   ¡t2 esta libre en q0, q1, q2! Wait: {q0,q1,t2}, {q0,q2,t?}? En q0 y q2 solo t2 es comun!
    #   Intercambiar que terna se omite en clase 1 y clase 2 para que haya 3 puntos comunes distintos!
    #   Clase 1: {036, 147, 258}; Clase 2: {048, 156, 237}; Clase 3: {057, 138, 246}.
    #   Omisiones:
    #     q0 omite {2,5,8}, q1 omite {1,5,6} (comun t5 -> {q0,q1,t5}!),
    #     q2 omite {2,4,6} (comun con q0: t2 -> {q0,q2,t2}!; comun con q1: t6 -> {q1,q2,t6}!!)!
    #   ¡BRILLANTE! 3 pares de Q en {t5, t2, t6} + 9 ternas = V3=9, H=3!
    L_B6 = completar_rectas(Q4 + T9, [
        ['q0', 'q1', 't5'], ['q0', 'q2', 't2'], ['q1', 'q2', 't6'],
        ['q3', 't0', 't1', 't2'], ['q3', 't3', 't4', 't5'], ['q3', 't6', 't7', 't8'],
        ['q0', 't0', 't3', 't6'], ['q0', 't1', 't4', 't7'],
        ['q1', 't0', 't4', 't8'], ['q1', 't2', 't3', 't7'],
        ['q2', 't0', 't5', 't7'], ['q2', 't1', 't3', 't8'],
    ])
    casos.append(('B_B3_d0_pack3_4x9', 'B', Q4, T9, L_B6, [(3, 2), (2, 1)]))

    # --- B-5: Rama B5 (d >= 1, 1 <= H < p) con K_opt = q - 1 (m=10, q=3, K_opt=2, n=4, p=2, H=1 < 2!) ---
    # n=4, m=10, H=1, V3=10, V=4 -> c = [3, 2, 2, 3], req=1, B5 Zona 3!
    # Realizable: T10 = AG(2,3) U {t9} (12 ternas en {0..8}, 9 pares con t9):
    #   q0: clase 0 (3 ternas en {0..8}, libre t9 -> {q0, q1, t9}!)
    #   q1: clase 1 (3 ternas en {0..8}, libre t9!)
    #   q2: 2 ternas de clase 2 ({048, 156}) + 2 pares ({2,9}, {3,7})? (3,7) no: {2,3}, {7,9}!
    #   q3: 2 ternas de clase 3 ({057, 138}) + 2 pares ({2,6}, {4,9})!
    #   Revisar choques: {2,3} esta en {2,3,7} (omitida de clase 2 -> libre!), {2,6} esta en {2,4,6} (omitida de clase 3 -> libre!),
    #   {7,9} y {4,9} libres! TOTAL: H=1, V3=10, V=4!!
    L_B7 = completar_rectas(Q4 + T10, [
        ['q0', 'q1', 't9'],
        ['q0', 't0', 't1', 't2'], ['q0', 't3', 't4', 't5'], ['q0', 't6', 't7', 't8'],
        ['q1', 't0', 't3', 't6'], ['q1', 't1', 't4', 't7'], ['q1', 't2', 't5', 't8'],
        ['q2', 't0', 't4', 't8'], ['q2', 't1', 't5', 't6'], ['q2', 't2', 't3'], ['q2', 't7', 't9'],
        ['q3', 't0', 't5', 't7'], ['q3', 't1', 't3', 't8'], ['q3', 't2', 't6'], ['q3', 't4', 't9'],
    ])
    casos.append(('B_B5_d1_H<p_4x10', 'B', Q4, T10, L_B7, [(3, 2), (2, 1)]))

    # --- B-6: Rango 2 en T (m=3 colineal, n=4) ---
    Q4 = [f'q{i}' for i in range(4)]
    T3 = ['t0', 't1', 't2']
    L_B8 = completar_rectas(Q4 + T3, [
        ['q0', 't0', 't1', 't2'],
        ['q1', 'q2', 't0'],
        ['q1', 'q3', 't1'],
        ['q2', 'q3', 't2'],
    ])
    casos.append(('B_T_rango2_4x3', 'B', Q4, T3, L_B8, [(3, 2), (2, 1), (1, 1)]))

    # --- A-9: Rama 2 eje partido CON V > 0 y G_T de rango 3 (n=8, m=5, H3=4, H=12, V=1) ---
    Q8 = [f'q{i}' for i in range(8)]
    T5 = [f't{i}' for i in range(5)]
    L_A9 = completar_rectas(Q8 + T5, [
        ['q0', 'q1', 'q2', 't0'], ['q3', 'q4', 'q5', 't0'], ['q6', 'q7', 't0'],
        ['q0', 'q3', 'q6', 't1'], ['q1', 'q4', 'q7', 't1'], ['q2', 'q5', 't1'],
        ['q0', 'q4', 't2'], ['q1', 'q5', 't2'], ['q2', 'q6', 't2'], ['q3', 'q7', 't2'],
        ['q0', 'q5', 't3'], ['q2', 'q7', 't3'], ['q4', 'q6', 't3'],
        ['q0', 'q7', 't4'], ['q2', 'q3', 't4'], ['q5', 'q6', 't4'],
        ['q1', 't3', 't4'],
    ])
    casos.append(('A_Rama2_split_con_V_8x5', 'A', Q8, T5, L_A9, [(2, 1), (1, 1)]))

    # --- B-7: Teorema B con K'(T)=4 denso (Caso 2 del Lema de Una Cara en T, m=11, n=3) ---
    # Reutilizar AG(2,4)-(R0 U {p0}) como T11 (K'=4, k'=7, R1=15 >= 13) con 3 puntos en Q3:
    T11_d = [f't{i}' for i in range(11)]
    mp_t = {Q11_raw[i]: T11_d[i] for i in range(11)}
    L11_t = [frozenset(mp_t[p] for p in F) for F in L11_raw]
    t_c0 = [frozenset(mp_t[(c, y)] for y in range(1, 4)) for c in (1, 2, 3)]
    t_c1 = [frozenset(mp_t[(x, add4(x, b))] for x in range(4) if add4(x, b) != 0) for b in (0, 2, 3)]
    t_par0 = frozenset(mp_t[(0, y)] for y in (2, 3))
    t_par1 = frozenset(mp_t[(x, add4(x, 1))] for x in range(4) if add4(x, 1) != 0 and (x, add4(x, 1)) != p0)
    t_tp = frozenset(mp_t[(x, 1)] for x in range(1, 4))
    Q3_d = ['q0', 'q1', 'q2']
    rectas_B7 = []
    for F in L11_t:
        if len(F) < 3:
            continue
        if F in t_c0:
            rectas_B7.append(list(F) + ['q0'])
        elif F in t_c1:
            rectas_B7.append(list(F) + ['q1'])
        elif F == t_tp:
            rectas_B7.append(list(F) + ['q2'])
        else:
            rectas_B7.append(list(F))
    rectas_B7.append(list(t_par0) + ['q0'])
    rectas_B7.append(list(t_par1) + ['q1'])
    L_B7d = completar_rectas(Q3_d + T11_d, rectas_B7)
    casos.append(('B_K4_denso_T_3x11', 'B', Q3_d, T11_d, L_B7d, [(2, 1), (3, 2)]))

    # --- B-8: Teorema B con K'(T)=4 escaso (Caso 3A del Lema de Una Cara en T, m=9, n=2) ---
    Q2_e = ['q0', 'q1']
    T9_e = [f't{i}' for i in range(9)]
    L_B8e = completar_rectas(Q2_e + T9_e, [
        ['t0', 't1', 't2', 't3'],
        ['q0', 't0', 't4', 't5'],
        ['q0', 't1', 't6', 't7'],
        ['q1', 't2', 't4', 't6'],
        ['q0', 'q1', 't8'],
    ])
    casos.append(('B_K4_escaso_T_2x9', 'B', Q2_e, T9_e, L_B8e, [(3, 2), (2, 1)]))

    # --- A-10: Rama 2 con (m1=1, eta=1) y V=1 (n=6, m=3, H3=1, H=6, V=1) ---
    Q6_m = [f'q{i}' for i in range(6)]
    T3_m = ['t0', 't1', 't2']
    L_A10 = completar_rectas(Q6_m + T3_m, [
        ['q0', 'q1', 'q2', 't0'], ['q3', 'q4', 't0'],
        ['q0', 'q3', 't1'], ['q1', 'q4', 't1'], ['q2', 'q5', 't1'],
        ['q0', 'q4', 't2'], ['q1', 'q3', 't2'],
        ['q5', 't0', 't2'],
    ])
    casos.append(('A_Rama2_m1_1_eta1_6x3', 'A', Q6_m, T3_m, L_A10, [(2, 1), (3, 2)]))

    # --- B-9: Rama B3 con s = p, n' = 0 (n=2, m=6, H=1, V3=1, V=1) ---
    Q2_b3 = ['q0', 'q1']
    T6_b3 = [f't{i}' for i in range(6)]
    L_B9 = completar_rectas(Q2_b3 + T6_b3, [
        ['q0', 'q1', 't0'],
        ['q0', 't1', 't2', 't3'],
        ['q1', 't4', 't5'],
    ])
    casos.append(('B_B3_sp_n0_2x6', 'B', Q2_b3, T6_b3, L_B9, [(3, 2), (2, 1)]))

    # --- B-10: Rama B3 con s = p, n' = 1 (n=5, m=3, H=4, V3=1, V=0) ---
    Q5_b3 = [f'q{i}' for i in range(5)]
    T3_b3 = ['t0', 't1', 't2']
    L_B10 = completar_rectas(Q5_b3 + T3_b3, [
        ['q0', 't0', 't1', 't2'],
        ['q1', 'q2', 't0'], ['q3', 'q4', 't0'],
        ['q1', 'q3', 't1'], ['q2', 'q4', 't1'],
    ])
    casos.append(('B_B3_sp_n1_5x3', 'B', Q5_b3, T3_b3, L_B10, [(3, 2), (2, 1)]))

    # --- B-11: Rama B4 con ew=1 Y r_{p-1}=1 (n=7, m=7, H=14, V3=7, V=0; Fano + pares ciclicos!) ---
    Q7_f = [f'q{i}' for i in range(7)]
    T7_f = [f't{i}' for i in range(7)]
    rectas_B11 = []
    for i in range(7):
        rectas_B11.append([Q7_f[i], T7_f[i], T7_f[(i + 1) % 7], T7_f[(i + 3) % 7]])
    for k in range(7):
        # q_i libre de t_k si i not in {k, k-1, k-3} -> i in {k+1, k+2, k+3, k+5} (mod 7)
        rectas_B11.append([Q7_f[(k + 1) % 7], Q7_f[(k + 2) % 7], T7_f[k]])
        rectas_B11.append([Q7_f[(k + 3) % 7], Q7_f[(k + 5) % 7], T7_f[k]])
    L_B11 = completar_rectas(Q7_f + T7_f, rectas_B11)
    casos.append(('B_B4_ew1_r1_7x7', 'B', Q7_f, T7_f, L_B11, [(2, 1), (3, 2)]))

    return casos


def main():
    signal.alarm(90)
    casos = armar_casos_prueba()
    tot_ideales = 0
    tot_monomios = 0
    ramas_A = Counter()
    ramas_B = Counter()
    tags_2caras = Counter()

    for nombre, tipo, Q, T, L, pares_pesos in casos:
        verificar_espacio_lineal(Q + T, L)
        for w, a in pares_pesos:
            pesos = {p: w for p in Q}
            pesos.update({p: a for p in T})
            if tipo == 'A':
                G, info = construir_teorema_A(Q, T, L, w, a)
                ramas_A[info['rama']] += 1
                tags_2caras[info['tag_Q']] += 1
            else:
                G, info = construir_teorema_B(Q, T, L, w, a)
                ramas_B[info['rama']] += 1
                tags_2caras[info['tag_T']] += 1
            nm = controlar_ideal(G, pesos, L)
            tot_ideales += 1
            tot_monomios += nm
        print(f"OK {nombre:28s} | {tipo} | {info}", flush=True)

    print("\n--- RESUMEN ---")
    print(f"Ideales 3D completos verificados: {tot_ideales}")
    print(f"Monomios totales verificados:     {tot_monomios}")
    print(f"Ramas A cubiertas:                {dict(ramas_A)}")
    print(f"Ramas B cubiertas:                {dict(ramas_B)}")
    print(f"Casos Lema Dos/Una Cara:          {dict(tags_2caras)}")


if __name__ == '__main__':
    main()
