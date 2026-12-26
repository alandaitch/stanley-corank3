#!/usr/bin/env python3
"""Control independiente de herramientas/RESULTADO_3.md (Lema C4 y Teorema C4):
1. Clasificacion exhaustiva de los 4.096 digrafos de 4 vertices (exactamente 4 no isomorfos).
2. Construccion exacta del Teorema C4 (Rama 1, Rama 2 con E libre, Subcaso 3a, Subcaso 3b con E libre)
   verificando directamente cada transicion del Lema 4 y las clases reales de contraccion en 30.000
   instancias adversarias (q in {1..4}, x_i=0, u_0>=0, puntos libres E pesados, a(z) extremo).
3. 12 ideales de orden 3D puros explicitos (cierre de orden, pureza de grado sum(a) - 3,
   y serie de Hilbert exacta igual a H_N(y) calculada independientemente por actividad externa H1).
"""
import itertools
import random
from collections import Counter


def stair_cuts(comp):
    """Cortes prefijos (c_1, ..., c_{r-1}) de una composicion de bloques positivos."""
    cuts = []
    acc = 0
    for w in comp[:-1]:
        assert w > 0
        acc += w
        cuts.append(acc)
    return cuts


def lema4_ok(comp_prev, comp_next, window):
    """Verifica el Lema 4: cada corte l' de comp_next cumple l' <= l <= l' + window para algun corte l de comp_prev."""
    assert sum(comp_prev) == sum(comp_next) + window
    c_prev = stair_cuts(comp_prev)
    c_next = stair_cuts(comp_next)
    for lp in c_next:
        if not any(lp <= l <= lp + window for l in c_prev):
            return False
    return True


def contraction_partition(rem, collin_lines, p):
    """Particion exacta en clases de la contraccion (rem)/p."""
    used = {p}
    parts = []
    for line in collin_lines:
        if p in line:
            grp = (line & rem) - {p}
            if grp:
                parts.append(frozenset(grp))
                used |= grp
    for x in sorted(rem - used):
        parts.append(frozenset({x}))
    return parts


def verify_1axis_stack_matroid(all_pts, collin_lines, w, stack):
    """Verifica completamente una pila en 1 eje [(j_s, ordered_groups_s)] sobre la matroide real."""
    rem = set(all_pts)
    prev_comp = None
    for idx, (j, groups) in enumerate(stack):
        assert j in rem, f"borrado {j} no esta en rem"
        exp_parts = set(contraction_partition(rem, collin_lines, j))
        got_parts = [frozenset(g) for g in groups]
        assert len(got_parts) == len(set(got_parts)) and set(got_parts) == exp_parts, (
            f"clases de contraccion no coinciden en etapa {idx} ({j}): {got_parts} vs {exp_parts}"
        )
        comp = [sum(w[x] for x in g) for g in got_parts]
        if prev_comp is not None:
            assert lema4_ok(prev_comp, comp, w[j]), f"Lema 4 fallo en etapa {idx} ({j})"
        prev_comp = comp
        rem.remove(j)
    # Resto final debe ser colineal (rango <= 2)
    if len(rem) > 2:
        assert any(rem <= line for line in collin_lines), f"resto final no colineal: {rem}"
    return True


def build_C4_stack(q, has_x, has_u0, n_E, w):
    """Implementa la prueba constructiva exacta del Teorema C4 sobre N = L_1 U L_2 U {z}.
    Puntos: 'u0' (si has_u0), 'z', 'y0'..'y{q-1}', 'x{i}' (si has_x[i]), 'e0'..'e{n_E-1}'."""
    L1 = set()
    if has_u0:
        L1.add("u0")
    for i in range(q):
        if has_x[i]:
            L1.add(f"x{i}")
    E_pts = [f"e{k}" for k in range(n_E)]
    L1 |= set(E_pts)
    L2 = ({ "u0" } if has_u0 else set()) | {f"y{i}" for i in range(q)}
    all_pts = L1 | L2 | {"z"}
    collin_lines = [L1, L2]
    for i in range(q):
        if has_x[i]:
            collin_lines.append({"z", f"x{i}", f"y{i}"})

    xs = [w[f"x{i}"] if has_x[i] else 0 for i in range(q)]
    ys = [w[f"y{i}"] for i in range(q)]
    P = [i for i in range(q) if has_x[i]]

    def find_hp(vals_a, vals_b, verts):
        if len(verts) <= 1:
            return list(verts)
        for perm in itertools.permutations(verts):
            ok = True
            for k in range(len(perm) - 1):
                u, v = perm[k], perm[k + 1]
                if not (vals_a[u] <= vals_b[v] or (vals_a[v] <= vals_a[u] <= vals_a[v] + vals_b[v])):
                    ok = False
                    break
            if ok:
                return list(perm)
        return None

    # Rama 1: camino hamiltoniano en D(X, Y)
    hp1 = find_hp(xs, ys, list(range(q)))
    if hp1 is not None:
        # Construccion hacia atras de sigma_q..sigma_1 (con E al final por E2(P1)!)
        sigmas = [None] * q
        sigmas[q - 1] = [f"x{hp1[r]}" for r in range(q - 1) if has_x[hp1[r]]]
        for s in range(q - 2, -1, -1):
            u, v = hp1[s], hp1[s + 1]
            nxt = list(sigmas[s + 1])
            xu = f"x{u}" if has_x[u] else None
            xv = f"x{v}" if has_x[v] else None
            if xs[u] <= ys[v]:
                # Caso (A): quitar x_u de nxt, anexar x_v al final
                if xu is not None:
                    nxt.remove(xu)
                if xv is not None:
                    nxt.append(xv)
            else:
                # Caso (B): reemplazar x_u por x_v en la misma posicion
                assert xu is not None and xs[v] <= xs[u] <= xs[v] + ys[v]
                pos = nxt.index(xu)
                if xv is not None:
                    nxt[pos] = xv
                else:
                    nxt.pop(pos)
            sigmas[s] = nxt
        stack = []
        for s in range(q):
            u = hp1[s]
            L2s = ({"u0"} if has_u0 else set()) | {f"y{hp1[r]}" for r in range(s + 1, q)}
            groups = ([L2s] if L2s else []) + [{pt} for pt in sigmas[s]] + [{"z", f"x{u}"} if has_x[u] else {"z"}] + [{e} for e in E_pts]
            stack.append((f"y{u}", groups))
        # Etapa z:
        u_last = hp1[q - 1]
        groups_z = ([{"u0"}] if has_u0 else []) + [{pt} for pt in sigmas[q - 1]] + ([{f"x{u_last}"}] if has_x[u_last] else []) + [{e} for e in E_pts]
        stack.append(("z", groups_z))
        return "Rama1", all_pts, collin_lines, stack

    # Rama 2: camino hamiltoniano en D(Y, X) sobre P
    hp2 = find_hp(ys, xs, P)
    if hp2 is not None:
        r = len(hp2)
        unpaired_y = [f"y{i}" for i in range(q) if not has_x[i]]
        stack = []
        if r == 0:
            rem_E = list(E_pts)
            for k, ev in enumerate(E_pts):
                L1k = ({"u0"} if has_u0 else set()) | set(E_pts[k + 1 :])
                groups = ([L1k] if L1k else []) + [{y} for y in unpaired_y] + [{"z"}]
                stack.append((ev, groups))
            groups_z = ([{"u0"}] if has_u0 else []) + [{y} for y in unpaired_y]
            stack.append(("z", groups_z))
            return "Rama2", all_pts, collin_lines, stack

        sigmas = [None] * r
        sigmas[r - 1] = unpaired_y + [f"y{hp2[k]}" for k in range(r - 1)]
        for s in range(r - 2, -1, -1):
            u, v = hp2[s], hp2[s + 1]
            nxt = list(sigmas[s + 1])
            yu, yv = f"y{u}", f"y{v}"
            if ys[u] <= xs[v]:
                nxt.remove(yu)
                nxt.append(yv)
            else:
                assert ys[v] <= ys[u] <= ys[v] + xs[v]
                pos = nxt.index(yu)
                nxt[pos] = yv
            sigmas[s] = nxt
        # Borrar primero puntos libres E:
        for k, ev in enumerate(E_pts):
            L1k = ({"u0"} if has_u0 else set()) | {f"x{i}" for i in P} | set(E_pts[k + 1 :])
            groups = [L1k] + [{pt} for pt in sigmas[0]] + [{f"y{hp2[0]}"}, {"z"}]
            stack.append((ev, groups))
        # Luego x_{hp2[0..r-1]}:
        for s in range(r):
            u = hp2[s]
            L1s = ({"u0"} if has_u0 else set()) | {f"x{hp2[k]}" for k in range(s + 1, r)}
            groups = ([L1s] if L1s else []) + [{pt} for pt in sigmas[s]] + [{"z", f"y{u}"}]
            stack.append((f"x{u}", groups))
        # Etapa z:
        u_last = hp2[r - 1]
        groups_z = ([{"u0"}] if has_u0 else []) + [{pt} for pt in sigmas[r - 1]] + [{f"y{u_last}"}]
        stack.append(("z", groups_z))
        return "Rama2", all_pts, collin_lines, stack

    # Rama 3: (S1-max)
    for istar in range(q):
        others = [j for j in range(q) if j != istar]
        if not others or ys[istar] >= max(xs[j] + ys[j] for j in others):
            # Subcaso 3a (z primero, luego L_2 empezando por y_{i*}, dejando L_1 intacta)
            stack = []
            # Etapa 1: z
            g1 = ([{"u0"}] if has_u0 else []) + [
                ({f"x{j}", f"y{j}"} if has_x[j] else {f"y{j}"}) for j in others
            ] + [{f"x{istar}", f"y{istar}"} if has_x[istar] else {f"y{istar}"}] + [{e} for e in E_pts]
            stack.append(("z", g1))
            # Etapas 2..q+1: y_{istar}, luego others por E4(1)
            peel_y = [istar] + others
            for s, u in enumerate(peel_y):
                L2s = ({"u0"} if has_u0 else set()) | {f"y{peel_y[k]}" for k in range(s + 1, q)}
                gs = ([L2s] if L2s else []) + [{f"x{j}"} for j in others if has_x[j]] + (
                    [{f"x{istar}"}] if has_x[istar] else []
                ) + [{e} for e in E_pts]
                stack.append((f"y{u}", gs))
            return "Rama3a", all_pts, collin_lines, stack

    for istar in P:
        others = [j for j in range(q) if j != istar]
        if not others or xs[istar] >= max(xs[j] + ys[j] for j in others):
            # Subcaso 3b (z primero, luego L_1 empezando por x_{i*}, dejando L_2 intacta)
            stack = []
            g1 = ([{"u0"}] if has_u0 else []) + [{e} for e in E_pts] + [
                ({f"x{j}", f"y{j}"} if has_x[j] else {f"y{j}"}) for j in others
            ] + [{f"x{istar}", f"y{istar}"}]
            stack.append(("z", g1))
            peel_x = [istar] + [j for j in P if j != istar]
            rem_L1 = set(L1)
            for u in peel_x:
                rem_L1.remove(f"x{u}")
                gs = ([set(rem_L1)] if rem_L1 else []) + [{f"y{j}"} for j in others] + [{f"y{istar}"}]
                stack.append((f"x{u}", gs))
            for ev in E_pts:
                rem_L1.remove(ev)
                gs = ([set(rem_L1)] if rem_L1 else []) + [{f"y{j}"} for j in others] + [{f"y{istar}"}]
                stack.append((ev, gs))
            return "Rama3b", all_pts, collin_lines, stack

    raise AssertionError(f"Lema C4 fallo: xs={xs}, ys={ys}")


# ---------------- Ideales 3D puros explicitos y H_N(y) por actividad externa H1 ----------------
def build_3d_ideal_from_1axis(w, stack):
    """Construye el ideal 3D explicito Gamma subset N^3 desde una pila en 1 eje."""
    gamma = set()
    x_off = 0
    for j, groups in stack:
        comp = [sum(w[p] for p in g) for g in groups]
        M = sum(comp)
        cuts = stair_cuts(comp)
        # Escalera 2D en (y, z) repetida w[j] veces en x = x_off .. x_off + w[j] - 1
        pts_2d = []
        prev = 0
        for c in cuts:
            for y in range(prev, c):
                for z in range(M - c):
                    pts_2d.append((y, z))
            prev = c
        for dx in range(w[j]):
            for y, z in pts_2d:
                gamma.add((x_off + dx, y, z))
        x_off += w[j]
    return gamma


def h_poly_H1(all_pts, collin_lines, w):
    """Calcula H_N(y) exactamente por actividad externa H1 (herramientas/RESULTADO.md):
    H_N(y) = sum_{base T=(i<j<k)} y^{D(T)} [a_i]_y [a_j]_y [a_k]_y."""
    pts = sorted(all_pts)
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)

    def is_collinear(a, b, c):
        s = {a, b, c}
        return any(s <= line for line in collin_lines)

    def poly_mul(p, q):
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    out[i + j] += a * b
        return out

    deg_tot = sum(w[p] for p in pts) - 3
    H = [0] * (deg_tot + 1)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = pts[i], pts[j], pts[k]
                if is_collinear(a, b, c):
                    continue
                # Actividad externa D(T): peso de puntos e fuera de T que son colineales con 2 pts mayores de T,
                # o cualquier punto menor que el minimo de T (e < a => e es externamente activo en T!),
                # o e en [a, b) colineal con {b, c} -> mas simple: e < c y {e} union subconjunto de T > e dependiente!
                # Definicion exacta de actividad externa en matroide de rango 3 con orden 0 < 1 < ... < n-1:
                # e not in T es externamente activo en T sii e es el MINIMO de su circuito fundamental C(T, e):
                #   - si e < a: C(T, e) subset {e, a, b, c}, min = e => ACTIVO!
                #   - si a < e < b: min(C(T, e)) == e sii C(T, e) = {e, b, c} (colineal con b, c)!
                #   - si e > b: nunca puede ser min de un circuito de tamano >= 3!
                D = 0
                for m in range(n):
                    if m in (i, j, k):
                        continue
                    if m < i:
                        D += w[pts[m]]
                    elif m < j and is_collinear(pts[m], b, c):
                        D += w[pts[m]]
                box = poly_mul(poly_mul([1] * w[a], [1] * w[b]), [1] * w[c])
                for d, coef in enumerate(box):
                    H[D + d] += coef
    # h_d(N^*) = [y^{deg_tot - d}] T_N(1, y) = reversed(H)
    H_rev = list(reversed(H))
    while len(H_rev) > 1 and H_rev[-1] == 0:
        H_rev.pop()
    return H_rev


def verify_3d_pure_ideal(gamma, target_h, expected_deg):
    for x, y, z in gamma:
        if x > 0 and (x - 1, y, z) not in gamma:
            return False, f"no cerrado x: {(x, y, z)}"
        if y > 0 and (x, y - 1, z) not in gamma:
            return False, f"no cerrado y: {(x, y, z)}"
        if z > 0 and (x, y, z - 1) not in gamma:
            return False, f"no cerrado z: {(x, y, z)}"
    for x, y, z in gamma:
        if (x + 1, y, z) not in gamma and (x, y + 1, z) not in gamma and (x, y, z + 1) not in gamma:
            if x + y + z != expected_deg:
                return False, f"maximal deg {x+y+z} != {expected_deg}"
    h_obs = [0] * (expected_deg + 1)
    for x, y, z in gamma:
        h_obs[x + y + z] += 1
    while len(h_obs) > 1 and h_obs[-1] == 0:
        h_obs.pop()
    if h_obs != target_h:
        return False, f"H mismatch: {h_obs} != {target_h}"
    return True, "ok"


def main():
    print("=== CONTROL herramientas/RESULTADO_3.md ===")

    # Bloque 1: Clasificacion exhaustiva de los 4.096 digrafos de 4 vertices
    edges = [(i, j) for i in range(4) for j in range(4) if i != j]
    def has_ham(adj):
        return any(adj[p[0]][p[1]] and adj[p[1]][p[2]] and adj[p[2]][p[3]] for p in itertools.permutations(range(4)))
    seen_iso = set()
    for mask in range(1 << 12):
        A = [[False] * 4 for _ in range(4)]
        B = [[False] * 4 for _ in range(4)]
        for idx, (i, j) in enumerate(edges):
            if (mask >> idx) & 1:
                A[i][j] = True
            else:
                B[j][i] = True
        if has_ham(A) or has_ham(B):
            continue
        canon = min(tuple(A[p[i]][p[j]] for i, j in edges) for p in itertools.permutations(range(4)))
        seen_iso.add(canon)
    assert len(seen_iso) == 4
    print(f"[OK] Bloque 1: 4.096 digrafos de 4 vertices verificados; exactamente {len(seen_iso)} tipos no isomorfos sin camino en A ni en comp-rev(A). 0 fallas.")

    # Bloque 2: 30.000 instancias adversarias del Teorema C4
    rng = random.Random(20261202)
    branch_counts = Counter()
    for t in range(30000):
        q = rng.choice([1, 2, 3, 4, 4, 4, 4])
        has_u0 = rng.choice([True, True, False])
        n_E = rng.choice([0, 0, 1, 2, 3])
        has_x = [True] * q if rng.random() < 0.75 else [rng.random() < 0.7 for _ in range(q)]
        if sum(has_x) + (1 if has_u0 else 0) + n_E < 2:
            n_E = 2
        mode = rng.randint(0, 3)
        w = {"z": rng.choice([1, 2, 100, 10**6, int(10 ** (rng.random() * 6))])}
        if has_u0:
            w["u0"] = rng.choice([1, 50, 10**6, int(10 ** (rng.random() * 5))])
        for k in range(n_E):
            w[f"e{k}"] = rng.choice([1, 50, 10**6, int(10 ** (rng.random() * 6))])
        for i in range(q):
            if mode == 0:
                w[f"y{i}"] = int(10 ** (rng.random() * 5))
                if has_x[i]: w[f"x{i}"] = int(10 ** (rng.random() * 5))
            elif mode == 1:
                w[f"y{i}"] = rng.choice([1, 2, 5, 10, 50, 500, 1000, 50000])
                if has_x[i]: w[f"x{i}"] = rng.choice([1, 2, 5, 10, 50, 500, 1000, 50000])
            elif mode == 2:
                # Forzar casos duros de Rama 3a y 3b (2 chicos + 2 grandes con 1 dominante!)
                w[f"y{i}"] = rng.randint(1, 5) if i < 2 else (rng.randint(500, 1000) if i == 2 else rng.randint(5000, 20000))
                if has_x[i]:
                    w[f"x{i}"] = rng.randint(20, 400) if i < 2 else (rng.randint(1, 10) if i == 2 else rng.randint(100, 1000))
            else:
                w[f"y{i}"] = rng.randint(1, 15)
                if has_x[i]: w[f"x{i}"] = rng.randint(1, 15)
        br, all_pts, collin_lines, stack = build_C4_stack(q, has_x, has_u0, n_E, w)
        verify_1axis_stack_matroid(all_pts, collin_lines, w, stack)
        branch_counts[br] += 1
    assert all(branch_counts[k] > 0 for k in ("Rama1", "Rama2", "Rama3a", "Rama3b")), f"faltan ramas: {branch_counts}"
    print(f"[OK] Bloque 2: 30.000 instancias adversarias del Teorema C4 verificadas (clases de contraccion + Lema 4), ramas={dict(branch_counts)}. 0 fallas.")

    # Bloque 3: 12 ideales de orden 3D puros explicitos verificados contra H_N(y) por actividad externa H1!
    # Incluimos ejemplos concretos y casos pequenos que activan estrictamente Rama 1, Rama 2, Rama 3a y Rama 3b!
    ideal_cases = [
        ("Rama1_(4,3)x4_az10", 4, [True]*4, True, 0, {"u0":1, "z":10, "x0":4, "x1":4, "x2":4, "x3":4, "y0":3, "y1":3, "y2":3, "y3":3}),
        ("Rama1_with_E_and_missing", 4, [True, True, False, True], True, 2, {"u0":2, "z":5, "x0":3, "x1":2, "x3":4, "y0":2, "y1":3, "y2":2, "y3":2, "e0":4, "e1":1}),
        ("Rama1_disjoint_L1_L2", 4, [True]*4, False, 1, {"z":6, "x0":3, "x1":2, "x2":4, "x3":3, "y0":2, "y1":3, "y2":2, "y3":3, "e0":5}),
        # Rama 2 (D(X,Y) sin camino: y0=1, y1=1 < min(x)=2 con x0=5, x1=9 -> dos fuentes en D(X,Y); D(Y,X) tiene camino!)
        ("Rama2_with_E", 4, [True]*4, True, 2, {"u0":1, "z":4, "x0":5, "x1":9, "x2":2, "x3":3, "y0":1, "y1":1, "y2":3, "y3":3, "e0":4, "e1":2}),
        ("Rama2_no_u0", 4, [True]*4, False, 1, {"z":5, "x0":5, "x1":9, "x2":2, "x3":3, "y0":1, "y1":1, "y2":3, "y3":3, "e0":3}),
        ("Rama2_unpaired", 4, [True, True, True, False], True, 1, {"u0":2, "z":4, "x0":5, "x1":9, "x2":2, "y0":1, "y1":1, "y2":3, "y3":2, "e0":3}),
        # Rama 3a (D(X,Y) y D(Y,X) ambos sin camino, y3 domina!)
        ("Rama3a_y_dom_with_E", 4, [True]*4, True, 1, {"u0":1, "z":4, "x0":4, "x1":7, "x2":2, "x3":3, "y0":1, "y1":1, "y2":9, "y3":14, "e0":4}),
        ("Rama3a_no_u0", 4, [True]*4, False, 1, {"z":3, "x0":4, "x1":7, "x2":2, "x3":3, "y0":1, "y1":1, "y2":9, "y3":14, "e0":3}),
        # Rama 3b (D(X,Y) y D(Y,X) ambos sin camino, x3 domina, con puntos libres E pesados!)
        ("Rama3b_x_dom_with_E", 4, [True]*4, True, 2, {"u0":1, "z":4, "y0":4, "y1":7, "y2":2, "y3":3, "x0":1, "x1":1, "x2":9, "x3":14, "e0":5, "e1":4}),
        ("Rama3b_no_u0_with_E", 4, [True]*4, False, 1, {"z":3, "y0":4, "y1":7, "y2":2, "y3":3, "x0":1, "x1":1, "x2":9, "x3":14, "e0":6}),
        ("Rama1_az1_small", 4, [True]*4, True, 0, {"u0":3, "z":1, "x0":3, "x1":3, "x2":2, "x3":2, "y0":2, "y1":2, "y2":3, "y3":3}),
        ("Rama3b_huge_E", 4, [True]*4, True, 1, {"u0":2, "z":3, "y0":4, "y1":7, "y2":2, "y3":3, "x0":1, "x1":1, "x2":9, "x3":14, "e0":9}),
    ]
    seen_br = Counter()
    for desc, q, has_x, has_u0, n_E, w in ideal_cases:
        br, all_pts, collin_lines, stack = build_C4_stack(q, has_x, has_u0, n_E, w)
        verify_1axis_stack_matroid(all_pts, collin_lines, w, stack)
        seen_br[br] += 1
        gamma = build_3d_ideal_from_1axis(w, stack)
        th = h_poly_H1(all_pts, collin_lines, w)
        ok, msg = verify_3d_pure_ideal(gamma, th, sum(w[p] for p in all_pts) - 3)
        assert ok, f"Ideal 3D fallo en {desc} ({br}): {msg}"
    assert set(seen_br.keys()) == {"Rama1", "Rama2", "Rama3a", "Rama3b"}, f"ramas en ideales 3D: {dict(seen_br)}"
    print(f"[OK] Bloque 3: {len(ideal_cases)} ideales de orden 3D puros explicitos verificados contra H_N(y) por actividad externa H1 (ramas={dict(seen_br)}). 0 fallas.")
    print("=== TODOS LOS CONTROLES PASARON CON 0 FALLAS ===")


if __name__ == "__main__":
    main()
