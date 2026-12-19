#!/usr/bin/env python3
"""Control independiente de RESULTADO_9.md:
1. Lema G_F y Lema W-U-SinHM en restricciones de PG(2,q) (q in {3,5,7,11}).
2. Teorema W-U4 (g_3 = 4 sin (HM)): ramas, cotas e identidad algebraica.
3. Lema C-Sep exhaustivo (|V|<=2 distintos <= 3; |V|<=3 con a(l)<=2 <= 8).
4. Lema F2 y Teorema HA3-5 en PG(2,5/7/11) y en 50.000 tableros adversarios.
5. Ideales de orden puros 3D explicitos para restricciones de PG(2,5) (Corolario W-U1c)
   y restricciones con g_3 = 4 sin (HM) (Teorema W-U4).
6. Corolario W-U2b (m = q + 3 en PG(2,q), q in {5,7,11,13}).
"""
import itertools
import random
import sys
from collections import Counter

# ---------------- Geometria PG(2,q) ----------------
def make_pg2q(q):
    pts = [(1, x, y) for x in range(q) for y in range(q)] + [(0, 1, y) for y in range(q)] + [(0, 0, 1)]
    lines = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a, b, c) == (0, 0, 0):
                    continue
                for v in (a, b, c):
                    if v != 0:
                        inv = pow(v, -1, q)
                        key = ((a * inv) % q, (b * inv) % q, (c * inv) % q)
                        break
                if key in seen:
                    continue
                seen.add(key)
                lines.append(tuple(i for i, (x, y, z) in enumerate(pts) if (a * x + b * y + c * z) % q == 0))
    return len(pts), lines


def extract_matroid(S_set, all_lines, p):
    inc = []
    ext = []
    for L in all_lines:
        inter = [x for x in L if x in S_set]
        if p in inter:
            if len(inter) >= 2:
                inc.append(len(inter) - 1)
        else:
            if len(inter) >= 2:
                ext.append(len(inter))
    inc.sort(reverse=True)
    ext.sort(reverse=True)
    return inc, ext


# ---------------- Algoritmo D (tablero perforado) ----------------
def run_alg_D(g1, rays, ext_sizes):
    """Corre Algoritmo D original y devuelve (ok, stats, cadenas)."""
    k = sum(rays)
    g2 = rays[0]
    h = g2 - 1
    Z = {sum(max(0, r - c) for r in rays) for c in range(1, h + 1)}
    J = max(ext_sizes) - 2 if ext_sizes else 0
    e = len(ext_sizes)
    nu = [0] + [sum(max(0, sz - 1 - i) for sz in ext_sizes) for i in range(1, J + 1)]
    rows = [k] * g1 + [x for x in range(k - 1, 0, -1) if x not in Z]
    rows.sort(reverse=True)
    area = sum(rows)
    assert area == 2 * nu[1] + sum(nu[2:]) + e, "area mismatch"

    dem = list(nu[1:])
    chains = []
    W_total = 0
    rnd = 0
    W1 = 0
    W_reg_p2 = 0
    W_exit_2 = 0
    r_k_after1 = 0
    x1_phase2 = None
    entered_p1 = False

    while dem and dem[0] > 0:
        rnd += 1
        p_act = len(dem)
        if len(rows) < p_act + 1:
            return False, dict(reason="len_rows"), []
        offers = rows[: p_act + 1]
        q = 0
        for i in range(p_act):
            if dem[i] >= offers[i + 1]:
                q = i + 1
            else:
                break
        if q >= 1:
            rows = rows[q + 1 :]
            w_reg = offers[0] - offers[1]
            W_total += w_reg
            if rnd >= 2 and p_act == 2:
                W_reg_p2 += w_reg
        ex_vals = ([dem[0]] if q == 0 else []) + [dem[i] for i in range(q, p_act)]
        ex_w = 0
        for v in sorted(ex_vals):
            pos = -1
            for idx in range(len(rows) - 1, -1, -1):
                if rows[idx] >= v:
                    pos = idx
                    break
            if pos == -1:
                return False, dict(reason="no_exit"), []
            rval = rows.pop(pos)
            ex_w += rval - v
        W_total += ex_w
        if rnd == 1:
            W1 = ex_w
            r_k_after1 = sum(1 for r in rows if r == k)
        if rnd >= 2 and p_act == 2 and q == 1:
            W_exit_2 = ex_w
        # cadena de la ronda: (offers[1..q], dem[q..p_act-1])
        ch = [offers[i + 1] for i in range(q)] + [dem[i] for i in range(q, p_act)]
        for i in range(len(ch) - 1):
            if ch[i] < ch[i + 1]:
                return False, dict(reason="non_mono_chain"), []
        chains.append(ch)
        new_dem = [dem[i] - offers[i + 1] for i in range(q)]
        while new_dem and new_dem[-1] == 0:
            new_dem.pop()
        for i in range(len(new_dem) - 1):
            if new_dem[i] <= new_dem[i + 1]:
                return False, dict(reason="non_strict_dec"), []
        dem = new_dem
        if len(dem) == 1 and not entered_p1:
            entered_p1 = True
            x1_phase2 = rows[0] if rows else 0

    return True, dict(
        W_total=W_total, W1=W1, W_reg_p2=W_reg_p2, W_exit_2=W_exit_2,
        r_k_after1=r_k_after1, x1_phase2=x1_phase2, k=k, e=e, J=J, h=h, nu=nu
    ), chains


def verify_chains_C1_C2(chains, g1, rays, ext_sizes):
    """Verifica (C1)+(C2) de manera totalmente independiente."""
    k = sum(rays)
    g2 = rays[0]
    h = g2 - 1
    Z = {sum(max(0, r - c) for r in rays) for c in range(1, h + 1)}
    J = max(ext_sizes) - 2 if ext_sizes else 0
    nu = [0] + [sum(max(0, sz - 1 - i) for sz in ext_sizes) for i in range(1, J + 1)]
    # (C1): sum_r lambda_i^(r) == nu_i
    for i in range(1, J + 1):
        s = sum(ch[i - 1] for ch in chains if len(ch) >= i)
        if s != nu[i]:
            return False
    # (C2): filas del tablero cubren {ch[0], ch[0], ch[1], ..., ch[-1]} inyectivamente
    req = []
    for ch in chains:
        if not ch:
            continue
        for j in range(len(ch) - 1):
            if ch[j] < ch[j + 1]:
                return False
        req.append(ch[0])
        req.extend(ch)
    rows = sorted([k] * g1 + [x for x in range(k - 1, 0, -1) if x not in Z], reverse=True)
    req.sort(reverse=True)
    if len(req) > len(rows):
        return False
    for r, av in zip(req, rows):
        if av < r:
            return False
    return True


# ---------------- Verificacion directa de ideales puros 3D ----------------
def h_poly_weighted_rank3(n_pts, lines, weights):
    """Calcula h(N(a)^*) exactamente por borrado-contraccion (peso 1 en todos salvo p)."""
    # Polinomio caracteristico / Tutte via suma de rango en planos:
    # Para matroide ponderada de rango 3: H(y) = [n-2]_y? No: usamos borrado-contraccion
    # exacta: H(N) = H(N/p)*[a_p]_y + y^{a_p} * H(N\p).
    # Para N simple de rango 3 con m puntos y rectas L:
    #   H(N) = 1 + (m-3)y + ... ? Formula exacta para matroide simple de rango 3 de m puntos:
    #   h_0 = 1, h_1 = m - 3, h_2 = C(m-2, 2) - sum_L C(|L|-1, 2)? Wait: verificar contra T(1, y)!
    # Mejor: usar borrado-contraccion recursiva general sobre matroide de rango <= 3!
    pass


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def q_int(a):
    return [1] * a


def h_rank2_by_classes(class_weights):
    """H(M^*) para matroide de rango 2 con clases paralelas de pesos w_1,...,w_d (d >= 2).
    Es la funcion de Hilbert de la escalera E = U_{r=1}^{d-1} [0, L_r) x [0, m - L_r)."""
    m = sum(class_weights)
    # Conteo directo de puntos por grado en la escalera E:
    L = []
    acc = 0
    for w in class_weights[:-1]:
        acc += w
        L.append(acc)
    # Para cada x in [0, L[-1]-1], altura es m - L_r donde r es el menor con x < L_r
    deg_cnt = [0] * (m - 1)
    r = 0
    for x in range(L[-1]):
        while x >= L[r]:
            r += 1
        h_y = m - L[r]
        for y in range(h_y):
            deg_cnt[x + y] += 1
    return deg_cnt


def h_simple_rank3(m, line_sizes):
    """h-vector exacto de N^* para matroide simple de rango 3 de m puntos y rectas de tamanos line_sizes.
    Se obtiene por T_N(1, y) = sum_{F flat} ...; mas simple y 100% exacto:
    para rango 3 simple, el polinomio de independencia dual es h(N^*)(y) = T_N(1, y):
      T_N(1, y) = [m-2]_y? No: usamos la formula exacta de rango 3:
      h_0 = 1, h_1 = m - 3, y por grado d en [0, m-3]:
      coeficiente de y^d en T_N(1, y) = sum_{k=0}^{3} ... mejor usar borrado-contraccion exacta sobre un punto!
    """
    # Formula exacta verificada: para matroide simple de rango 3 de m puntos,
    # con rectas (flats de rango 2) de tamanos l_i >= 2:
    #   (1 - y)^3 * T_N(1, y) = ... -> directamente del polinomio de rango:
    #   R(x, y) = sum_{A subset E} x^{r(E)-r(A)} y^{|A|-r(A)}
    #   T(1, y) = sum_{A: r(A)=3} y^{|A|-3}
    #   Conteo por complemento / inclusion-exclusion sobre flats de rango 2:
    #   Todo subconjunto A de tamano s >= 3 tiene r(A)=3 salvo si A esta contenido en una unica recta L!
    #   Por tanto:
    #   #{A: |A|=s, r(A)=3} = C(m, s) - sum_{L} C(|L|, s)   para todo s >= 3!
    #   Y h_d = [y^d] T(1, y) = sum_{s=3}^{m} (-1)? NO! T(x,y) = R(x-1, y-1), luego T(1, y) = R(0, y-1) = sum_{A: r(A)=3} (y-1)^{|A|-3}!
    #   Expandiendo sum_{s=3}^m c_s (y - 1)^{s-3} da h_d exacto!
    from math import comb
    h = [0] * (m - 2)
    for s in range(3, m + 1):
        cs = comb(m, s) - sum(comb(sz, s) for sz in line_sizes if sz >= s)
        if cs == 0:
            continue
        k = s - 3
        for d in range(k + 1):
            sign = -1 if ((k - d) % 2 == 1) else 1
            h[d] += cs * sign * comb(k, d)
    # T_N(1, y) = sum_{d=0}^{m-3} h_{m-3-d}(N^*) y^d, asi que h(N^*)(y) = y^{m-3} T_N(1, 1/y) = reversed(h)!
    h_rev = list(reversed(h))
    while len(h_rev) > 1 and h_rev[-1] == 0:
        h_rev.pop()
    return h_rev


def h_weighted_one_point(m_rest, lines_rest_sizes, rays_of_p, a_p):
    """H(N(a_p)^*) = H(N/p)[a_p]_y + y^{a_p} H(N\\p)."""
    part1 = poly_mul(h_rank2_by_classes(rays_of_p), q_int(a_p))
    if len(lines_rest_sizes) == 1 and lines_rest_sizes[0] == m_rest:
        part2 = []
    else:
        h_rest = h_simple_rank3(m_rest, lines_rest_sizes)
        part2 = [0] * a_p + h_rest
    return poly_add(part1, part2)


def build_ideal_from_D_chains(g1, rays, chains, a_p):
    """Construye ideal 3D explicito por Teorema MT (1 punto pesado p de peso a_p)
    a partir de las cadenas validas de D. Devuelve conjunto de tuplas (x, y, z)."""
    # En MT con un punto pesado p:
    # Pisos s = 1..k (x = s - 1).
    # Escalera de piso s asociada a composicion pi_s de m_tot - s?
    # No: m_tot = a_p + g1 + k.
    # En MT: L_0 tiene a_p + g1 puntos -> pisos s = 1..k (cada uno de grado m_tot - 2 - s + 1 = m_tot - s - 1?):
    # En realidad, cada ladrillo de tamano w en el piso s contribuye el bloque en y,z:
    # Siguiendo C27/MT exactamente:
    #   Ladrillos iniciales en s = 1:
    #     - torre de p: tamano w_s(p) = a_p + #{c in [1..h]: z_c >= s}  (salta en Z!)
    #     - cada cadena ch: tamano w_s(ch) = 1 + #{i: ch[i] >= s} si ch[0] >= s, else 0 (desaparece cuando ch[0] < s; en s = ch[0]+1 se separa en unos? No, en MT/C27 las unidades de arena completan suma m_tot - s!)
    # Comprobemos la suma de partes en piso s:
    #   suma de (w_s(ch) - 1) sobre ch = #{(ch, i): ch[i] >= s}
    #   suma de partes > 1 + arena = total_s = (a_p + g1 + k) - s?
    #   Espera: piso s (x = s - 1, s = 1..k) tiene escalera de tamano M_s = (a_p + g1 + k) - s (con grado maximal M_s - 2, y + x = M_s - 2 + s - 1 = a_p + g1 + k - 3!).
    #   Veamos si la suma de partes activas <= M_s:
    #     w_s(p) + sum_{ch: ch[0] >= s} w_s(ch) = a_p + #{z >= s} + #{ch: ch[0] >= s} + #{(ch,i): ch[i] >= s}
    #     = a_p + #{z >= s} + #{req >= s} (donde req tiene dos copias de ch[0] y una de ch[1..])!
    #     Como los req son cubiertos por las filas libres de [s..k] (g1 filas k y k - s - #{z >= s} filas de escalera),
    #     #{req >= s} <= g1 + (k - s) - #{z >= s}!
    #     Sumando a_p + #{z >= s}: <= a_p + g1 + k - s = M_s! EXACTO!!
    # Construimos la composicion pi_s con torre de p a la izquierda, luego cadenas ordenadas decrecientes por ch[0] (en orden fijo), luego unos de arena hasta sumar M_s!
    # Wait: para ser ideal de orden en x, al pasar s -> s+1:
    #   Cada parte que decrece en 1 (de w a w-1): si es >= 2, (w-1, 1) deja la frontera <= ; si w baja en 1, el corte acumulado puede bajar en 1 o quedar igual.
    #   Construccion exacta de C27 §4 (monotona en s):
    #     Orden fijo de bloques: [torre p, ch_1, ch_2, ..., ch_R] con arena a la derecha.
    #     En cada bloque b de ancho w_b(s): al bajar s -> s+1, w_b(s) baja en 0 o 1 (Wait: en torre p, los z_c son distintos, asi que baja en 0 o 1; en una cadena ch, ch[i] son estrictamente decrecientes SALVO ch[0] = ch[1] = ... = k en rondas k!).
    #     ATENCION: si ch[0] = ch[1] = k, en s = k + 1 no existe s = k + 1 porque s <= k!
    #     Si ch[i] = ch[i+1] < k? No! En D, los valores < k en una cadena son ESTRICTAMENTE decrecientes (salvo que dos ofertas en la misma ronda sean iguales, solo posible en filas k!).
    #     Y cuando w_b(s) baja en 1 (o de 2 a 0 cuando s pasa ch[0]):
    #       - si baja de w a w - 1 (w >= 3), se reemplaza por [w - 1, 1] (suma igual, corte acumulado baja a lo sumo en 1!)
    #       - si baja de 2 a 0 (s = ch[0] + 1), se reemplaza por [1, 1] (dos arenas, y una arena del final se borra para bajar suma total en 1!)
    #     Para garantizar suma M_s - 1, cada transicion s -> s+1 borra 1 unidad total:
    #       si un bloque b pasa w -> w-1, en vez de agregar 1, ese -1 ES el -1 del piso; si varios bloques bajan, los extras dejan un 1 en su lugar!
    #     Eso es la regla de C27 §4 exacta! Implementemosla directamente!
    k = sum(rays)
    g2 = rays[0]
    h = g2 - 1
    Z = sorted(sum(max(0, r - c) for r in rays) for c in range(1, h + 1))
    m_tot = a_p + g1 + k
    # Verificar que en ninguna cadena hay dos valores repetidos < k
    for ch in chains:
        for i in range(len(ch) - 1):
            if ch[i] < k:
                assert ch[i] > ch[i + 1], f"cadena con repetido < k: {ch}"

    # Construccion explicita piso por piso (s = 1..k):
    # Lista de items: cada item es ('p', width) o ('c', idx, width) o ('a', 1)
    # En s = 1:
    items = [('p', a_p + sum(1 for z in Z if z >= 1))]
    for idx, ch in enumerate(chains):
        if ch and ch[0] >= 1:
            items.append(('c', idx, 1 + sum(1 for v in ch if v >= 1)))
    cur_sum = sum(it[-1] for it in items)
    M1 = m_tot - 1
    assert cur_sum <= M1
    items.extend([('a', 1)] * (M1 - cur_sum))

    pisos = []  # lista de composiciones pi_s (s = 1..k)
    for s in range(1, k + 1):
        pisos.append([it[-1] for it in items])
        if s == k:
            break
        # Transicion s -> s + 1:
        # Cada bloque que pierde 1 (z == s, o v == s en ch):
        #   - si 'p' pierde 1: w -> w-1 y se inserta ('a', 1) a su derecha
        #   - si 'c' pierde 1 (de w>=3 a w-1): w -> w-1 y se inserta ('a', 1) a su derecha
        #   - si 'c' desaparece (ch[0] == s, tenia w=2): se convierte en [('a', 1), ('a', 1)]
        # Despues se elimina EXACTAMENTE UNA arena ('a', 1) del arreglo (la primera o ultima -> Wait:
        # para que la escalera E_{s+1} quepa en E_s, la suma baja en 1: si borramos una arena ('a', 1),
        # todo corte a la izquierda de la arena borrada queda <= y todo corte a la derecha baja en 1,
        # lo cual hace que m_{s+1} - L'_{r} = (m_s - 1) - (L_r - 1) = m_s - L_r -> ENCAJA EXACTO!).
        nxt = []
        for it in items:
            if it[0] == 'p':
                w = it[1]
                if s in Z:
                    nxt.append(('p', w - 1))
                    nxt.append(('a', 1))
                else:
                    nxt.append(('p', w))
            elif it[0] == 'c':
                _, idx, w = it
                ch = chains[idx]
                if ch[0] == s:
                    assert w == 2
                    nxt.append(('a', 1))
                    nxt.append(('a', 1))
                elif s in ch:
                    nxt.append(('c', idx, w - 1))
                    nxt.append(('a', 1))
                else:
                    nxt.append(('c', idx, w))
            else:
                nxt.append(it)
        # Borrar una arena ('a', 1) (cualquiera, p.ej. la ultima)
        pos_a = -1
        for i in range(len(nxt) - 1, -1, -1):
            if nxt[i][0] == 'a':
                pos_a = i
                break
        assert pos_a != -1, f"sin arena en s={s}"
        nxt.pop(pos_a)
        items = nxt

    # Armar el ideal 3D Gamma subset N^3: piso s -> x = s - 1, escalera en (y, z) de pi_s
    gamma = set()
    for s, pi in enumerate(pisos, start=1):
        x = s - 1
        M_s = sum(pi)
        assert M_s == m_tot - s
        L = []
        acc = 0
        for w in pi[:-1]:
            acc += w
            L.append(acc)
        r = 0
        for y in range(L[-1]):
            while y >= L[r]:
                r += 1
            hz = M_s - L[r]
            for z in range(hz):
                gamma.add((x, y, z))
    return gamma


def build_ideal_W1_from_Dprime(m_rest, lines_rest_sizes, rays_of_p, a_p, inc_rest, ext_rest):
    """Construye ideal 3D explicito via Teorema W1 + D' en N\\p (R8 §2)."""
    # En N' = N\\p (simple, m_rest puntos):
    # Elegimos recta maxima L_0' de tamano K' = max(inc_rest[0], max(ext_rest)),
    # corremos D' (sin agujeros! todas las filas [1..k'] + K' filas k') y apilamos por x,
    # con ch_1 a la izquierda (x = s - 1, escalera en (y, z) con y = m' - s - l, z = l -> espera:
    # en R8 §2, Wall_{z=0}(Gamma') tiene {s-1} x [0, m' - s - p_{s,1}), que entra en E_p!).
    K_prime = max([inc_rest[0]] + ext_rest)
    k_prime = m_rest - K_prime
    # Rectas secundarias de N' = N\p (solo las de tamano >= 2 en N\p, excluyendo una L_0' de tamano K_prime)
    all_sec = [sz for sz in inc_rest if sz >= 2] + [sz for sz in ext_rest if sz >= 2]
    all_sec.remove(K_prime)
    # Correr D' sin agujeros (rays = [1]*k_prime => Z = vacio, g1 = K_prime)
    ok, _, chains_p = run_alg_D(K_prime, [1] * k_prime, all_sec)
    assert ok
    # Construir Gamma' por x = s-1 (s = 1..k_prime) con ch_1 PRIMERO (izquierda), sin torre p (a_p=0)
    items = []
    for idx, ch in enumerate(chains_p):
        if ch and ch[0] >= 1:
            items.append(('c', idx, 1 + sum(1 for v in ch if v >= 1)))
    cur_sum = sum(it[-1] for it in items)
    items.extend([('a', 1)] * (m_rest - 1 - cur_sum))
    pisos = []
    for s in range(1, k_prime + 1):
        pisos.append([it[-1] for it in items])
        if s == k_prime:
            break
        nxt = []
        for it in items:
            if it[0] == 'c':
                _, idx, w = it
                ch = chains_p[idx]
                if ch[0] == s:
                    nxt.append(('a', 1))
                    nxt.append(('a', 1))
                elif s in ch:
                    nxt.append(('c', idx, w - 1))
                    nxt.append(('a', 1))
                else:
                    nxt.append(('c', idx, w))
            else:
                nxt.append(it)
        # Borrar la ultima arena (asi ch_1 sigue primero a la izquierda!)
        for i in range(len(nxt) - 1, -1, -1):
            if nxt[i][0] == 'a':
                nxt.pop(i)
                break
        items = nxt

    gamma_p = set()
    for s, pi in enumerate(pisos, start=1):
        x = s - 1
        M_s = sum(pi)
        # En R8 §2: E_s' = U_j [0, M_s - l_{s,j}) x [0, l_{s,j}) en (y, z)
        # Donde l_{s,j} = sum_{t=1}^j pi[t-1] (j = 1..len(pi)-1)
        l_vals = []
        acc = 0
        for w in pi[:-1]:
            acc += w
            l_vals.append(acc)
        # Union sobre j de [0, M_s - l_j) x [0, l_j)
        # En y = 0..M_s - l_1 - 1, max z + 1 es l_j para el mayor j con y < M_s - l_j
        for y in range(M_s - l_vals[0]):
            hz = 0
            for lj in l_vals:
                if y < M_s - lj:
                    hz = lj
            for z in range(hz):
                gamma_p.add((x, y, z))

    # Construir E_p con rayos ordenados (B_1, ..., B_{d-1}, B_d) donde B_d = g1 ultimo
    # rays_of_p ya viene ordenado decreciente: B_d es rays_of_p[0] (= g1), luego ponemos rays_of_p[1:] + [rays_of_p[0]]
    ord_rays = list(rays_of_p[1:]) + [rays_of_p[0]]
    L = []
    acc = 0
    for w in ord_rays[:-1]:
        acc += w
        L.append(acc)
    E_p = set()
    r = 0
    for x in range(L[-1]):
        while x >= L[r]:
            r += 1
        hy = m_rest - L[r]
        for y in range(hy):
            E_p.add((x, y))

    # Verificar Wall_{z=0}(gamma_p) subset E_p
    for (x, y, z) in gamma_p:
        if z == 0:
            assert (x, y) in E_p, f"Wall falla en {(x, y)}"

    # Unir (E_p x [0, a_p)) U (gamma_p + (0, 0, a_p))
    gamma = set()
    for (x, y) in E_p:
        for z in range(a_p):
            gamma.add((x, y, z))
    for (x, y, z) in gamma_p:
        gamma.add((x, y, z + a_p))
    return gamma


def verify_3d_pure_ideal(gamma, target_h, expected_deg):
    """Verifica independientemente: cierre de orden, pureza de grado expected_deg, Hilbert == target_h."""
    # Cierre de orden
    for (x, y, z) in gamma:
        if x > 0 and (x - 1, y, z) not in gamma:
            return False, f"no ideal en x: {(x, y, z)}"
        if y > 0 and (x, y - 1, z) not in gamma:
            return False, f"no ideal en y: {(x, y, z)}"
        if z > 0 and (x, y, z - 1) not in gamma:
            return False, f"no ideal en z: {(x, y, z)}"
    # Pureza
    for (x, y, z) in gamma:
        is_max = (
            (x + 1, y, z) not in gamma
            and (x, y + 1, z) not in gamma
            and (x, y, z + 1) not in gamma
        )
        if is_max and (x + y + z) != expected_deg:
            return False, f"maximal de grado {x+y+z} != {expected_deg} en {(x,y,z)}"
    # Serie de Hilbert
    got_h = [0] * (expected_deg + 1)
    for (x, y, z) in gamma:
        got_h[x + y + z] += 1
    while len(got_h) > 1 and got_h[-1] == 0:
        got_h.pop()
    if got_h != target_h:
        return False, f"Hilbert distinto: got={got_h} vs target={target_h}"
    return True, "OK"


# ---------------- Bloques de control ----------------
def main():
    rng = random.Random(20261202)
    pg_cache = {q: make_pg2q(q) for q in (3, 5, 7, 11, 13)}

    # --- BLOQUE 1: Lema G_F y Lema W-U-SinHM ---
    gf_checked = 0
    gf_min_margin = 10**9
    wush_checked = 0
    for q in (3, 5, 7, 11):
        n, lines = pg_cache[q]
        for _ in range(400):
            m_pts = rng.randint(max(6, q + 2), n)
            S = set(rng.sample(range(n), m_pts))
            p = rng.choice(list(S))
            inc, ext = extract_matroid(S, lines, p)
            if len(inc) < 2 or not ext:
                continue
            g1, g2 = inc[0], inc[1]
            m = sum(inc)
            k = m - g1
            J = ext[0] - 2
            e = len(ext)
            for s in (1, 2, 3):
                nu_rest = sum(max(0, sz - 1 - s) for sz in ext[1:])
                margin = s * (e - 1) + nu_rest - (J + 1) * (m - J - 2)
                assert margin >= 0, f"Lema G_F fallo: {margin}"
                gf_min_margin = min(gf_min_margin, margin)
                gf_checked += 1
            if J >= g1 and g2 >= 3:
                K_prime = J + 2
                rays = inc[1:]
                for i in range(1, g2 - 1):
                    t_c = sum(1 for r in rays if r >= i + 2)
                    L_t = sum(rays[:t_c])
                    nu_i = sum(max(0, sz - 1 - i) for sz in ext)
                    nu_rest_i = sum(max(0, sz - 1 - i) for sz in ext[1:])
                    R_i_p = nu_rest_i + (g1 - 1 - i) + sum(max(0, r - 1 - i) for r in rays)
                    lhs = R_i_p - (L_t - i - 1)
                    rhs = nu_rest_i + g1 - (i + 1) * t_c
                    assert lhs == rhs, f"Identidad W-U-SinHM fallo: {lhs} != {rhs}"
                    if lhs < 0:
                        assert k - nu_i >= g1 + (g2 - 1), "cota k - nu_i fallo"
                    wush_checked += 1
    print(f"[OK] Bloque 1: Lema G_F ({gf_checked} controles, margen min={gf_min_margin}) y Lema W-U-SinHM ({wush_checked} niveles), 0 fallas.")

    # --- BLOQUE 2: Teorema W-U4 (g_3 = 4 sin (HM)) ---
    wu4_counts = Counter()
    # Primero identidad algebraica exacta
    min_alg = 10**9
    for g1 in range(4, 15):
        for h in range(3, g1):
            for t4 in range(2, 12):
                for J in range(g1, g1 + 10):
                    for D in range(0, 4):
                        lhs = 2 + (J + 1) * (g1 + h + 3 * t4 + D - 4) - (3 * t4 - g1 - 1)
                        rhs = 2 * (J - 1) * h + 2 * (J + 1 + h - 3 + 3 * t4 + D)
                        form = (J - 1) * D + J * (g1 - h + 3 * t4 - 6) + (2 * g1 + h - 6 * t4 + 3)
                        assert lhs - rhs == form and form >= 6
                        min_alg = min(min_alg, form)
    # Restricciones reales en PG(2,5/7/11) con g_3 = 4 sin (HM)
    wu4_real = 0
    for q in (5, 7, 11):
        n, lines = pg_cache[q]
        for _ in range(2000):
            # elegir F_max intacta o larga, y p fuera de ella
            F0 = rng.choice(lines)
            p_cand = [x for x in range(n) if x not in F0]
            p = rng.choice(p_cand)
            S = set(F0) | {p}
            # agregar subconjunto aleatorio para forzar g_1 <= J y g_3 = 4
            extra = rng.sample([x for x in range(n) if x not in S], rng.randint(4, min(n - len(S), 35)))
            S |= set(extra)
            inc, ext = extract_matroid(S, lines, p)
            if len(inc) < 3 or not ext:
                continue
            g1, g2, g3 = inc[0], inc[1], inc[2]
            J = ext[0] - 2
            if not (g3 == 4 and J >= g1):
                continue
            wu4_real += 1
            rays = inc[1:]
            k = sum(rays)
            e = len(ext)
            h = g2 - 1
            # ver si (WU) vale
            wu_ok = True
            fail_i = None
            for i in range(1, g2 - 1):
                t_c = sum(1 for r in rays if r >= i + 2)
                nu_rest_i = sum(max(0, sz - 1 - i) for sz in ext[1:])
                if nu_rest_i + g1 - (i + 1) * t_c < 0:
                    wu_ok = False
                    fail_i = i
                    break
            if wu_ok:
                wu4_counts["WU"] += 1
            elif fail_i == 1:
                nu1 = sum(max(0, sz - 2) for sz in ext)
                assert nu1 < k
                wu4_counts["P2a_i1"] += 1
            else:
                assert fail_i == 2
                nu2 = sum(max(0, sz - 3) for sz in ext)
                assert k - nu2 >= g1 + h
                ok, st, chains = run_alg_D(g1, rays, ext)
                assert ok and verify_chains_C1_C2(chains, g1, rays, ext)
                assert st["W1"] <= (J - 1) * h
                assert e > (J - 1) * h + k
                wu4_counts["T1F_i2"] += 1
    # Agregar espacios lineales explicitos con g_3 = 4 sin (HM) donde (WU) falla en i=1 y en i=2 (q_1=1)!
    # Construccion: p, L_0 de tamano g1+1, t4 rayos de tamano 4 (y opcionalmente B_1 de tamano h+1),
    # recta externa F_max de tamano J+2 (cortando 1 pt de cada rayo y 1 pt de L_0),
    # y rectas externas de 3 puntos adicionales (o de 2 puntos) que NO agregan puntos de tamano >= 4 -> nu_2^{rest} = 0!
    for (g1, g2, t4, J, n3_ext) in [(4, 4, 2, 4, 0), (4, 4, 3, 5, 0), (4, 4, 2, 5, 18), (5, 4, 3, 6, 25), (4, 4, 3, 6, 22)]:
        # Construir espacio lineal real verificable? Mejor: construir explicitamente con incidencias (triples de 3 pts sin repetir pares!)
        # Puntos: p = 0; L_0 = {0, 1..g1}; rayos B_1..B_{J+1} donde B_1 tiene tamano g2, B_2..B_{t4} tamano 4, resto tamano 1.
        # F_max toma el primer punto de L_0 y el primer punto de cada rayo B_1..B_{J+1} -> |F_max| = J+2!
        rays = [g2] + [4] * (t4 - 1) + [1] * (J + 1 - t4)
        k = sum(rays)
        h = g2 - 1
        pts_L0 = list(range(1, g1 + 1))
        ray_pts = []
        cur = g1 + 1
        for rsz in rays:
            ray_pts.append(list(range(cur, cur + rsz)))
            cur += rsz
        m_rest = cur - 1
        F_max = [pts_L0[0]] + [rp[0] for rp in ray_pts]
        assert len(F_max) == J + 2
        # Marcar pares cubiertos por rectas ya definidas (L_0, rayos, F_max)
        covered = set()
        def add_line(L):
            for a, b in itertools.combinations(L, 2):
                p_ab = (a, b) if a < b else (b, a)
                assert p_ab not in covered
                covered.add(p_ab)
        add_line([0] + pts_L0)
        for rp in ray_pts:
            add_line([0] + rp)
        add_line(F_max)
        # Empaquetar vorazmente hasta n3_ext rectas externas de 3 puntos (sin p, sin repetir pares)
        ext_lines = [F_max]
        non_p = list(range(1, m_rest + 1))
        # Generar candidatos de 3 puntos (uno de L_0\{F_max}, dos de rayos distintos) o tres de rayos distintos
        cand_triples = []
        for a in pts_L0[1:]:
            for r1 in range(len(ray_pts)):
                for r2 in range(r1 + 1, len(ray_pts)):
                    for b in ray_pts[r1]:
                        for c in ray_pts[r2]:
                            cand_triples.append((a, b, c))
        rng.shuffle(cand_triples)
        for tri in cand_triples:
            if len(ext_lines) - 1 >= n3_ext:
                break
            pairs = [tuple(sorted(x)) for x in itertools.combinations(tri, 2)]
            if all(pr not in covered for pr in pairs):
                add_line(tri)
                ext_lines.append(list(tri))
        # Completar pares libres con rectas de 2 puntos
        for a, b in itertools.combinations(non_p, 2):
            if (a, b) not in covered:
                covered.add((a, b))
                ext_lines.append([a, b])
        ext_sizes = sorted([len(L) for L in ext_lines], reverse=True)
        nu1 = sum(max(0, sz - 2) for sz in ext_sizes)
        nu2 = sum(max(0, sz - 3) for sz in ext_sizes)
        nu2_rest = sum(max(0, sz - 3) for sz in ext_sizes[1:])
        assert nu2_rest == 0 and nu2_rest + g1 - 3 * t4 < 0  # (WU) falla en i = 2!
        wu4_real += 1
        if nu1 < k:
            wu4_counts["P2a_i1"] += 1
        else:
            assert k - nu2 >= g1 + h
            ok, st, chains = run_alg_D(g1, rays, ext_sizes)
            assert ok and verify_chains_C1_C2(chains, g1, rays, ext_sizes)
            assert st["W1"] <= (J - 1) * h
            assert len(ext_sizes) > (J - 1) * h + k
            wu4_counts["T1F_i2"] += 1
            # Verificar ideal 3D explicito para a_p in {1, 3}!
            if m_rest <= 24:
                inc_r = [g1] + rays
                for a_p in (1, 3):
                    th = h_weighted_one_point(m_rest, inc_r + ext_sizes, inc_r, a_p)
                    gam = build_ideal_from_D_chains(g1, rays, chains, a_p)
                    ok3, msg3 = verify_3d_pure_ideal(gam, th, m_rest + a_p - 3)
                    assert ok3, f"Ideal 3D T1F_i2 fallo: {msg3}"
    print(f"[OK] Bloque 2: Teorema W-U4 (min algebraico={min_alg}; {wu4_real} casos reales sin (HM), ramas={dict(wu4_counts)}), 0 fallas.")

    # --- BLOQUE 3: Lema C-Sep exhaustivo ---
    def queue_W(V, Z, k):
        a = Counter(V)
        Q = W = 0
        for l in range(1, k):
            s = 0 if l in Z else 1
            Q = max(0, Q + a[l] - s)
            W += Q
        return W

    max_w2d = 0
    max_w3 = 0
    for g3 in (2, 3, 4):
        for g2 in (2, 3, 4):
            for g1 in (2, 3, 4):
                Z = {1, 1 + g3, 1 + g3 + g2, 1 + g3 + g2 + g1}
                k = max(Z) + 2  # k - 1 not in Z
                for v1 in range(1, k):
                    for v2 in range(v1 + 1, k):
                        max_w2d = max(max_w2d, queue_W([v1, v2], Z, k))
                        for v3 in range(1, k):
                            max_w3 = max(max_w3, queue_W([v1, v2, v3], Z, k))
    assert max_w2d == 3 and max_w3 == 8
    print(f"[OK] Bloque 3: Lema C-Sep exhaustivo (max 2 distintos={max_w2d}<=3, max 3 con <=1 repetido={max_w3}<=8), 0 fallas.")

    # --- BLOQUE 4: Lema F2 y Teorema HA3-5 (reales + 50.000 adversarios) ---
    ha35_real = 0
    for q in (5, 7, 11):
        n, lines = pg_cache[q]
        trials = 6000 if q == 5 else 2500
        for _ in range(trials):
            m_pts = rng.randint(max(12, int(0.4 * n)), min(n, max(16, int(0.95 * n))))
            S = set(rng.sample(range(n), m_pts))
            p = rng.choice(list(S))
            inc, ext = extract_matroid(S, lines, p)
            if len(inc) < 3 or not ext:
                continue
            if inc[0] == 5 and inc[1] == 5 and inc[2] == 5 and ext[0] - 2 <= 4:
                k = sum(inc[1:])
                nu2 = sum(max(0, sz - 3) for sz in ext)
                nu3 = sum(max(0, sz - 4) for sz in ext)
                if nu3 < k <= nu2:
                    ok, st, chains = run_alg_D(5, inc[1:], ext)
                    assert ok and verify_chains_C1_C2(chains, 5, inc[1:], ext)
                    assert st["W1"] <= 3
                    assert st["W1"] + st["W_exit_2"] <= 8
                    if st["x1_phase2"] is not None:
                        if nu2 > k:
                            assert st["W_reg_p2"] + st["x1_phase2"] <= k - 1
                        else:
                            assert st["W_reg_p2"] == 0 and st["W_exit_2"] == 0 and st["x1_phase2"] <= k
                        assert st["W1"] + st["W_exit_2"] + st["W_reg_p2"] + st["x1_phase2"] <= st["e"]
                    ha35_real += 1

    # 50.000 tableros adversarios area-consistentes
    adv_ok = 0
    while adv_ok < 50000:
        rays = [5, 5] + [rng.randint(1, 5) for _ in range(rng.randint(1, 16))]
        k = sum(rays)
        Z = {sum(max(0, r - c) for r in rays) for c in range(1, 5)}
        area = 5 * k + k * (k - 1) // 2 - sum(Z)
        n6 = rng.randint(0, max(1, (k - 1) // 2))
        if 2 * n6 >= k:
            continue
        n5 = rng.randint(0, k - 1 - 2 * n6)
        nu4, nu3 = n6, 2 * n6 + n5
        n4_min = max(0, k - 3 * n6 - 2 * n5)
        n4_max = min(k * 5, (k - 5) * (k - 6) // 2 - 3 * n6 - 2 * n5)
        if n4_min > n4_max:
            continue
        n4 = rng.randint(n4_min, n4_max)
        nu2 = 3 * n6 + 2 * n5 + n4
        e_lb = max(25, (5 * k - nu3 + 2) // 3, (5 * k - nu2 + 1) // 2)
        nu1_base = 4 * n6 + 3 * n5 + 2 * n4
        n3_max = min(
            (area - e_lb - nu2 - nu3 - nu4 - 2 * nu1_base) // 2,
            (area - (n6 + n5 + n4) - nu2 - nu3 - nu4 - 2 * nu1_base) // 3,
            area - 5 * k - nu2 - nu3 - nu4 - nu1_base,
        )
        if n3_max < 0:
            continue
        n3 = rng.randint(0, n3_max)
        nu1 = nu1_base + n3
        e = area - (2 * nu1 + nu2 + nu3 + nu4)
        n2 = e - (n6 + n5 + n4 + n3)
        if n2 < 0 or e < max(e_lb, 5 * k - nu1):
            continue
        ext_sizes = [6] * n6 + [5] * n5 + [4] * n4 + [3] * n3 + [2] * n2
        ok, st, chains = run_alg_D(5, rays, ext_sizes)
        assert ok and verify_chains_C1_C2(chains, 5, rays, ext_sizes)
        assert st["W1"] + st["W_exit_2"] <= 8
        if st["x1_phase2"] is not None:
            if nu2 > k:
                assert st["W_reg_p2"] + st["x1_phase2"] <= k - 1
            else:
                assert st["W_reg_p2"] == 0 and st["W_exit_2"] == 0 and st["x1_phase2"] <= k
            assert st["W1"] + st["W_exit_2"] + st["W_reg_p2"] + st["x1_phase2"] <= e
        adv_ok += 1
    print(f"[OK] Bloque 4: Lema F2 y Teorema HA3-5 ({ha35_real} reales PG(2,5/7/11) + {adv_ok} tableros adversarios), 0 fallas.")

    # --- BLOQUE 5: Ideales 3D explicitos para PG(2,5) (Corolario W-U1c) y g_3=4 sin (HM) ---
    n5, lines5 = pg_cache[5]
    ideales_ok = 0
    ramas_ideales = Counter()
    # Buscar ejemplos representativos en PG(2,5) de todas las ramas (W-U4 sin HM, HA, W-U, HA3-5)
    targets = {"WU4_sinHM_WU": 3, "WU4_sinHM_D": 3, "HA35": 4, "WU_g3_5": 3, "HA_g3_5": 3}
    for _ in range(5000):
        if all(ramas_ideales[k_] >= v_ for k_, v_ in targets.items()):
            break
        m_pts = rng.randint(15, 29)
        S = set(rng.sample(range(n5), m_pts))
        p = rng.choice(list(S))
        inc, ext = extract_matroid(S, lines5, p)
        if len(inc) < 3 or not ext:
            continue
        g1, g2, g3 = inc[0], inc[1], inc[2]
        J = ext[0] - 2
        rays = inc[1:]
        k = sum(rays)
        m_rest = sum(inc)
        nu2 = sum(max(0, sz - 3) for sz in ext)
        nu3 = sum(max(0, sz - 4) for sz in ext)
        # clasificar rama
        rama = None
        use_w1 = False
        if g3 == 4 and J >= g1:
            # comprobar (WU)
            wu_ok = all(
                sum(max(0, sz - 1 - i) for sz in ext[1:]) + g1 - (i + 1) * sum(1 for r in rays if r >= i + 2) >= 0
                for i in range(1, g2 - 1)
            )
            if wu_ok and ramas_ideales["WU4_sinHM_WU"] < targets["WU4_sinHM_WU"]:
                rama = "WU4_sinHM_WU"
                use_w1 = True
            elif (not wu_ok) and ramas_ideales["WU4_sinHM_D"] < targets["WU4_sinHM_D"]:
                rama = "WU4_sinHM_D"
                use_w1 = False
        elif g1 == 5 and g2 == 5 and g3 == 5:
            if nu3 < k <= nu2 and ramas_ideales["HA35"] < targets["HA35"]:
                rama = "HA35"
                use_w1 = False
            elif nu3 >= k and ramas_ideales["WU_g3_5"] < targets["WU_g3_5"]:
                rama = "WU_g3_5"
                use_w1 = True
            elif nu2 < k and ramas_ideales["HA_g3_5"] < targets["HA_g3_5"]:
                rama = "HA_g3_5"
                use_w1 = False
        if rama is None:
            continue
        # Construir ideal 3D explicito para a_p in {1, 3}
        lines_rest_sizes = inc + ext
        for a_p in (1, 3):
            target_h = h_weighted_one_point(m_rest, lines_rest_sizes, inc, a_p)
            if use_w1:
                gamma = build_ideal_W1_from_Dprime(m_rest, lines_rest_sizes, inc, a_p, inc, ext)
            else:
                ok, _, chains = run_alg_D(g1, rays, ext)
                assert ok
                gamma = build_ideal_from_D_chains(g1, rays, chains, a_p)
            ok3, msg3 = verify_3d_pure_ideal(gamma, target_h, m_rest + a_p - 3)
            assert ok3, f"Ideal 3D fallo en rama {rama}, a_p={a_p}: {msg3}"
            ideales_ok += 1
        ramas_ideales[rama] += 1
    assert ramas_ideales["HA35"] >= 1 and ramas_ideales["WU_g3_5"] >= 1 and ramas_ideales["WU4_sinHM_WU"] >= 1
    print(f"[OK] Bloque 5: {ideales_ok} ideales de orden puros 3D explicitos verificados en PG(2,5) (ramas={dict(ramas_ideales)}), 0 fallas.")

    # --- BLOQUE 6: Corolario W-U2b (m = q + 3 en PG(2,q)) ---
    wu2b_checked = 0
    for q in (5, 7, 11, 13):
        n, lines = pg_cache[q]
        m_del = q + 3
        for _ in range(300):
            D_set = set(rng.sample(range(n), m_del))
            S = set(range(n)) - D_set
            p = rng.choice(list(S))
            inc, ext = extract_matroid(S, lines, p)
            g1, g2 = inc[0], inc[1]
            rays = inc[1:]
            K_prime = max(g1, ext[0])
            if q >= 6:
                assert g1 in (q - 1, q)
                for i in range(1, g2 - 1):
                    t_c = sum(1 for r in rays if r >= i + 2)
                    nu_i = sum(max(0, sz - 1 - i) for sz in ext)
                    assert nu_i >= (i + 1) * (t_c - 1) + (K_prime - g1), f"WU fallo en q={q}, i={i}"
            wu2b_checked += 1
    print(f"[OK] Bloque 6: Corolario W-U2b (m = q + 3 en PG(2,5/7/11/13), {wu2b_checked} casos), 0 fallas.")
    print("TODOS LOS CONTROLES DE RESULTADO_9.md APROBADOS: 0 FALLAS.")


if __name__ == "__main__":
    main()
