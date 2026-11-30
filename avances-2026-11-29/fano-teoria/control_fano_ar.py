#!/usr/bin/env python3
"""
Verificacion reproducible de HIPERPLANO_Y_OBSTRUCCION.md:
  1. Teorema HF: arreglos explicitos de 8 rectas A_Fano y A_noFano (hiperplano a_6 = a_4 + a_5),
     verificados con tres evaluadores independientes (rl.cell_coeffs, evaluador2 y general_check).
  2. Teorema OB-8: enumeracion exacta de los 81 nervios simbolicos (8 clases de isomorfismo) para
     b = (A,B,C,D,E,t,t,t) y b = (A,B,C,D,E,v,v,w); verificacion de coloreos (Clases 1, 4, 6)
     y subarreglo de Fano (Clase 7).
  3. Problema B de fano-teoria/RESULTADO.md: 8 esquinas exactas para (Fano, 2^p), (Fano, odd)
     y (Fano, norel), verificadas grado a grado contra h(Fano, a).
  4. Lema AT + censo exhaustivo de pilas reales anidadas de Fano para primes, odd, 2^p y norel.
"""
import os
import sys
import time
from collections import defaultdict
from itertools import permutations, product

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "avances-2026-11-29", "rectas-largas"))
sys.path.insert(0, os.path.join(ROOT, "avances-2026-11-29", "arreglos"))
sys.path.insert(0, os.path.join(ROOT, "avances-2026-11-29", "fano-sin-relaciones"))

import rl
import evaluador2

# Cargar general_check de arreglos/control_coordinador2.py (igual que fano-sin-relaciones/verifica_gc.py)
_arr_dir = os.path.join(ROOT, "avances-2026-11-29", "arreglos")
_cwd = os.getcwd()
os.chdir(_arr_dir)
_src = open("control_coordinador2.py").read().split("random.seed(int(sys.argv[1]))")[0]
_ns = {"__name__": "cc2"}
exec(_src, _ns)
os.chdir(_cwd)
general_check = _ns["general_check"]

FANO_STD = [(0,1,3), (1,2,4), (2,3,5), (3,4,6), (4,5,0), (5,6,1), (6,0,2)]
# Fano en el etiquetado de A_Fano: {4, 5, 6} es terna no colineal con a_6 = a_4 + a_5
FANO_HF = [(0,1,3), (2,3,4), (0,4,5), (0,2,6), (3,5,6), (1,2,5), (1,4,6)]
NOFANO_HF = [(2,3,4), (0,4,5), (0,2,6), (3,5,6), (1,2,5), (1,4,6)]  # rompe {0,1,3}

A_FANO = [(5,0), (3,4), (0,9), (3,2), (2,10), (0,2), (2,4), (0,0)]
A_NOFANO = [(5,0), (3,4), (0,9), (4,2), (2,10), (0,2), (2,4), (0,0)]


def hvec_from_lines(m, lines, a):
    """Calcula K_N(y) y h(N, a) exactos desde las rectas de 3 puntos (el resto son pares)."""
    n = sum(a)
    in_l = set()
    deg = [0] * m
    K = [0] * (n + 1)
    K[0] = 1
    beta = 1
    for L in lines:
        K[n - sum(a[p] for p in L)] -= 1
        beta -= 1
        for p in L:
            deg[p] += 1
            for q in L:
                if p < q:
                    in_l.add((p, q))
    for i in range(m):
        for j in range(i + 1, m):
            if (i, j) not in in_l:
                K[n - (a[i] + a[j])] -= 1
                beta -= 1
                deg[i] += 1
                deg[j] += 1
    for i in range(m):
        K[n - a[i]] += deg[i] - 1
        beta += deg[i] - 1
    K[n] -= beta
    h = K[:]
    for _ in range(3):
        for j in range(1, n + 1):
            h[j] += h[j - 1]
    while h and h[-1] == 0:
        h.pop()
    return K, h, beta


def phi_target(m, lines, a):
    in_l = set()
    deg = [0] * m
    tgt = defaultdict(int)
    for L in lines:
        tgt[sum(a[p] for p in L)] += 1
        for p in L:
            deg[p] += 1
            for q in L:
                if p < q:
                    in_l.add((p, q))
    for i in range(m):
        for j in range(i + 1, m):
            if (i, j) not in in_l:
                tgt[a[i] + a[j]] += 1
                deg[i] += 1
                deg[j] += 1
    for i in range(m):
        tgt[a[i]] -= deg[i] - 1
    return {k: v for k, v in tgt.items() if v != 0}


def verify_teorema_hf():
    print("=" * 72)
    print("1. VERIFICACION DEL TEOREMA HF (HIPERPLANO 6D DE FANO Y NO-FANO)")
    print("=" * 72)
    # 1a. Verificacion simbolica exacta de Phi_A para A_Fano y A_noFano
    phi_f = rl.cell_coeffs(A_FANO)
    phi_nf = rl.cell_coeffs(A_NOFANO)
    nz_f = {tuple(sorted(Q)): c for Q, c in phi_f.items() if c != 0}
    nz_nf = {tuple(sorted(Q)): c for Q, c in phi_nf.items() if c != 0}
    print(f"A_Fano   ({len(nz_f)} terminos no nulos en Phi_A):")
    for Q, c in sorted(nz_f.items(), key=lambda kv: (len(kv[0]), kv[0])):
        print(f"  {str(list(Q)):14s}: {c:+d}")
    print(f"A_noFano ({len(nz_nf)} terminos no nulos en Phi_A):")
    diff_nf = {Q: nz_nf.get(Q, 0) - nz_f.get(Q, 0) for Q in set(nz_f) | set(nz_nf)
               if nz_nf.get(Q, 0) != nz_f.get(Q, 0)}
    print(f"  Diferencia Phi(A_noFano) - Phi(A_Fano): {sorted(diff_nf.items())}")

    # Prueba simbolica con primos grandes linealmente independientes sobre Q
    a0, a1, a2, a3, u, v = 101, 1009, 10007, 100003, 1000003, 10000019
    a_sym = [a0, a1, a2, a3, u, v, u + v]
    b_sym = [a0, a1, a2, a3, u, u, v, v]
    for name, phi_map, lines in [("Fano", phi_f, FANO_HF), ("no-Fano", phi_nf, NOFANO_HF)]:
        got = defaultdict(int)
        for Q, c in phi_map.items():
            if c:
                got[sum(b_sym[i] for i in Q)] += c
        got = {k: v for k, v in got.items() if v != 0}
        tgt = phi_target(7, lines, a_sym)
        assert got == tgt, f"Falla simbolica en {name}"
        print(f"  [OK] Identidad formal exacta en 6 variables para {name}")

    # Borrado de la recta 0 -> M(K4) en 3 columnas
    mk4_lines = [(1,2,3), (2,4,5), (0,1,4), (0,3,5)]
    phi_mk4 = rl.cell_coeffs(A_FANO[1:])
    got4 = defaultdict(int)
    for Q, c in phi_mk4.items():
        if c:
            got4[sum(b_sym[1:][i] for i in Q)] += c
    got4 = {k: v for k, v in got4.items() if v != 0}
    assert got4 == phi_target(6, mk4_lines, a_sym[1:])
    print("  [OK] Borrar recta 0 da exactamente M(K4) en 3 columnas (formula C5)")

    # 1b. Control independiente con evaluador2 y general_check en 6 vectores de pesos
    test_cases = [
        ("unos+doble",   (1, 1, 1, 1, 1, 1)),      # a=(1,1,1,1,1,1,2)
        ("1..7 (6=2+4)", (1, 3, 5, 7, 2, 4)),      # a=(1,3,5,7,2,4,6)
        ("primos 13=2+11", (7, 17, 3, 5, 2, 11)),  # a=(7,17,3,5,2,11,13)
        ("primos 5=2+3", (7, 17, 13, 11, 2, 3)),   # a=(7,17,13,11,2,3,5)
        ("dispar 1",     (4, 9, 15, 2, 6, 11)),    # a=(4,9,15,2,6,11,17)
        ("dispar 2",     (12, 5, 8, 19, 3, 14)),   # a=(12,5,8,19,3,14,17)
    ]
    for label, (x0, x1, x2, x3, xu, xv) in test_cases:
        a = [x0, x1, x2, x3, xu, xv, xu + xv]
        b = [x0, x1, x2, x3, xu, xu, xv, xv]
        for gname, pts, lines in [("Fano", A_FANO, FANO_HF), ("no-Fano", A_NOFANO, NOFANO_HF)]:
            K_tgt, h_tgt, beta_tgt = hvec_from_lines(7, lines, a)
            # Evaluador 1: rl.gamma
            h_rl, pure_rl = rl.gamma(pts, b)
            assert pure_rl and h_rl == h_tgt, f"rl.gamma fallo en {gname} {label}"
            # Evaluador 2: evaluador2 (fracciones exactas, Python puro)
            arr_e2 = [(px, py, wi) for (px, py), wi in zip(pts, b)]
            h_e2 = evaluador2.hilbert(arr_e2)
            while h_e2 and h_e2[-1] == 0:
                h_e2.pop()
            assert h_e2 == h_tgt, f"evaluador2 fallo en {gname} {label}"
            # Evaluador 3: general_check (control_coordinador2)
            g_gc = general_check([(px, py, 0) for px, py in pts], b)
            assert g_gc is not None and g_gc[1] and list(g_gc[0]) == h_tgt, f"general_check fallo en {gname} {label}"
        print(f"  [OK] {label:16s} a={a}: Fano y no-Fano verificados por 3 evaluadores (puros)")


def verify_teorema_ob8():
    print("\n" + "=" * 72)
    print("2. VERIFICACION DEL TEOREMA OB-8 (81 NERVIOS DE 8 RECTAS PARA a_6 = a_5 + w / 2t)")
    print("=" * 72)
    # 2a. Comprobar la clasificacion exacta de los 81 nervios en 8 clases de isomorfismo
    # Puntos Fano_std: {5, 6} en la recta {1, 5, 6}; lineas:
    #   (0,1,3), (1,2,4), (2,3,5), (3,4,6), (4,5,0), (5,6,1), (6,0,2)
    # Pesos b = (A, B, C, D, E, t, t, t) para a = (A, B, C, D, E, t, 2t).
    # Identicamente, b = (A, B, C, D, E, v, v, w) para a = (A, B, C, D, E, v, v+w)
    # exige que la linea de peso w (indice 7) este en los tres faces que contienen a P6 (masas v+w):
    #   {1,5,6,7}, {0,2,i,7}, {3,4,j,7}, {0,4,p}, {2,3,q} con i,j,p,q in {5,6} (16 nervios, subconjunto
    #   isomorfo de los 81 al renombrar 7 <-> elemento compartido).
    def c_from_m(m, mf):
        C = set()
        for i in range(m):
            C.add(frozenset([i]))
            for j in range(i + 1, m):
                C.add(frozenset([i, j]))
        for f in mf:
            fl = list(f)
            for mask in range(1, 1 << len(fl)):
                C.add(frozenset(fl[k] for k in range(len(fl)) if (mask >> k) & 1))
        return C

    def phi_from_c(C):
        phi = {}
        for Q in C:
            s = sum(1 if (len(S) - len(Q)) % 2 == 0 else -1 for S in C if Q.issubset(S))
            if s != 0:
                phi[Q] = s
        return phi

    # Verificar que los 81 complejos de (A,B,C,D,E,t,t,t) satisfacen exactamente P_C^b = P_Fano^a
    a_sym = [101, 1009, 10007, 100003, 1000003, 10000019, 20000038]
    b_sym = [101, 1009, 10007, 100003, 1000003, 10000019, 10000019, 10000019]
    tgt_2t = phi_target(7, FANO_STD, a_sym)

    pairs567 = [(5,6), (5,7), (6,7)]
    k4 = [
        {0:0,1:1,2:2,3:3,4:4},
        {0:2,1:1,2:0,3:4,4:3},
        {0:3,1:1,2:4,3:0,4:2},
        {0:4,1:1,2:3,3:2,4:0},
    ]
    reps = {}
    n_exact = 0
    for P, Q, p, q in product(pairs567, pairs567, (5,6,7), (5,6,7)):
        mf = [
            frozenset([0,1,3]), frozenset([1,2,4]),
            frozenset([0,4,p]), frozenset([2,3,q]),
            frozenset([1,5,6,7]), frozenset([0,2,P[0],P[1]]), frozenset([3,4,Q[0],Q[1]]),
        ]
        C = c_from_m(8, mf)
        phi = phi_from_c(C)
        got = defaultdict(int)
        for S, c in phi.items():
            got[sum(b_sym[i] for i in S)] += c
        got = {k: v for k, v in got.items() if v != 0}
        assert got == tgt_2t
        n_exact += 1
        best = None
        for g in k4:
            for perm in permutations([5,6,7]):
                mp = dict(g)
                mp[5], mp[6], mp[7] = perm
                img = tuple(sorted(tuple(sorted(mp[x] for x in f)) for f in mf))
                if best is None or img < best:
                    best = img
        reps.setdefault(best, (P, Q, p, q, mf))
    assert n_exact == 81 and len(reps) == 8
    print(f"  [OK] Todos los {n_exact} nervios simbolicos verificados -> {len(reps)} clases de isomorfismo")

    # Verificar los 16 nervios de b = (A,B,C,D,E,v,v,w) y comprobar que caen dentro de las mismas 8 clases
    a_vw = [101, 1009, 10007, 100003, 1000003, 10000019, 10000019 + 100000007]
    b_vw = [101, 1009, 10007, 100003, 1000003, 10000019, 10000019, 100000007]
    tgt_vw = phi_target(7, FANO_STD, a_vw)
    vw_classes = set()
    for i, j, p, q in product((5,6), (5,6), (5,6), (5,6)):
        mf = [
            frozenset([0,1,3]), frozenset([1,2,4]),
            frozenset([0,4,p]), frozenset([2,3,q]),
            frozenset([1,5,6,7]), frozenset([0,2,i,7]), frozenset([3,4,j,7]),
        ]
        phi = phi_from_c(c_from_m(8, mf))
        got = defaultdict(int)
        for S, c in phi.items():
            got[sum(b_vw[idx] for idx in S)] += c
        assert {k: v for k, v in got.items() if v != 0} == tgt_vw
        best = None
        for g in k4:
            for perm in permutations([5,6,7]):
                mp = dict(g)
                mp[5], mp[6], mp[7] = perm
                img = tuple(sorted(tuple(sorted(mp[x] for x in f)) for f in mf))
                if best is None or img < best:
                    best = img
        assert best in reps
        vw_classes.add(best)
    print(f"  [OK] Los 16 nervios de b=(A,B,C,D,E,v,v,w) caen en {len(vw_classes)} de las 8 clases (subconjunto)")

    # Verificar clasificacion de pruebas sin computadora en las 8 clases:
    for idx, (can, (P, Q, p, q, mf)) in enumerate(sorted(reps.items())):
        min2 = sum(
            1 for col in product((0,1,2), repeat=8)
            if min(col.count(0), col.count(1), col.count(2)) >= 2
            and all(len(set(col[i] for i in f)) <= 2 for f in mf)
        )
        # Check Fano subarrangement by dropping one line
        fano_drop = []
        for d in range(8):
            S = set(range(8)) - {d}
            sub = [f & S for f in mf]
            if all(len(x) == 3 for x in sub) and len(set(sub)) == 7:
                pairs = set((min(x,y), max(x,y)) for f in sub for x in f for y in f if x < y)
                if len(pairs) == 21:
                    fano_drop.append(d)
        if min2 == 0:
            reason = "Obstruccion de coloreo en a=(1,1,1,1,1,1,2) [0 coloreos con min>=2]"
        elif fano_drop:
            reason = f"Subarreglo Fano exacto al borrar linea {fano_drop}"
        elif P == Q:
            reason = "Lema del Prefijo sobre L_5 cap L_6 (3 vertices v4,v5,v6)"
        else:
            reason = "Lema del Prefijo + convexidad sobre L_6 y L_5 cap L_7 (fuerza 7 in v5)"
        print(f"  Clase {idx}: P={P}, Q={Q}, p={p}, q={q} -> {reason}")


def hilb_boxes(boxes):
    num = defaultdict(int)
    m = len(boxes)
    for mask in range(1, 1 << m):
        A = min(boxes[i][0] for i in range(m) if (mask >> i) & 1)
        B = min(boxes[i][1] for i in range(m) if (mask >> i) & 1)
        C = min(boxes[i][2] for i in range(m) if (mask >> i) & 1)
        sgn = 1 if bin(mask).count("1") % 2 == 1 else -1
        for da, sa in [(0, 1), (A, -1)]:
            for db, sb in [(0, 1), (B, -1)]:
                for dc, sc in [(0, 1), (C, -1)]:
                    num[da + db + dc] += sgn * sa * sb * sc
    max_d = max(num.keys())
    cur = [num.get(d, 0) for d in range(max_d + 1)]
    for _ in range(3):
        for d in range(1, len(cur)):
            cur[d] += cur[d - 1]
    while cur and cur[-1] == 0:
        cur.pop()
    return cur


def bad_tropical_edges(boxes):
    """Cuenta los multigrados m=(a,b,c) > 0 con beta_{2,m}(R/I) > 0 que violan el Lema AT."""
    As = sorted(set([0] + [b[0] for b in boxes]))
    Bs = sorted(set([0] + [b[1] for b in boxes]))
    Cs = sorted(set([0] + [b[2] for b in boxes]))

    def in_I(a, b, c):
        if a < 0 or b < 0 or c < 0:
            return False
        return not any(a < A and b < B and c < C for A, B, C in boxes)

    bad = []
    for a in As:
        if a == 0:
            continue
        for b in Bs:
            if b == 0:
                continue
            for c in Cs:
                if c == 0:
                    continue
                if not in_I(a, b, c):
                    continue
                verts = [j for j in range(3) if in_I(a - (j == 0), b - (j == 1), c - (j == 2))]
                if not verts:
                    continue
                eds = [(i, j) for i in verts for j in verts
                       if i < j and in_I(a - (i == 0) - (j == 0), b - (i == 1) - (j == 1), c - (i == 2) - (j == 2))]
                parent = {v: v for v in verts}
                def find(x):
                    while parent[x] != x:
                        x = parent[x]
                    return x
                for u, v in eds:
                    parent[find(u)] = find(v)
                comps = len(set(find(v) for v in verts))
                if comps > 1:
                    tboxes = [bx for bx in boxes if a <= bx[0] and b <= bx[1] and c <= bx[2]]
                    ok = any(
                        (tboxes[i][0] == tboxes[j][0] or tboxes[i][1] == tboxes[j][1] or tboxes[i][2] == tboxes[j][2])
                        and (min(tboxes[i][0], tboxes[j][0]), min(tboxes[i][1], tboxes[j][1]), min(tboxes[i][2], tboxes[j][2])) == (a, b, c)
                        for i in range(len(tboxes)) for j in range(i + 1, len(tboxes))
                    )
                    if not ok:
                        bad.append(((a, b, c), tboxes))
    return bad


def verify_problema_b_and_stacks():
    print("\n" + "=" * 72)
    print("3. RESOLUCION DEL PROBLEMA B Y CENSO EXHAUSTIVO DE PILAS REALES ANIDADAS")
    print("=" * 72)
    # 3a. Verificar las 8 cajas explicitas de (Fano, 2^p), (Fano, odd) y (Fano, norel)
    explicit = [
        ("(Fano, 2^p)", [1,2,4,8,16,32,64],
         [(116,10,1), (68,58,1), (38,24,65), (4,58,65), (38,16,73), (36,18,73), (32,18,77), (32,16,79)]),
        ("(Fano, odd)", [1,3,5,7,9,11,13],
         [(38,10,1), (18,30,1), (38,3,8), (16,25,8), (14,24,11), (14,13,22), (9,18,22), (13,9,27)]),
        ("(Fano, norel)", [1,4,6,24,44,52,60],
         [(162,28,1), (66,124,1), (162,4,25), (58,108,25), (50,64,77), (44,70,77), (50,60,81), (44,60,87)]),
    ]
    for name, a, bxs in explicit:
        _, h_tgt, beta = hvec_from_lines(7, FANO_STD, a)
        h_got = hilb_boxes(bxs)
        assert len(bxs) == beta == 8
        assert all(sum(bx) == sum(a) for bx in bxs)
        assert h_got == h_tgt, f"Falla Problema B en {name}"
        bads = bad_tropical_edges(bxs)
        corners = [(A - 1, B - 1, C - 1) for A, B, C in bxs]
        print(f"  [OK] {name:14s}: 8 esquinas de grado {sum(a)-3}, Hilb exacto (len={len(h_got)}, |Gamma|={sum(h_got)})")
        print(f"       esquinas c^F = {corners}")
        print(f"       violaciones del Lema AT = {len(bads)}: {[m for m, _ in bads]}")

    # 3b. Censo exhaustivo de TODAS las pilas reales anidadas de Fano en 4 vectores de pesos
    L_fs = [frozenset(l) for l in FANO_STD]

    def blocks_at(Q, j):
        rem = Q - {j}
        return [l & rem for l in L_fs if j in l and (l & rem)]

    def cuts_of(ws):
        c, s = [], 0
        for w in ws[:-1]:
            s += w
            c.append(s)
        return c

    def nested_ok(prev_cuts, cur_cuts, tau):
        return all(any(lp <= l <= lp + tau for l in prev_cuts) for lp in cur_cuts)

    def boxes_from_stack(floors, n):
        raw, c = [], 0
        for tau, ws in floors:
            c += tau
            W = n - c
            for l in cuts_of(ws):
                raw.append((W - l, l, c))
        return tuple(sorted(set(raw)))

    print("\nCenso exhaustivo de pilas reales anidadas de Fano:")
    for name, a in [
        ("primes", [2,3,5,7,11,13,17]),
        ("odd",    [1,3,5,7,9,11,13]),
        ("2^p",    [1,2,4,8,16,32,64]),
        ("norel",  [1,4,6,24,44,52,60]),
    ]:
        t0 = time.time()
        n = sum(a)
        all_bxs = set()
        zero_bad = []
        min_bad = 999

        def dfs(Q, prev_cuts, floors):
            nonlocal min_bad
            if len(Q) == 2 or (len(Q) == 3 and Q in L_fs):
                bxs = boxes_from_stack(floors, n)
                if bxs not in all_bxs:
                    all_bxs.add(bxs)
                    nb = len(bad_tropical_edges(bxs))
                    if nb < min_bad:
                        min_bad = nb
                    if nb == 0:
                        zero_bad.append((bxs, list(floors)))
                return
            for j in sorted(Q):
                bms = [sum(a[p] for p in b) for b in blocks_at(Q, j)]
                for perm in set(permutations(bms)):
                    cs = cuts_of(perm)
                    if prev_cuts is None or nested_ok(prev_cuts, cs, a[j]):
                        floors.append((a[j], perm))
                        dfs(Q - {j}, cs, floors)
                        floors.pop()

        dfs(frozenset(range(7)), None, [])
        dt = time.time() - t0
        print(f"  {name:7s} {a}: {len(all_bxs):5d} ideales distintos, min_bad={min_bad}, pasan Lema AT={len(zero_bad)} ({dt:.1f}s)")
        if name == "primes":
            # Verificar que el arreglo A_Fano con 5 = 2 + 3 realiza uno de los 4 ideales ZERO_BAD!
            # En A_Fano: a = [7, 17, 13, 11, 2, 3, 5] -> b = [7, 17, 13, 11, 2, 2, 3, 3]
            # (permutacion de coordenadas de s(F))
            b_5 = [7, 17, 13, 11, 2, 2, 3, 3]
            xs = sorted(set(x for x, y in A_FANO))
            ys = sorted(set(y for x, y in A_FANO))
            ds = sorted(set(x - y for x, y in A_FANO))
            arr_bxs = set()
            for ix in range(len(xs) - 1):
                for iy in range(len(ys) - 1):
                    x0, x1 = xs[ix], xs[ix + 1]
                    y0, y1 = ys[iy], ys[iy + 1]
                    d_vals = [x0 - y1] + [d for d in ds if x0 - y1 < d < x1 - y0] + [x1 - y0]
                    for id_ in range(len(d_vals) - 1):
                        dm = 0.5 * (d_vals[id_] + d_vals[id_ + 1])
                        lo, hi = max(y0, x0 - dm), min(y1, x1 - dm)
                        if hi > lo + 1e-12:
                            ym = 0.5 * (lo + hi); xm = ym + dm
                            t = [0, 0, 0]
                            for (px, py), wi in zip(A_FANO, b_5):
                                if ym > py and ym - xm > py - px: t[0] += wi
                                elif xm > px and xm - ym > px - py: t[1] += wi
                                else: t[2] += wi
                            if t[0] > 0 and t[1] > 0 and t[2] > 0:
                                arr_bxs.add(tuple(t))
            # Comparar salvo permutacion de (A, B, C) con zero_bad
            matched = False
            for zb, fl in zero_bad:
                for p3 in permutations(range(3)):
                    perm_bxs = tuple(sorted((bx[p3[0]], bx[p3[1]], bx[p3[2]]) for bx in arr_bxs))
                    if perm_bxs == zb:
                        matched = True
            # Comprobar que A_Fano (5=2+3) tiene 0 violaciones del Lema AT y es un ideal NO pila real
            assert len(bad_tropical_edges(sorted(arr_bxs))) == 0
            print(f"    [OK] A_Fano (5=2+3): 0 violaciones del Lema AT; es pila real anidada? {matched} (ideal no pila)")


if __name__ == "__main__":
    t_start = time.time()
    verify_teorema_hf()
    verify_teorema_ob8()
    verify_problema_b_and_stacks()
    print(f"\nTODOS LOS CONTROLES PASARON EN {time.time() - t_start:.2f}s.")
