"""Control computacional de la induccion multicolor con invariante universal I(D, b_max).
Construye ideales 3D completos sobre espacios lineales reales con 3 a 5 colores, probando:
  - Paso A: rectas mixtas (2,1) con dos maximos y cualquier color menor (sin restriccion de pesos, ej. 1,2,3,4,5),
  - Paso A + Vizing: rectas arcoiris (2,2) de pesos (A, A, b_u, b_v) con b_u + b_v <= A + 1,
    incluyendo caso n_2 par con pareja final libre o con b_u + b_v <= b_max,
  - Paso B: rayos arcoiris (1,r) de tamano arbitrario r >= 2 con masa <= A + 1 y un punto q* con rayos <= b_max,
  - Paso unificado Q_k = Q_k^(1) u Q_k^(2) combinando (1,r) y (2,1)+(2,2) en el mismo color,
  - Bases variadas: 1 color, 2 colores (IMPARES, Teorema A y Teorema B de TRES_MAS_UNO),
    y 3 colores (CUBO_TRES_PESOS) extendidos a un 4to y 5to color,
  - Casos borde de rango < 3 (colores colineales o de tamano 1 o 2).
Verifica en cada paso: cierre por divisores, pureza en M - 3, serie de Hilbert exacta por incidencias reales
y el invariante universal I(D, b_max): y + z <= D - b_max - 1 para todo (x, y, z) in G.
Un nucleo y tope de tiempo interno.
7 de diciembre de 2026. Antigravity, a pedido de Alan Daitch.
Ningun humano reviso este codigo.
"""
from collections import Counter, defaultdict
import signal

from control_tres_mas_uno import (
    completar_rectas,
    construir_ideal_dprima,
    construir_teorema_A,
    construir_teorema_B,
    controlar_ideal,
    dilatar,
    exigir,
    verificar_espacio_lineal,
)
from control_cubo_tres import construir_cubo_tres


def verificar_invariante_I(G, D, b_max, nombre=''):
    """Comprueba y + z <= D - b_max - 1 para todo (x, y, z) in G."""
    lim = D - b_max - 1
    for x, y, z in G:
        exigir(y + z <= lim, 'invariante_I', nombre, (x, y, z), D, b_max, lim)


def colorear_aristas_exacto(aristas, max_colores):
    """Encuentra una coloracion propia de aristas de un grafo simple con <= max_colores colores
    (para el control computacional sobre grafos pequenos; la existencia teorica proviene de Vizing)."""
    if not aristas:
        return []
    aristas = list(aristas)
    adj_used = defaultdict(set)
    colores = {}

    def backtrack(idx):
        if idx == len(aristas):
            return True
        u, v = aristas[idx]
        for c in range(max_colores):
            if c not in adj_used[u] and c not in adj_used[v]:
                adj_used[u].add(c)
                adj_used[v].add(c)
                colores[idx] = c
                if backtrack(idx + 1):
                    return True
                adj_used[u].remove(c)
                adj_used[v].remove(c)
                del colores[idx]
        return False

    exigir(backtrack(0), 'sin_coloracion_aristas', len(aristas), max_colores)
    matchings = [[] for _ in range(max_colores)]
    for idx, c in colores.items():
        matchings[c].append(aristas[idx])
    return [m for m in matchings if m]


def paso_induccion_universal(G_T, T_pts, Q_pts, pesos, rectas, b_max, A):
    """Ejecuta un paso del Teorema de Induccion Universal agregando el color Q_pts (peso A > b_max)
    sobre el conjunto previo T_pts (pesos <= b_max, ideal G_T satisfaciendo I(D, b_max))."""
    T_set = set(T_pts)
    Q_set = set(Q_pts)
    D = sum(pesos[p] for p in T_pts)
    n = len(Q_pts)
    W = n * A
    exigir(A > b_max, 'orden_pesos', A, b_max)
    verificar_invariante_I(G_T, D, b_max, 'entrada_G_T')

    # Clasificar rectas mixtas que tocan Q y T
    rayos_q = {q: [] for q in Q_pts}   # bloques B <= T con |B| >= 2 para rectas (1, r)
    lin_21 = []                        # puntos t in T de rectas (2, 1)
    lin_22 = []                        # pares (t1, t2) de rectas (2, 2)
    q_en_dos = set()
    q_en_uno_r = set()

    for F in rectas:
        sq = F & Q_set
        st = F & T_set
        if not sq or not st:
            continue
        if len(sq) == 1 and len(st) == 1:
            continue
        if len(sq) == 1 and len(st) >= 2:
            q = next(iter(sq))
            rayos_q[q].append(sorted(st))
            q_en_uno_r.add(q)
        elif len(sq) == 2 and len(st) == 1:
            t = next(iter(st))
            lin_21.append(t)
            q_en_dos.update(sq)
        elif len(sq) == 2 and len(st) == 2:
            t1, t2 = sorted(st)
            lin_22.append((t1, t2))
            q_en_dos.update(sq)
        else:
            raise AssertionError(('recta_mixta_prohibida', sorted(sq), sorted(st)))

    # Verificar particion Q = Q^(1) u Q^(2) disjunta
    exigir(q_en_dos.isdisjoint(q_en_uno_r), 'mezcla_en_mismo_q', q_en_dos & q_en_uno_r)

    # Puntos de Q sin rectas (2,1)/(2,2) ni (1,r) son libres (pueden ir en Q^(1) como q* o en Q^(2))
    q_libres = [q for q in Q_pts if q not in q_en_dos and q not in q_en_uno_r]
    Q1_base = [q for q in Q_pts if q in q_en_uno_r]
    Q2_base = [q for q in Q_pts if q in q_en_dos]

    # Verificar masas de rayos (1, r) <= A + 1
    for q in Q1_base:
        for B in rayos_q[q]:
            exigir(sum(pesos[t] for t in B) <= A + 1, 'masa_rayo_excedida', q, B)

    # Verificar masas de (2, 2) <= A + 1
    for t1, t2 in lin_22:
        exigir(pesos[t1] + pesos[t2] <= A + 1, 'masa_22_excedida', t1, t2)

    # Decidir asignacion de q_libres y orden de columnas:
    # - Si Q2_base es no vacio, podemos darle suficientes q_libres para que n2 permita el emparejamiento
    #   (o poner un q* al final si hace falta).
    # - Si Q2_base es vacio, necesitamos un q* en Q1_base u q_libres con todos sus rayos de masa <= b_max.
    q_star = None
    for q in q_libres:
        q_star = q
        break
    if q_star is None:
        for q in Q1_base:
            if all(sum(pesos[t] for t in B) <= b_max for B in rayos_q[q]):
                q_star = q
                break

    # Estrategia limpia:
    # Caso 1: Q2_base vacio (Paso B puro): poner q_star al final (col n - 1), resto en cols 0..n-2.
    # Caso 2: Q2_base no vacio:
    #   Calculamos cuantos pares p2 necesitamos para Q2 (los q_libres van a Q2 salvo eventualmente uno
    #   que actue como q_star final si n2 es par y los matchings llenan todos los p2 pares).
    columnas = []  # lista de tuplas ('rayo', bloques) o ('par', M_k, H_k)

    if not Q2_base:
        exigir(q_star is not None, 'falta_q_star_en_paso_B')
        orden_Q1 = [q for q in Q_pts if q != q_star] + [q_star]
        for q in orden_Q1:
            usados = set()
            bloques = []
            for B in rayos_q[q]:
                bloques.append(B)
                usados.update(B)
            for t in T_pts:
                if t not in usados:
                    bloques.append([t])
            columnas.append(('rayo', bloques))
    else:
        # Si hay q_star en q_libres y queremos usarlo al final o dentro de Q2:
        # Primero ponemos todos los q_libres dentro de Q2; si n2 = |Q2| es par y los matchings
        # requieren n2//2 colores (y no hay ninguno con suma <= b_max para el ultimo par),
        # entonces sacamos un q_star (de Q1_base) al final!
        Q2 = Q2_base + q_libres
        Q1 = list(Q1_base)
        n2 = len(Q2)
        p2 = n2 // 2

        # Comprobar c(t) + h(t) <= p2
        cnt_21 = Counter(lin_21)
        cnt_22 = Counter()
        for t1, t2 in lin_22:
            cnt_22[t1] += 1
            cnt_22[t2] += 1
        for t in T_pts:
            exigir(cnt_22[t] + cnt_21[t] <= p2, 'grado_t_excede_p2', t, cnt_22[t], cnt_21[t], p2)

        # Colorear aristas de lin_22
        max_col = p2
        matchings = colorear_aristas_exacto(lin_22, max_col)
        # Reordenar matchings para que si n2 es par y len(matchings) == p2,
        # el ultimo matching tenga todas sus parejas de suma <= b_max si existe alguno asi.
        q_final_extra = None
        if n2 % 2 == 0 and len(matchings) == p2:
            ok_idx = next((i for i, M in enumerate(matchings)
                           if all(pesos[t1] + pesos[t2] <= b_max for t1, t2 in M)), None)
            if ok_idx is not None:
                matchings[ok_idx], matchings[-1] = matchings[-1], matchings[ok_idx]
            else:
                # Usar q_star de Q1 al final (despues de Q2)
                q_star_q1 = next((q for q in Q1
                                  if all(sum(pesos[t] for t in B) <= b_max for B in rayos_q[q])), None)
                exigir(q_star_q1 is not None, 'falta_espacio_borde_par_en_Vizing')
                Q1.remove(q_star_q1)
                q_final_extra = q_star_q1

        while len(matchings) < p2:
            matchings.append([])

        # Asignar cada recta (2, 1) por t a un par k donde t no este en matchings[k]
        H_pares = [[] for _ in range(p2)]
        for t, mult in cnt_21.items():
            disp = [k for k in range(p2) if all(t not in e for e in matchings[k])]
            exigir(len(disp) >= mult, 'sin_pares_libres_para_21', t, mult, len(disp))
            for k in disp[:mult]:
                H_pares[k].append(t)

        # Armar lista de columnas: Q1 primero, luego los p2 pares de Q2, luego suelta de Q2 (si n2 impar), luego q_final_extra
        for q in Q1:
            usados = set()
            bloques = []
            for B in rayos_q[q]:
                bloques.append(B)
                usados.update(B)
            for t in T_pts:
                if t not in usados:
                    bloques.append([t])
            columnas.append(('rayo', bloques))

        for k in range(p2):
            columnas.append(('par', matchings[k], H_pares[k]))

        if n2 % 2 == 1:
            columnas.append(('rayo', [[t] for t in T_pts]))

        if q_final_extra is not None:
            usados = set()
            bloques = []
            for B in rayos_q[q_final_extra]:
                bloques.append(B)
                usados.update(B)
            for t in T_pts:
                if t not in usados:
                    bloques.append([t])
            columnas.append(('rayo', bloques))

    # Construir las alturas h_col[j][z] para j = 0..n-1, z = 0..D-1
    h_col = []
    j = 0
    for item in columnas:
        if item[0] == 'rayo':
            bloques = item[1]
            # Verificar particion de T_pts
            flat = [t for B in bloques for t in B]
            exigir(len(flat) == len(T_pts) and set(flat) == T_set, 'particion_rayo', bloques)
            hz = []
            pos = 0
            for B in bloques:
                mb = sum(pesos[t] for t in B)
                pos += mb
                val = (n - 1 - j) * A + (D - pos)
                hz.extend([val] * mb)
            exigir(len(hz) == D, 'largo_hz', len(hz), D)
            h_col.append(hz)
            j += 1
        else:
            M_k, H_k = item[1], item[2]
            usados_M = {t for e in M_k for t in e}
            usados_H = set(H_k)
            exigir(usados_M.isdisjoint(usados_H), 'solape_M_H', usados_M & usados_H)
            libres_k = [t for t in T_pts if t not in usados_M and t not in usados_H]
            # Orden comun en cols j y j+1: libres_k, luego H_k, luego cada par (t1, t2) de M_k
            hzL = []
            hzR = []
            pos = 0
            for t in libres_k:
                bt = pesos[t]
                pos += bt
                hzL.extend([(n - 1 - j) * A + (D - pos)] * bt)
                hzR.extend([(n - 2 - j) * A + (D - pos)] * bt)
            for t in H_k:
                bt = pesos[t]
                pos += bt
                # Rebaja A en col izquierda, 0 en derecha -> ambas alturas iguales a (n-2-j)*A + (D-pos)
                val = (n - 2 - j) * A + (D - pos)
                hzL.extend([val] * bt)
                hzR.extend([val] * bt)
            for t1, t2 in M_k:
                b1, b2 = pesos[t1], pesos[t2]
                pos += b1 + b2
                # En las 4 celdas del cuadrado (2x2), la altura final es constante = (n-2-j)*A + (D-pos)
                val = (n - 2 - j) * A + (D - pos)
                hzL.extend([val] * (b1 + b2))
                hzR.extend([val] * (b1 + b2))
            exigir(pos == D and len(hzL) == D and len(hzR) == D, 'largo_par', pos, D)
            h_col.append(hzL)
            h_col.append(hzR)
            j += 2

    exigir(j == n and len(h_col) == n, 'conteo_columnas', j, n)

    # Verificar monotonia en x y z localmente antes de armar G
    for jj in range(n):
        for z in range(D):
            exigir(h_col[jj][z] >= 0, 'altura_neg', jj, z, h_col[jj][z])
            if z + 1 < D:
                exigir(h_col[jj][z] >= h_col[jj][z + 1], 'mono_z', jj, z, h_col[jj][z], h_col[jj][z + 1])
            if jj + 1 < n:
                exigir(h_col[jj][z] >= h_col[jj + 1][z], 'mono_x', jj, z, h_col[jj][z], h_col[jj + 1][z])

    # Construir G_Q (ideal unitario de Q dilatado por A, o vacio si rk(Q) < 3)
    rectas_Q = []
    for F in rectas:
        sq = F & Q_set
        if len(sq) >= 2:
            rectas_Q.append(len(sq))
    if n <= 2 or (rectas_Q and max(rectas_Q) == n):
        G_Q0 = set()
    else:
        _, _, _, G_Q0 = construir_ideal_dprima(n, rectas_Q, orden_cadenas='default')
    G_Q = dilatar(G_Q0, A)

    # Ensamblar ideal 3D completo:
    # 1. Region central: [j*A, (j+1)*A) x [0, h_col[j][z]) x {z}
    # 2. G_T + W*e_x
    # 3. G_Q + D*e_z
    G = set()
    for jj in range(n):
        x0 = jj * A
        for z in range(D):
            h = h_col[jj][z]
            for x in range(x0, x0 + A):
                for y in range(h):
                    G.add((x, y, z))
    for x, y, z in G_T:
        G.add((x + W, y, z))
    for x, y, z in G_Q:
        G.add((x, y, z + D))

    verificar_invariante_I(G, W + D, A, f'salida_A={A}')
    return G


def construir_base_1color(pts, peso, rectas):
    Pset = set(pts)
    n = len(pts)
    ls = [len(F & Pset) for F in rectas if len(F & Pset) >= 2]
    if n <= 2 or (ls and max(ls) == n):
        G0 = set()
    else:
        _, _, _, G0 = construir_ideal_dprima(n, ls, orden_cadenas='default')
    return dilatar(G0, peso)


def ejecutar_pruebas():
    signal.alarm(60)
    total_ideales = 0
    total_monomios = 0

    # --- Prueba 1: 4 colores consecutivos (1, 2, 3, 4), SIN separacion de pesos, con (2,1) en todos los niveles ---
    # Q1 (3 pts, w=1), Q2 (3 pts, w=2), Q3 (4 pts, w=3), Q4 (5 pts, w=4) -> M = 3+6+12+20 = 41? Mantener M ~ 25-32 para rapidez!
    # Usar Q1 (3 pts, w=1), Q2 (3 pts, w=2), Q3 (4 pts, w=3), Q4 (4 pts, w=4) -> D = 3+6+12+16 = 37?
    # Mejor: Q1 (2 pts, w=1), Q2 (3 pts, w=2), Q3 (4 pts, w=3), Q4 (4 pts, w=4) -> M = 2+6+12+16 = 36?
    # Con M = 30: ~5000 monomios, super rapido!
    # Prueba 1A: 5 colores consecutivos (1, 2, 3, 4, 5)!
    # Q1={a1,a2} (w=1), Q2={b1,b2} (w=2), Q3={c1,c2,c3} (w=3), Q4={d1,d2,d3} (w=4), Q5={e1,e2} (w=5)
    # Total M = 2 + 4 + 9 + 12 + 10 = 37 (solo ~9000 monomios!)
    Q1 = ['a1', 'a2']
    Q2 = ['b1', 'b2']
    Q3 = ['c1', 'c2', 'c3']
    Q4 = ['d1', 'd2', 'd3']
    Q5 = ['e1', 'e2']
    P = Q1 + Q2 + Q3 + Q4 + Q5
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    pesos.update({p: 4 for p in Q4})
    pesos.update({p: 5 for p in Q5})
    rectas = completar_rectas(P, [
        ['b1', 'b2', 'a1'],          # (2,1) en Q2 sobre Q1
        ['c1', 'c2', 'a1'],          # (2,1) en Q3 sobre Q1
        ['c1', 'c3', 'b1'],          # (2,1) en Q3 sobre Q2
        ['c2', 'c3', 'a2'],          # (2,1) en Q3 sobre Q1
        ['d1', 'd2', 'a1'],          # (2,1) en Q4 sobre Q1
        ['d1', 'd3', 'b2'],          # (2,1) en Q4 sobre Q2
        ['d2', 'd3', 'c1'],          # (2,1) en Q4 sobre Q3
        ['e1', 'e2', 'c2'],          # (2,1) en Q5 (n=2!) sobre Q3
    ])
    G = construir_base_1color(Q1, 1, rectas)
    T = list(Q1)
    for Qk, wk, bmax in [(Q2, 2, 1), (Q3, 3, 2), (Q4, 4, 3), (Q5, 5, 4)]:
        G = paso_induccion_universal(G, T, Qk, pesos, rectas, bmax, wk)
        T = T + Qk
        sub_pesos = {p: pesos[p] for p in T}
        sub_rectas = [F & set(T) for F in rectas if len(F & set(T)) >= 2]
        # Comprobar rango 3 antes de controlar_ideal
        if max(len(F) for F in sub_rectas) < len(T):
            m = controlar_ideal(G, sub_pesos, sub_rectas)
            total_ideales += 1
            total_monomios += m
            print(f"OK 5_colores_consecutivos_paso_w={wk:d} | M={sum(sub_pesos.values()):2d} | monomios={m}")

    # --- Prueba 2: Paso A + Vizing (2,2) arcoiris de 3 colores distintos (A, A, b1, b2) + (2,1) ---
    # T = Q1 (3 pts, w=1) u Q2 (3 pts, w=2) [base con (2,1) en Q2], b_max = 2, D = 9
    # Q3 (5 pts, w=3, n3=5 impar -> p2=2 pares):
    #   rectas (2,2) arcoiris con suma 1+2=3 <= 3+1=4 y (1+1=2, 2+2=4 <= 4)!
    #   Grafo G_T^sq con Delta = 2 (K_3? No, P_4 o C_4 de 4 aristas -> 2 matchings!) + rectas (2,1) hasta c(t)+h(t)=2!
    Q1 = ['a1', 'a2', 'a3']
    Q2 = ['b1', 'b2', 'b3']
    Q3 = ['c1', 'c2', 'c3', 'c4', 'c5']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    rectas = completar_rectas(P, [
        ['b1', 'b3', 'a3'],                  # (2,1) en Q2
        ['c1', 'c4', 'a1', 'b1'],            # (2,2) arcoiris (3,3,1,2) suma 3 <= 4
        ['c2', 'c5', 'b1', 'b2'],            # (2,2) (3,3,2,2) suma 4 = A+1!
        ['c3', 'c4', 'b2', 'a2'],            # (2,2) arcoiris (3,3,2,1)
        ['c1', 'c5', 'a2', 'a3'],            # (2,2) (3,3,1,1) -> camino a1-b1-b2-a2-a3, Delta=2, 2 matchings!
        ['c2', 'c3', 'b3'],                  # (2,1) en b3
        ['c4', 'c5', 'b3'],                  # segundo (2,1) en b3 (h=2 = p2!)
        ['c3', 'c5', 'a1'],                  # (2,1) en a1 (c+h = 1+1 = 2 = p2!)
    ])
    G = construir_base_1color(Q1, 1, rectas)
    G = paso_induccion_universal(G, Q1, Q2, pesos, rectas, 1, 2)
    m = controlar_ideal(G, {p: pesos[p] for p in Q1 + Q2}, [F & set(Q1 + Q2) for F in rectas if len(F & set(Q1 + Q2)) >= 2])
    total_ideales += 1
    total_monomios += m
    G = paso_induccion_universal(G, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    m = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m
    print(f"OK Vizing_22_arcoiris_impar_5pts   | M={sum(pesos.values()):2d} | monomios={m}")

    # --- Prueba 3: Vizing (2,2) arcoiris con n_k PAR (n3 = 4, p2 = 2) donde el 2do matching tiene suma 1+1=2 <= b_max=2 ---
    Q1 = ['a1', 'a2', 'a3', 'a4', 'a5']
    Q2 = ['b1', 'b2']
    Q3 = ['c1', 'c2', 'c3', 'c4']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    rectas = completar_rectas(P, [
        ['c1', 'c2', 'a1', 'b1'],   # suma 3 > b_max=2 (va al par 0)
        ['c3', 'c4', 'a2', 'b2'],   # suma 3 > b_max=2 (va al par 0, disjunta!)
        ['c1', 'c3', 'a3', 'a4'],   # suma 2 <= b_max=2 (puede ir al par 1 final!)
        ['c2', 'c3', 'a5'],         # (2,1) en a5
        ['c1', 'c4', 'a5'],         # segundo (2,1) en a5 (h=2 = p2!)
    ])
    G = construir_base_1color(Q1, 1, rectas)
    G = paso_induccion_universal(G, Q1, Q2, pesos, rectas, 1, 2)
    G = paso_induccion_universal(G, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    m = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m
    print(f"OK Vizing_22_par_borde_bmax        | M={sum(pesos.values()):2d} | monomios={m}")

    # --- Prueba 4: Paso B - rayos arcoiris (1,3) y (1,4) de tamano >= 3 con suma <= A + 1 ---
    # T = Q1 (4 pts, w=1) u Q2 (3 pts, w=2), b_max = 2, D = 10
    # Q3 (4 pts, w=4): rayos (1,4) de pesos (1,1,1,2) suma 5 = A+1! y (1,3) de pesos (1,2,2) suma 5 = A+1!
    # Un punto q4 tiene solo un rayo (1,2) de pesos (1,1) suma 2 <= b_max = 2 (sirve como q* sin ser aislado!)
    Q1 = ['a1', 'a2', 'a3', 'a4']
    Q2 = ['b1', 'b2', 'b3']
    Q3 = ['c1', 'c2', 'c3', 'c4']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 4 for p in Q3})
    rectas = completar_rectas(P, [
        ['c1', 'a1', 'a2', 'a3', 'b1'],   # (1,4) arcoiris, masa 1+1+1+2 = 5 = A+1!
        ['c2', 'a1', 'b2', 'b3'],         # (1,3) arcoiris, masa 1+2+2 = 5 = A+1!
        ['c2', 'a2', 'a4'],               # (1,2) adicional en c2
        ['c3', 'a3', 'a4', 'b2'],         # (1,3) arcoiris, masa 1+1+2 = 4 <= A+1!
        ['c4', 'a1', 'a4'],               # q*=c4 con rayo (1,2) de masa 2 <= b_max=2!
        ['c1', 'c2', 'c3'],               # recta monocroma en Q3
    ])
    # Base T = Q1 u Q2 (en T la recta {a1,a2,a3,b1} es (3,1) en Q1,Q2 -> usamos Teorema B en Q2,Q1!)
    G_T, _ = construir_teorema_B(Q2, Q1, [F & set(Q1 + Q2) for F in rectas if len(F & set(Q1 + Q2)) >= 2], 2, 1)
    m0 = controlar_ideal(G_T, {p: pesos[p] for p in Q1 + Q2}, [F & set(Q1 + Q2) for F in rectas if len(F & set(Q1 + Q2)) >= 2])
    total_ideales += 1
    total_monomios += m0
    G = paso_induccion_universal(G_T, Q1 + Q2, Q3, pesos, rectas, 2, 4)
    m = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m
    print(f"OK Paso_B_rayos_1r_arcoiris_M=26   | M={sum(pesos.values()):2d} | monomios={m}")

    # --- Prueba 5: Paso UNIFICADO Q_k = Q_k^(1) u Q_k^(2) en el MISMO color! ---
    # T = Q1 (3 pts, w=1) u Q2 (2 pts, w=2), b_max = 2, D = 7
    # Q3 (5 pts, w=3):
    #   Q3^(1) = {c1, c2} con rayos (1,3) {c1, a1, a2, b1} (masa 4 = A+1) y (1,2) {c2, b1, b2} (masa 4 = A+1)!
    #   Q3^(2) = {c3, c4, c5} (n2=3 impar!) con (2,2) arcoiris {c3, c4, a3, b2} (masa 3 <= 4) y (2,1) {c3, c5, a1}, {c4, c5, b1}!
    #   Notar que NINGUN punto de Q3^(1) tiene rayos <= b_max, y funciona porque Q3^(2) cierra el borde!
    Q1 = ['a1', 'a2', 'a3']
    Q2 = ['b1', 'b2']
    Q3 = ['c1', 'c2', 'c3', 'c4', 'c5']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    rectas = completar_rectas(P, [
        ['c1', 'a1', 'a2', 'b1'],     # (1,3) en Q3^(1), masa 4 = A+1
        ['c2', 'b1', 'b2'],           # (1,2) en Q3^(1), masa 4 = A+1
        ['c3', 'c4', 'a3', 'b2'],     # (2,2) arcoiris en Q3^(2), masa 3 <= 4
        ['c3', 'c5', 'a1'],           # (2,1) en Q3^(2)
        ['c4', 'c5', 'b1'],           # (2,1) en Q3^(2)
        ['c1', 'c2', 'c5'],           # recta monocroma cruzando Q3^(1) y Q3^(2)!
    ])
    G_T = construir_base_1color(Q1, 1, [F & set(Q1) for F in rectas if len(F & set(Q1)) >= 2])
    G_T = paso_induccion_universal(G_T, Q1, Q2, pesos, rectas, 1, 2)
    G = paso_induccion_universal(G_T, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    m = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m
    print(f"OK Paso_UNIFICADO_Q1_y_Q2_juntos   | M={sum(pesos.values()):2d} | monomios={m}")

    # --- Prueba 6: Base de Teorema A (3,1) en (Q2, Q1) + Paso A (2,1) en Q3 + Paso B en Q4 ---
    # Q1 (2 pts, w=1), Q2 (4 pts, w=2) con (3,1) {b1,b2,b3,a1} -> Teorema A (w=2, a=1)!
    # Q3 (3 pts, w=3) con (2,1) sobre Q1 y Q2!
    # Q4 (3 pts, w=4) con (1,3) arcoiris {d1, a1, a2, b4} (masa 4 <= 5) y {d2, b1, c1} (masa 5 = A+1) y d3 libre!
    Q1 = ['a1', 'a2']
    Q2 = ['b1', 'b2', 'b3', 'b4']
    Q3 = ['c1', 'c2', 'c3']
    Q4 = ['d1', 'd2', 'd3']
    P = Q1 + Q2 + Q3 + Q4
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    pesos.update({p: 4 for p in Q4})
    rectas = completar_rectas(P, [
        ['b1', 'b2', 'b3', 'a1'],     # (3,1) en (Q2, Q1) -> Teorema A!
        ['c1', 'c2', 'b4'],           # (2,1) en Q3 sobre Q2
        ['c1', 'c3', 'a2'],           # (2,1) en Q3 sobre Q1
        ['d1', 'a1', 'a2', 'b4'],     # (1,3) arcoiris en Q4, masa 4 <= 5
        ['d2', 'b1', 'c1'],           # (1,2) arcoiris en Q4, masa 5 = A+1
    ])
    sub12 = [F & set(Q1 + Q2) for F in rectas if len(F & set(Q1 + Q2)) >= 2]
    G_12, _ = construir_teorema_A(Q2, Q1, sub12, 2, 1)
    m12 = controlar_ideal(G_12, {p: pesos[p] for p in Q1 + Q2}, sub12)
    total_ideales += 1
    total_monomios += m12
    G_123 = paso_induccion_universal(G_12, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    sub123 = [F & set(Q1 + Q2 + Q3) for F in rectas if len(F & set(Q1 + Q2 + Q3)) >= 2]
    m123 = controlar_ideal(G_123, {p: pesos[p] for p in Q1 + Q2 + Q3}, sub123)
    total_ideales += 1
    total_monomios += m123
    G_1234 = paso_induccion_universal(G_123, Q1 + Q2 + Q3, Q4, pesos, rectas, 3, 4)
    m1234 = controlar_ideal(G_1234, pesos, rectas)
    total_ideales += 1
    total_monomios += m1234
    print(f"OK Base_ThmA_mas_Q3_y_Q4           | M={sum(pesos.values()):2d} | monomios={m1234}")

    # --- Prueba 7: Base de CUBO_TRES_PESOS (3 colores sin arcoiris) + 4to color con (2,1) y (2,2) arcoiris! ---
    # Q1 (3 pts, w=3), Q2 (3 pts, w=2), Q3 (3 pts, w=1) -> Cubo de 3 pesos (M_base = 18)!
    # Q4 (3 pts, w=4) con (2,1) sobre Q1 y (2,2) arcoiris (4,4,3,2) masa 5 = A+1 sobre Q1 u Q2!
    C1 = ['x1', 'x2', 'x3']  # w = 3
    C2 = ['y1', 'y2', 'y3']  # w = 2
    C3 = ['z1', 'z2', 'z3']  # w = 1
    C4 = ['u1', 'u2', 'u3']  # w = 4
    P = C1 + C2 + C3 + C4
    pesos = {p: 3 for p in C1}
    pesos.update({p: 2 for p in C2})
    pesos.update({p: 1 for p in C3})
    pesos.update({p: 4 for p in C4})
    rectas = completar_rectas(P, [
        ['x1', 'x2', 'y1', 'y2'],     # (2,2) en cubo (C1, C2)
        ['x1', 'z1', 'z2'],           # (1,2) en cubo (C1, C3)
        ['y1', 'y3', 'z3'],           # (2,1) en cubo (C2, C3)
        ['u1', 'u2', 'x3', 'y3'],     # (2,2) arcoiris (4,4,3,2), suma 5 = A+1!
        ['u1', 'u3', 'z1'],           # (2,1) en C4 sobre C3
        ['u2', 'u3', 'x1'],           # (2,1) en C4 sobre C1
    ])
    sub123 = [F & set(C1 + C2 + C3) for F in rectas if len(F & set(C1 + C2 + C3)) >= 2]
    G_cubo, _ = construir_cubo_tres(C1, C2, C3, sub123, 3, 2, 1)
    mc = controlar_ideal(G_cubo, {p: pesos[p] for p in C1 + C2 + C3}, sub123)
    total_ideales += 1
    total_monomios += mc
    G_4 = paso_induccion_universal(G_cubo, C1 + C2 + C3, C4, pesos, rectas, 3, 4)
    m4 = controlar_ideal(G_4, pesos, rectas)
    total_ideales += 1
    total_monomios += m4
    print(f"OK Base_Cubo3_mas_4to_color        | M={sum(pesos.values()):2d} | monomios={m4}")

    # --- Prueba 8: Q_k^(2) par lleno + q* de Q_k^(1) colocado al final! ---
    # T = Q1 (2 pts, w=1) u Q2 (2 pts, w=2), b_max = 2, D = 6
    # Q3 (5 pts, w=3): Q3^(2) = {c1,c2,c3,c4} (n2=4 par, p2=2) con 2 matchings de suma 3 > b_max=2,
    #                  Q3^(1) = {c5} con rayo (1,2) {c5, a1, a2} de masa 2 <= b_max=2!
    Q1 = ['a1', 'a2']
    Q2 = ['b1', 'b2']
    Q3 = ['c1', 'c2', 'c3', 'c4', 'c5']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    rectas = completar_rectas(P, [
        ['c1', 'c2', 'a1', 'b1'],     # suma 3 > 2 (matching 0)
        ['c3', 'c4', 'b1', 'b2'],     # suma 4 > 2 (matching 1 -> ambos matchings tienen suma > b_max!)
        ['c5', 'a1', 'a2'],           # q* en Q3^(1) con rayo masa 2 <= b_max=2!
    ])
    G_T = construir_base_1color(Q1, 1, [F & set(Q1) for F in rectas if len(F & set(Q1)) >= 2])
    G_T = paso_induccion_universal(G_T, Q1, Q2, pesos, rectas, 1, 2)
    G = paso_induccion_universal(G_T, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    m = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m
    print(f"OK Vizing_par_lleno_con_qstar      | M={sum(pesos.values()):2d} | monomios={m}")

    # --- Prueba 9: Casos borde de rango < 3 (colores colineales y de tamano 1) ---
    # Q1={a1,a2,a3} colineal (w=1), Q2={b1} (w=2), Q3={c1,c2,c3} colineal (w=3) con rayo (1,2) {c1,a1,b1} masa 3 <= 4 y c3 libre!
    Q1 = ['a1', 'a2', 'a3']
    Q2 = ['b1']
    Q3 = ['c1', 'c2', 'c3']
    P = Q1 + Q2 + Q3
    pesos = {p: 1 for p in Q1}
    pesos.update({p: 2 for p in Q2})
    pesos.update({p: 3 for p in Q3})
    rectas = completar_rectas(P, [
        ['a1', 'a2', 'a3'],
        ['c1', 'c2', 'c3'],
        ['c1', 'a1', 'b1'],
    ])
    G = construir_base_1color(Q1, 1, rectas)
    G = paso_induccion_universal(G, Q1, Q2, pesos, rectas, 1, 2)
    m2 = controlar_ideal(G, {p: pesos[p] for p in Q1 + Q2}, [F & set(Q1 + Q2) for F in rectas if len(F & set(Q1 + Q2)) >= 2])
    total_ideales += 1
    total_monomios += m2
    G = paso_induccion_universal(G, Q1 + Q2, Q3, pesos, rectas, 2, 3)
    m3 = controlar_ideal(G, pesos, rectas)
    total_ideales += 1
    total_monomios += m3
    print(f"OK Borde_colores_colineales_n1     | M={sum(pesos.values()):2d} | monomios={m3}")

    print("\n--- RESUMEN INDUCCION UNIVERSAL ---")
    print(f"Ideales 3D completos verificados: {total_ideales}")
    print(f"Monomios totales verificados:     {total_monomios}")


if __name__ == '__main__':
    ejecutar_pruebas()
