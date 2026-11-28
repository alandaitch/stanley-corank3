"""Pruebas de la revision. Uso: python3 tests.py <real|theory|enum|designs|search> ..."""
import sys
import os
import time
import random
import itertools
sys.dont_write_bytecode = True
from math import comb
from collections import Counter

ST = ("(ruta local) Support/Claude/scratch-workspaces/"
      "b1c6938f-3819-4fb0-84a3-9466e9929ef5/3954006c-81a4-4f2a-9615-addb056755bc/"
      "scratch-2026-11-26-77da6f/stanley")
sys.path.append(ST)
from rev import *


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- espacios reales
def random_stack_rows(n, lines, rng):
    """Pila de la seccion 2 con pesos unitarios: orden de borrado y orden de clases al azar."""
    sets = [set(L) for L in lines]
    Q = set(range(n))
    rows = []
    while not any(Q <= L for L in sets):
        j = rng.choice(sorted(Q))
        cls = [len((L & Q) - {j}) for L in sets if j in L]
        cls = [c for c in cls if c > 0]
        rng.shuffle(cls)
        rows.append(cls)
        Q.remove(j)
    return rows, len(Q)


def check_real(n, lines, brute, tag, S, rng=None, stacks2=0):
    if not is_linear_space(n, lines):
        S["no_es_espacio_lineal"] += 1
        log("NO ES ESPACIO LINEAL", tag)
        return
    sizes = sorted((len(L) for L in lines), reverse=True)
    S["espacios"] += 1
    h_cnt = h_from_f(f_dual_count(n, sizes))
    h10, exact = h_lemma10(n, sizes)
    if not exact or h10 != h_cnt:
        S["FALLA_lema10_vs_conteo"] += 1
        log("LEMA 10 FALLA (conteo)", tag, sizes)
    h_def = h_cnt
    if brute:
        h_def = h_from_f(f_dual_brute(n, lines))
        S["h_por_definicion"] += 1
        if h_def != h10:
            S["FALLA_lema10_vs_definicion"] += 1
            log("LEMA 10 FALLA (definicion)", tag, sizes, h_def, h10)
    K = sizes[0]
    others = sizes[1:]
    big = [s for s in others if s >= 3]
    k = n - K
    if not is_admissible(n, K, big):
        S["FALLA_lema12"] += 1
        log("LEMA 12 FALLA", tag, n, K, big)
    if comb(n, 2) - comb(K, 2) - sum(comb(s, 2) for s in big) != others.count(2):
        S["FALLA_lema12_rectas_de_2"] += 1
    if big:
        mL = [s - 1 for s in others]
        J = max(mL) - 1
        R = [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
        area = sum([k] * K + list(range(k - 1, 0, -1)))
        S["holgura_chequeada"] += 1
        if area - (2 * R[0] + sum(R[1:])) != len(lines) - 1:
            S["FALLA_holgura"] += 1
            log("HOLGURA FALLA", tag)
    if len(lines) < n:
        S["FALLA_de_bruijn_erdos"] += 1
    res = pipeline(n, sizes)
    if res is None:
        S["G_NO_TERMINA_BIEN"] += 1
        log("G NO TERMINA BIEN en espacio real", tag, n, K, big)
    else:
        rows = res["rows"]
        err = check_virtual(n, sizes, K, rows)
        if err:
            S["FALLA_pila_virtual"] += 1
            log("PILA VIRTUAL FALLA", tag, err)
        ideal, pure, hil = check_gamma_set(gamma_set(rows), n) if n <= 24 else check_gamma_np(rows, n)
        if not (ideal and pure and hil == h_def):
            S["FALLA_gamma"] += 1
            log("GAMMA FALLA", tag, ideal, pure)
        else:
            S["gamma_ok_def" if brute else "gamma_ok_conteo"] += 1
        if res["chains"] is not None:
            S["con_cadenas"] += 1
    for _ in range(stacks2):
        rows2, f2 = random_stack_rows(n, lines, rng)
        B = B_counts(n, sizes, f2)
        cnt = Counter(p for w in rows2 for p in w)
        ok = (len(rows2) == n - f2 and all(cnt.get(c, 0) == B[c] for c in range(1, n))
              and all(sum(w) == n - s and len(w) >= 2 for s, w in enumerate(rows2, 1)))
        hil = [0] * (n - 2)
        for s, w in enumerate(rows2, 1):
            for (u, v) in ladder(w):
                hil[u + v + s - 1] += 1
        S["pilas_seccion2"] += 1
        S["pilas_seccion2_f_menor_K"] += f2 < K
        if not ok or hil != h_def:
            S["FALLA_pila_seccion2"] += 1
            log("PILA SECCION 2 FALLA", tag, ok)


def cmd_real(seed):
    from catalog3 import load_catalog, all_lines
    rng = random.Random(seed)
    S = Counter()
    t0 = time.time()
    try:
        from nested_check import hvec_brute, hvec_closed
        from virtual_check import hvec_from_sizes
        autor = True
    except Exception as e:
        log("no pude importar el h-vector del autor:", repr(e))
        autor = False
    for m in range(3, 11):
        cat = load_catalog(m)
        dist = set()
        for idx, big in enumerate(cat):
            lines = [tuple(L) for L in all_lines(m, big)]
            check_real(m, lines, True, ("catalogo", m, idx), S, rng, stacks2=2 if m <= 9 else 1)
            sizes = sorted((len(L) for L in lines), reverse=True)
            dist.add(tuple(sizes))
            if m <= 8:
                S["ingenuo"] += 1
                if f_dual_naive(m, lines) != f_dual_brute(m, lines):
                    S["FALLA_ingenuo"] += 1
            if autor and (m <= 8 or idx % 40 == 0):
                S["cmp_autor_h"] += 1
                hb = hvec_brute(m, lines, [1] * m)
                if not (hb == hvec_closed(m, lines, [1] * m) == hvec_from_sizes(m, sizes) == h_lemma10(m, sizes)[0]):
                    S["FALLA_cmp_autor_h"] += 1
        log("catalogo m=%d: %d matroides, %d distribuciones | %.0fs" % (m, len(cat), len(dist), time.time() - t0))
    log("CATALOGO", dict(S))
    S2 = Counter()
    planes = {}
    for q, p in ((2, 2), (3, 3), (4, 2), (5, 5), (7, 7), (8, 2), (9, 3)):
        v, lines = pg2_cyclic(q, p)
        planes[q] = (v, lines)
        check_real(v, lines, v <= 21, ("PG", q), S2, rng, stacks2=1)
        n2, l2 = ag2_from_pg(v, lines)
        check_real(n2, l2, n2 <= 25, ("AG", q), S2, rng, stacks2=1)
        log("planos de orden", q, "| %.0fs" % (time.time() - t0))
    log("PLANOS", dict(S2))
    S3 = Counter()
    for i in range(400):
        n = rng.randint(5, 15)
        lines = random_space(n, rng, rng.randint(1, 60), rng.choice([3, 4, 5, 6, 8]))
        check_real(n, lines, True, ("azar", i), S3, rng, stacks2=1)
    for i in range(300):
        n = rng.randint(16, 40)
        lines = random_space(n, rng, rng.randint(3, 200), rng.choice([3, 4, 5, 6, 8, 10]))
        check_real(n, lines, False, ("azar grande", i), S3, rng, stacks2=0)
    log("AZAR", dict(S3), "| %.0fs" % (time.time() - t0))
    S4 = Counter()
    for i in range(900):
        q = rng.choice(list(planes))
        v, L = planes[q]
        if i % 3 == 0:
            size = rng.randint(min(v - 1, q + 3), min(v - 1, 16))
        else:
            size = rng.randint(min(v - 1, q + 3), v - 1)
        n2, l2 = restrict(v, L, rng.sample(range(v), size))
        if max(len(x) for x in l2) > n2 - 1:
            continue
        check_real(n2, l2, n2 <= 16, ("perforado", q, i), S4, rng, stacks2=1 if n2 <= 30 else 0)
    log("PLANOS PERFORADOS", dict(S4), "| %.0fs" % (time.time() - t0))


# ---------------------------------------------------------------- teoria por enumeracion
def dists(n):
    from catalog3 import load_catalog, all_lines
    real = {}
    for big in load_catalog(n):
        lines = [tuple(L) for L in all_lines(n, big)]
        sz = tuple(sorted((len(L) for L in lines), reverse=True))
        if sz not in real:
            real[sz] = lines
    virt = set()
    for K in range(3, n):
        for big in admissible(n, K):
            two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
            sz = tuple([K] + list(big) + [2] * two)
            if sz not in real:
                virt.add(sz)
    return real, sorted(virt)


def cmd_theory(n8, n9, nc9, cap, seed):
    rng = random.Random(seed)
    S = Counter()
    t0 = time.time()
    # Lema 1, Lema 4 (peso 1) y Lema 11 por fuerza bruta
    for W in range(2, 11):
        comps = all_compositions(W)
        for w in comps:
            E = ladder(w)
            d = len(w)
            gf = [0] * (W + 1)
            for (u, v) in E:
                gf[u + v] += 1
            num = [0] * (W + 1)
            num[0] += 1
            for x in w:
                num[W - x] -= 1
            num[W] += d - 1
            q = []
            rem = num[:]
            for dd in range(W - 1):
                c = rem[dd]
                q.append(c)
                rem[dd] -= c
                rem[dd + 1] += 2 * c
                rem[dd + 2] -= c
            ok = all(x == 0 for x in rem) and q == gf[:W - 1] and all(x == 0 for x in gf[W - 1:])
            ok = ok and all((not u or (u - 1, v) in E) and (not v or (u, v - 1) in E) for (u, v) in E)
            ok = ok and all(u + v == W - 2 for (u, v) in E if (u + 1, v) not in E and (u, v + 1) not in E)
            S["lema1_composiciones"] += 1
            S["FALLA_lema1"] += not ok
            c1 = set(cuts(w))
            for mask in range(1, 1 << d):
                Es = {i for i in range(d) if mask >> i & 1}
                w2 = lemma11(list(w), Es)
                ok = sum(w2) == W - 1 and all(x >= 1 for x in w2) and all(l in c1 or l + 1 in c1 for l in cuts(w2))
                if len(w2) >= 2:
                    ok = ok and ladder(w2) <= E
                S["lema11_casos"] += 1
                S["FALLA_lema11"] += not ok
        if 3 <= W <= 9:
            comps2 = all_compositions(W - 1)
            for w in comps:
                E = ladder(w)
                c1 = set(cuts(w))
                for w2 in comps2:
                    S["lema4_pares"] += 1
                    S["FALLA_lema4"] += (ladder(w2) <= E) != all(l in c1 or l + 1 in c1 for l in cuts(w2))
    log("LEMAS 1, 4, 11", dict(S), "| %.0fs" % (time.time() - t0))

    # Teorema 8: todas las pilas virtuales
    S = Counter()
    for n in range(4, n8 + 1):
        real, virt = dists(n)
        for sz, lines in list(real.items()) + [(s, None) for s in virt]:
            h = h_from_f(f_dual_brute(n, lines)) if lines else h_lemma10(n, list(sz))[0]
            for f in range(2, sz[0] + 1):
                cnt = 0
                for rows in enum_virtual(n, list(sz), f, cap, rng):
                    cnt += 1
                    err = check_virtual(n, list(sz), f, rows)
                    ideal, pure, hil = check_gamma_set(gamma_set(rows), n)
                    S["T8_pilas"] += 1
                    S["T8_pilas_f2"] += f == 2
                    S["T8_pilas_f_n-1"] += f == n - 1
                    S["T8_pilas_f_menor_K"] += f < sz[0]
                    S["T8_pilas_reales" if lines else "T8_pilas_no_reales"] += 1
                    if err or not (ideal and pure and hil == h):
                        S["FALLA_T8"] += 1
                        log("T8 FALLA", n, sz, f, rows, err, ideal, pure, hil, h)
                S["T8_casos(n,tamanos,f)"] += 1
                S["T8_casos_sin_pila"] += cnt == 0
                S["T8_casos_en_tope"] += cnt >= cap
        log("T8 n=%d" % n, dict(S), "| %.0fs" % (time.time() - t0))

    # Teorema 9: todos los arreglos M con (a)-(e), para toda recta L0
    S = Counter()
    for n in range(4, n9 + 1):
        real, virt = dists(n)
        for sz, lines in list(real.items()) + [(s, None) for s in virt]:
            h = h_from_f(f_dual_brute(n, lines)) if lines else h_lemma10(n, list(sz))[0]
            for Kp in sorted(set(sz)):
                others = list(sz)
                others.remove(Kp)
                cnt = 0
                for M in enum_M(n, Kp, others, cap):
                    cnt += 1
                    S["T9_arreglos"] += 1
                    S["T9_arreglos_L0_no_mayor"] += Kp < sz[0]
                    S["T9_arreglos_reales" if lines else "T9_arreglos_no_reales"] += 1
                    assert not check_abcde(n, Kp, others, M)
                    for pick in ("first", "last", "random"):
                        try:
                            rows = rows_from_M(n, M, pick, rng)
                        except AssertionError as e:
                            S["FALLA_T9_construccion"] += 1
                            log("T9 CONSTRUCCION FALLA", n, sz, Kp, M, e)
                            continue
                        err = check_virtual(n, list(sz), Kp, rows)
                        ideal, pure, hil = check_gamma_set(gamma_set(rows), n)
                        if err or not (ideal and pure and hil == h):
                            S["FALLA_T9"] += 1
                            log("T9 FALLA", n, sz, Kp, M, rows, err)
                S["T9_casos(n,tamanos,L0)"] += 1
                S["T9_casos_sin_arreglo"] += cnt == 0
                S["T9_casos_en_tope"] += cnt >= cap
                if n <= min(n9, 8):
                    for rel in ("b", "d", "e"):
                        for M in enum_M(n, Kp, others, 4 * cap, relax=(rel,)):
                            if check_abcde(n, Kp, others, M) != [rel]:
                                continue
                            S["sin_(%s)_arreglos" % rel] += 1
                            try:
                                rows = rows_from_M(n, M)
                                err = check_virtual(n, list(sz), Kp, rows)
                            except AssertionError as e:
                                err = "construccion: %s" % e
                            S["sin_(%s)_la_pila_falla" % rel] += bool(err)
        log("T9 n=%d" % n, dict(S), "| %.0fs" % (time.time() - t0))

    # Corolario 9: todos los sistemas de cadenas con (E1)-(E3), y los dos ejemplos
    S = Counter()
    for n in range(5, 15):
        for K in range(3, n):
            for big in admissible(n, K):
                if not big:
                    continue
                k = n - K
                two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
                sizes = [K] + list(big) + [2] * two
                others = sizes[1:]
                mL = [s - 1 for s in others]
                J = max(mL) - 1
                h = h_lemma10(n, sizes)[0]
                systems = []
                R = [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
                ex1 = [list(R)]
                bad1 = check_E(n, K, mL, ex1)
                S["ej1_condicion_vale"] += R[0] <= k
                if (R[0] <= k) != (not bad1):
                    S["ej1_condicion_no_equivale"] += 1
                    if R[0] <= k:
                        S["FALLA_ej1"] += 1
                        log("EJEMPLO 1 FALLA", n, K, big, bad1)
                if not bad1:
                    systems.append(("ej1", ex1))
                ex2 = [list(range(m - 2, 0, -1)) for m in big]
                bad2 = check_E(n, K, mL, ex2)
                cond2 = sum(m - 1 for m in big) <= n - 1
                S["ej2_condicion_vale"] += cond2
                if cond2 != (not bad2):
                    S["ej2_condicion_no_equivale"] += 1
                    if cond2:
                        S["FALLA_ej2"] += 1
                        log("EJEMPLO 2 FALLA", n, K, big, bad2)
                if not bad2:
                    systems.append(("ej2", ex2))
                if n <= nc9:
                    cnt = 0
                    for chains in enum_chain_systems(n, K, list(big), cap):
                        cnt += 1
                        systems.append(("enum", chains))
                    S["C9_casos"] += 1
                    S["C9_casos_sin_sistema"] += cnt == 0
                    S["C9_casos_en_tope"] += cnt >= cap
                for kind, chains in systems:
                    S["C9_sistemas_%s" % kind] += 1
                    e = check_E(n, K, mL, chains)
                    assert not e, (e, chains)
                    M = M_from_chains(k, chains, J)
                    a = check_abcde(n, K, others, M)
                    if a:
                        S["FALLA_C9_abcde"] += 1
                        log("C9 FALLA (a)-(e)", n, K, big, chains, a)
                        continue
                    try:
                        rows = rows_from_M(n, M)
                    except AssertionError as ex:
                        S["FALLA_C9_construccion"] += 1
                        log("C9 CONSTRUCCION FALLA", n, K, big, chains, ex)
                        continue
                    err = check_virtual(n, sizes, K, rows)
                    ideal, pure, hil = check_gamma_np(rows, n)
                    if err or not (ideal and pure and hil == h):
                        S["FALLA_C9_pila"] += 1
                        log("C9 PILA FALLA", n, K, big, chains, err)
        log("C9 n=%d" % n, dict(S), "| %.0fs" % (time.time() - t0))


# ---------------------------------------------------------------- multiconjuntos admisibles
def cmd_enum(nmin, nmax):
    from virtual_greedy import greedy, array_from_chains
    from virtual_c import rows_from_chains
    from virtual_enum import candidates
    for n in range(nmin, nmax + 1):
        t0 = time.time()
        S = Counter()
        for K in range(3, n):
            mine = list(admissible(n, K))
            if n <= 17:
                theirs = [tuple(b) for b in candidates(n, K)]
                if not (len(theirs) == len(mine) and set(theirs) == set(mine)):
                    S["FALLA_enumeracion_distinta"] += 1
            if n <= 9:
                # enumeracion por definicion: todas las listas decrecientes de largo acotado
                top = (comb(n, 2) - comb(K, 2)) // 3
                brute = set()
                for ln in range(0, top + 1):
                    for b in itertools.combinations_with_replacement(range(K, 2, -1), ln):
                        if is_admissible(n, K, b):
                            brute.add(tuple(b))
                if brute != set(mine):
                    S["FALLA_enumeracion_vs_definicion"] += 1
            k = n - K
            area = comb(n, 2) - comb(K, 2)
            for big in mine:
                S["admisibles"] += 1
                two = area - sum(comb(m, 2) for m in big)
                assert two >= 0
                sizes = [K] + list(big) + [2] * two
                res = pipeline(n, sizes)
                if not big:
                    S["vacios"] += 1
                else:
                    theirs_ch = greedy(K, k, list(big))
                    if res is None:
                        S["G_NO_TERMINA_BIEN"] += 1
                        log("G NO TERMINA BIEN", n, K, big)
                        if theirs_ch is not None:
                            S["DIFIERE_DEL_AUTOR"] += 1
                        continue
                    if theirs_ch != res["chains"]:
                        S["DIFIERE_DEL_AUTOR"] += 1
                        log("DIFIERE DEL AUTOR", n, K, big, res["chains"], theirs_ch)
                    else:
                        S["igual_al_autor"] += 1
                    st = res["stats"]
                    S["con_fila_salteada"] += st["skipped"] > 0
                    S["con_tope_p-1"] += st["capped"] > 0
                    Ma = array_from_chains(K, k, theirs_ch, max(big) - 2)
                    if Ma != res["M"] or rows_from_chains(n, Ma) != rows_from_M(n, res["M"], "last"):
                        S["FILAS_DISTINTAS_DEL_AUTOR"] += 1
                rows = res["rows"]
                err = check_virtual(n, sizes, K, rows)
                if err:
                    S["FALLA_pila_virtual"] += 1
                    log("PILA VIRTUAL FALLA", n, K, big, err)
                h, exact = h_lemma10(n, sizes)
                ideal, pure, hil = check_gamma_np(rows, n)
                if n <= 13 and (ideal, pure, hil) != check_gamma_set(gamma_set(rows), n):
                    S["FALLA_numpy_vs_conjuntos"] += 1
                if not (exact and ideal and pure and hil == h):
                    S["FALLA_gamma"] += 1
                    log("GAMMA FALLA", n, K, big, exact, ideal, pure)
                else:
                    S["gamma_ok"] += 1
        log("n = %d |" % n, dict(S), "| %.0fs" % (time.time() - t0))


# ---------------------------------------------------------------- disenos y planos
def design_params(vmax):
    out = []
    m = 3
    while m * m - m + 1 <= vmax:
        for v in range(m * m - m + 1, vmax + 1):
            if (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0:
                out.append((v, m))
        m += 1
    return out


def labels_only(n, K, big):
    """Algoritmo G y chequeo directo de (E1)-(E3). Devuelve True si termina bien."""
    mL = [m - 1 for m in big]
    chains, ok = algG(K, n - K, mL)
    if not ok:
        return False
    e = check_E(n, K, mL, chains)
    assert not e, (e, n, K)
    return True


def cmd_designs(vfull, vlab, qmax):
    from virtual_greedy import greedy
    t0 = time.time()
    P = design_params(200)
    bym = Counter(m for v, m in P)
    log("juegos de parametros 2-(v,m,1) con v <= 200:", len(P), "| por m:", sorted(bym.items()))
    log("  con m <= 13:", sum(c for m, c in bym.items() if m <= 13), "| con m <= 14:", sum(c for m, c in bym.items() if m <= 14))
    S = Counter()
    for v, m in design_params(vfull):
        b = v * (v - 1) // (m * (m - 1))
        sizes = [m] * b
        res = pipeline(v, sizes)
        S["disenos_completos"] += 1
        if res is None:
            S["G_NO_TERMINA_BIEN"] += 1
            log("G NO TERMINA BIEN: diseno", v, m)
            continue
        if greedy(m, v - m, [m] * (b - 1)) != res["chains"]:
            S["DIFIERE_DEL_AUTOR"] += 1
        err = check_virtual(v, sizes, m, res["rows"])
        h, exact = h_lemma10(v, sizes)
        hc = h_from_f(f_dual_count(v, sizes))
        ideal, pure, hil = check_gamma_np(res["rows"], v)
        if err or not (exact and ideal and pure and hil == h == hc):
            S["FALLA_diseno"] += 1
            log("DISENO FALLA", v, m, err, ideal, pure)
        if S["disenos_completos"] % 20 == 0:
            log("  ...", dict(S), "| %.0fs" % (time.time() - t0))
    log("DISENOS con verificacion completa, v <= %d:" % vfull, dict(S), "| %.0fs" % (time.time() - t0))
    S = Counter()
    for v, m in design_params(vlab):
        b = v * (v - 1) // (m * (m - 1))
        S["disenos_etiquetas"] += 1
        if not labels_only(v, m, [m] * (b - 1)):
            S["G_NO_TERMINA_BIEN"] += 1
            log("G NO TERMINA BIEN: diseno", v, m)
    log("DISENOS con chequeo de (E1)-(E3), v <= %d:" % vlab, dict(S), "| %.0fs" % (time.time() - t0))
    S = Counter()
    for q in range(2, qmax + 1):
        v = q * q + q + 1
        for name, n, K, big in (("proyectivo", v, q + 1, [q + 1] * (v - 1)), ("afin", q * q, q, [q] * (q * q + q - 1))):
            if K < 3:
                continue
            S["planos_etiquetas"] += 1
            if not labels_only(n, K, big):
                S["G_NO_TERMINA_BIEN"] += 1
                log("G NO TERMINA BIEN: plano", name, q)
    log("PLANOS (parametros) de orden 2..%d con chequeo de (E1)-(E3):" % qmax, dict(S), "| %.0fs" % (time.time() - t0))


# ---------------------------------------------------------------- busqueda de fallas del Algoritmo G
def diag(b):
    return sum(max(0, x - i) for i, x in enumerate(sorted(b, reverse=True), start=1))


def rand_admissible(n, K, rng):
    k = n - K
    left = comb(n, 2) - comb(K, 2)
    mode = rng.choice(["unif", "grande", "chico", "dos", "uno"])
    pool = list(range(3, K + 1))
    if mode == "dos":
        pool = rng.sample(pool, min(2, len(pool)))
    if mode == "uno":
        pool = [rng.choice(pool)]
    fill = rng.choice([0.3, 0.7, 1.0, 1.0])
    big = []
    for _ in range(rng.choice([20, 80, 400])):
        if mode == "grande":
            m = max(rng.choice(pool), rng.choice(pool))
        elif mode == "chico":
            m = min(rng.choice(pool), rng.choice(pool))
        else:
            m = rng.choice(pool)
        if comb(m, 2) > left or rng.random() > fill:
            continue
        cand = big + [m]
        if diag(cand) <= k:
            big = cand
            left -= comb(m, 2)
    return sorted(big, reverse=True)


def cmd_search(seed, trials, nmax):
    from virtual_greedy import greedy
    rng = random.Random(seed)
    t0 = time.time()
    S = Counter()
    fails = []
    # 1. multiconjuntos admisibles al azar
    for _ in range(trials):
        K = rng.randint(3, min(16, nmax - 2))
        k = rng.randint(2, nmax - K)
        n = K + k
        big = rand_admissible(n, K, rng)
        if not big:
            continue
        assert is_admissible(n, K, big)
        S["azar_admisibles"] += 1
        S["azar_n>22"] += n > 22
        ok = labels_only(n, K, big)
        if (greedy(K, k, list(big)) is not None) != ok:
            S["DIFIERE_DEL_AUTOR"] += 1
        if not ok:
            S["azar_G_NO_TERMINA_BIEN"] += 1
            fails.append((n, K, big))
            if len(fails) <= 15:
                log("G NO TERMINA BIEN (admisible al azar):", n, K, big)
    log("AZAR", dict(S), "| %.0fs" % (time.time() - t0))
    # 2. familias de dos tamanos, cerca del maximo
    S = Counter()
    for n in range(23, min(nmax, 46) + 1):
        for K in range(3, min(n - 2, 13) + 1):
            k = n - K
            area = comb(n, 2) - comb(K, 2)
            for A in range(3, K + 1):
                for Bs in range(3, A + 1):
                    x = 0
                    while True:
                        base = [A] * x
                        if sum(comb(m, 2) for m in base) > area or diag(base) > k:
                            break
                        ymax = 0
                        if Bs < A:
                            while is_admissible(n, K, base + [Bs] * (ymax + 1)):
                                ymax += 1
                        for y in sorted(set([ymax, max(0, ymax - 1), max(0, ymax - 2), ymax // 2])) if Bs < A else [0]:
                            big = base + [Bs] * y
                            if not big:
                                continue
                            S["dos_tamanos"] += 1
                            if not labels_only(n, K, big):
                                S["dos_tamanos_G_NO_TERMINA_BIEN"] += 1
                                fails.append((n, K, big))
                                if S["dos_tamanos_G_NO_TERMINA_BIEN"] <= 15:
                                    log("G NO TERMINA BIEN (dos tamanos):", n, K, "A=%d x=%d B=%d y=%d" % (A, x, Bs, y))
                        x += 1
        log("  dos tamanos, n =", n, dict(S), "| %.0fs" % (time.time() - t0))
    # 3. espacios reales: planos perforados
    S = Counter()
    planes = [pg2_cyclic(q, p) for q, p in ((3, 3), (4, 2), (5, 5), (7, 7), (8, 2), (9, 3), (11, 11))]
    for i in range(trials // 4):
        v, L = rng.choice(planes)
        if i % 2:
            size = rng.randint(6, v - 1)
        else:
            size = v - rng.randint(1, 12)
        n2, l2 = restrict(v, L, rng.sample(range(v), size))
        sizes = sorted((len(x) for x in l2), reverse=True)
        if sizes[0] > n2 - 1 or sizes[1] <= 2:
            continue
        S["perforados_reales"] += 1
        S["perforados_n>22"] += n2 > 22
        if not labels_only(n2, sizes[0], [s for s in sizes[1:] if s >= 3]):
            S["perforados_G_NO_TERMINA_BIEN"] += 1
            log("G NO TERMINA BIEN (ESPACIO REAL, plano perforado):", n2, sizes[:20])
    log("PERFORADOS", dict(S), "| %.0fs" % (time.time() - t0))
    log("fallas totales:", len(fails))


if __name__ == "__main__":
    cmd = sys.argv[1]
    a = [int(x) for x in sys.argv[2:]]
    if cmd == "real":
        cmd_real(*a)
    elif cmd == "theory":
        cmd_theory(*a)
    elif cmd == "enum":
        cmd_enum(*a)
    elif cmd == "designs":
        cmd_designs(*a)
    elif cmd == "search":
        cmd_search(*a)
