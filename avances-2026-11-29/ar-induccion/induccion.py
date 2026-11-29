# Tarea 3 y 4: construccion inductiva de arreglos fieles en PG.
# Paso libre: L generica. Paso por un eje: L con apice x + T e_beta, x = cruce de L_p y L_q.
# Paso por dos ejes (tarea 4): L por dos cruces x, y (si existe).
import sys, random, itertools, time
from base import *

def blocks_of(apex):
    vert = {}
    for i, j in itertools.combinations(range(len(apex)), 2):
        if not gp(apex[i], apex[j]): return None
        v = inter(apex[i], apex[j]); vert.setdefault(v, set()).update([i, j])
    return vert

def ok_new(apex, cL, expected_lines_with_e):
    """L transversal a todas y N_{A+L} tiene como rectas por e exactamente las esperadas."""
    if any(not gp(cL, c) for c in apex): return False
    A2 = apex + [cL]; vert = blocks_of(A2)
    if vert is None: return False
    e = len(apex)
    got = sorted(tuple(sorted(B - {e})) for B in vert.values() if e in B and len(B) >= 3)
    return got == sorted(tuple(sorted(l)) for l in expected_lines_with_e)

def axes_at(x, c):
    d = [c[t] - x[t] for t in range(3)]
    # x en rho_k(c): c = x + s e_k  => dos componentes iguales, la distinta mayor
    k = [t for t in range(3) if d.count(d[t]) == 1][0]
    return k

def tropical_line_through(x, y):
    """Apices c con x e y en L_c: c = x + s e_j (s>0) con empate en j; y lo mismo cambiando x por y."""
    out = []
    for (u, v) in [(x, y), (y, x)]:
        d = [v[k] - u[k] for k in range(3)]
        for j in range(3):
            o = [k for k in range(3) if k != j]
            s = d[j] - max(d[o[0]], d[o[1]])
            if s > 0 and d[o[0]] != d[o[1]]:
                c = list(u); c[j] += s; out.append(norm(c))
    return [c for c in set(out) if on_line(x, c) and on_line(y, c)]

def run(seed, two=False):
    rnd = random.Random(seed)
    m_target = rnd.randint(5, 8)
    apex = []; lines = []; w = []
    stats = {'reintentos': 0}
    # tres puntos libres
    while len(apex) < 3:
        c = (rnd.randint(-50, 50), rnd.randint(-50, 50), 0)
        if ok_new(apex, c, []): apex.append(c); w.append(rnd.randint(1, 2))
    while len(apex) < m_target:
        m = len(apex)
        L3 = [frozenset(l) for l in lines]
        pairs = [p for p in itertools.combinations(range(m), 2) if not any(set(p) <= l for l in L3)]
        kind = rnd.choice(['libre', 'uno', 'uno'] + (['dos', 'dos'] if two else []))
        exp = []; cands = []
        if kind == 'uno' and pairs:
            p, q = rnd.choice(pairs); exp = [(p, q)]
            x = inter(apex[p], apex[q])
            kp, kq = axes_at(x, apex[p]), axes_at(x, apex[q])
            beta = 3 - kp - kq
            for _ in range(30):
                T = rnd.randint(20, 4000); c = list(x); c[beta] += T; cands.append(norm(c))
        elif kind == 'dos' and len(pairs) >= 2:
            (p, q), (r, s) = rnd.sample(pairs, 2)
            if len({p, q, r, s}) < 4: continue
            exp = [(p, q), (r, s)]
            x = inter(apex[p], apex[q]); y = inter(apex[r], apex[s])
            cands = tropical_line_through(x, y)
        else:
            kind = 'libre'
            cands = [(rnd.randint(-3000, 3000), rnd.randint(-3000, 3000), 0) for _ in range(30)]
        good = None
        for i, c in enumerate(cands):
            if ok_new(apex, c, exp): good = c; break
            stats['reintentos'] += 1
        if good is None:
            stats.setdefault('sin_transversal_' + kind, 0); stats['sin_transversal_' + kind] += 1
            if kind == 'uno':
                # causa: apice o vertice de A en el semieje abierto x - R>0 e_beta
                vs = set(apex) | set(blocks_of(apex).keys())
                def en_semieje(z):
                    d = [x[t] - z[t] for t in range(3)]  # x - z = u e_beta (mod 1,1,1), u > 0
                    o = [t for t in range(3) if t != beta]
                    return d[o[0]] == d[o[1]] and d[beta] - d[o[0]] > 0
                cause = any(en_semieje(norm(z)) for z in vs)
                k2 = 'falla_uno_explicada_por_semieje' if cause else 'falla_uno_sin_explicar'
                stats[k2] = stats.get(k2, 0) + 1
            if kind != 'libre' and stats.get('sin_transversal_' + kind, 0) > 20: break
            continue
        e = len(apex); apex.append(good); w.append(rnd.randint(1, 2))
        for pq in exp: lines.append(tuple(sorted(pq + (e,))))
        stats[kind] = stats.get(kind, 0) + 1
    m = len(apex)
    if sum(w) > 13: w = [1] * m
    vert = blocks_of(apex)
    NA = sorted(tuple(sorted(B)) for B in vert.values() if len(B) >= 3)
    fiel = NA == sorted(lines)
    HA = H_A(apex, w); HN = H_N(m, lines, w)
    return fiel, HA == HN, m, lines, w, stats

if __name__ == '__main__':
    two = len(sys.argv) > 1 and sys.argv[1] == 'dos'
    T0 = time.time(); tot = okf = okh = 0; agg = {}
    for seed in range(200):
        if time.time() - T0 > 100: break
        f, h, m, lines, w, st = run(seed, two)
        tot += 1; okf += f; okh += h
        for k, v in st.items(): agg[k] = agg.get(k, 0) + v
        if not (f and h): print("FALLA", seed, f, h, m, lines, w, st)
    print("modo:", "dos" if two else "uno", "| instancias:", tot, "| N_A = N:", okf, "| H_A = H_N:", okh)
    print("pasos:", agg, "| segundos:", round(time.time() - T0, 1))
