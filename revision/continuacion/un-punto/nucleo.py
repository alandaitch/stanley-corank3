"""Biblioteca propia de la revisión. Escrita sin copiar código del material.

Contiene:
- geometrías reales en PG(2,q) y sus rectas;
- vector h del dual por definición (conteo de soportes generadores);
- verificador de ideales de orden (cierre, pureza, función de Hilbert);
- D'' (D' con poda) sobre presupuestos firmados, según el informe;
- conversión de cadenas en escaleras anidadas (informe, sección 4);
- pegado (15) con el ideal de Q;
- criterio de sombras (palabra por diagonales) y marcas de MARCAS.md.
"""
from itertools import combinations, product
from math import comb
from bisect import bisect_left, insort
import random

# ---------------------------------------------------------------- geometría

def pg_points(q):
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    return pts

def collinear(a, b, c, q):
    d = (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
         + a[2]*(b[0]*c[1]-b[1]*c[0]))
    return d % q == 0

def lines_of(points, q):
    """Rectas (>=2 puntos) del subconjunto, como frozensets de índices."""
    n = len(points)
    seen = set(); lines = []
    for i in range(n):
        for j in range(i+1, n):
            if (i, j) in seen:
                continue
            L = [i, j] + [k for k in range(n) if k != i and k != j
                          and collinear(points[i], points[j], points[k], q)]
            L = sorted(L)
            for a_, b_ in combinations(L, 2):
                seen.add((a_, b_))
            lines.append(frozenset(L))
    return lines

def check_linear_space(npts, lines):
    pairs = set()
    for L in lines:
        for pr in combinations(sorted(L), 2):
            assert pr not in pairs
            pairs.add(pr)
    assert len(pairs) == comb(npts, 2)
    assert len(lines) >= 2  # rango tres

# ---------------------------------------------------------------- vector h

def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i+j] += x*y
    return r

def binom_poly(m):
    return [comb(m, i) for i in range(m+1)]

def hvector_dual(npts, lines, w):
    """Vector h de M=N*, por definición.

    f_i(M) = #independientes de M de tamaño i = #generadores de N de tamaño n-i.
    Un conjunto de elementos de N genera si su soporte no cabe en una recta.
    Contamos los no generadores por soporte: vacío, un punto, o soporte de
    al menos dos puntos dentro de una recta (única).
    """
    n = sum(w)
    total = binom_poly(n)
    nongen = [0]*(n+1)
    nongen[0] += 1
    for p in range(npts):
        b = binom_poly(w[p]); b[0] -= 1
        for i, x in enumerate(b):
            nongen[i] += x
    for L in lines:
        # soportes con >=2 puntos dentro de L: prod (1+t)^{w}-1 ... restar soportes de tamaño <=1
        P = [1]
        for p in L:
            P = polymul(P, binom_poly(w[p]))
        P[0] -= 1
        for p in L:
            b = binom_poly(w[p]); b[0] -= 1
            for i, x in enumerate(b):
                P[i] -= x
        for i, x in enumerate(P):
            nongen[i] += x
    span = [total[i]-nongen[i] for i in range(n+1)]
    r = n-3
    f = [span[n-i] for i in range(r+1)]
    h = [sum((-1)**(k-i)*comb(r-i, k-i)*f[i] for i in range(k+1)) for k in range(r+1)]
    return h

def hvector_bruto(points, q, w):
    """Control por fuerza bruta sobre elementos etiquetados (sólo casos chicos)."""
    elems = [p for p in range(len(points)) for _ in range(w[p])]
    n = len(elems)
    r = n-3
    f = [0]*(r+1)
    for i in range(r+1):
        for comp in combinations(range(n), i):
            rest = set(range(n)) - set(comp)
            supp = sorted(set(elems[e] for e in rest))
            ok = False
            if len(supp) >= 3:
                a = points[supp[0]]
                for b_, c_ in combinations(supp[1:], 2):
                    if not collinear(a, points[b_], points[c_], q):
                        ok = True; break
                if not ok:
                    # soporte quizá colineal con a; pruebo todos los tríos
                    for x, y, z in combinations(supp, 3):
                        if not collinear(points[x], points[y], points[z], q):
                            ok = True; break
            if ok:
                f[i] += 1
    return [sum((-1)**(k-i)*comb(r-i, k-i)*f[i] for i in range(k+1)) for k in range(r+1)]

# ---------------------------------------------------------------- verificador

def verify_ideal(monos, h):
    """Devuelve (ok, motivo)."""
    S = set(monos)
    if len(S) != len(monos):
        return False, 'monomios repetidos'
    d = len(h)-1
    cnt = [0]*(d+1)
    for m in S:
        if min(m) < 0:
            return False, 'exponente negativo'
        s = sum(m)
        if s > d:
            return False, 'grado excesivo %s' % (m,)
        cnt[s] += 1
        for i in range(3):
            if m[i] > 0:
                t = list(m); t[i] -= 1
                if tuple(t) not in S:
                    return False, 'no cerrado por divisores %s' % (m,)
    for m in S:
        if sum(m) < d:
            if all(tuple(m[j]+(j == i) for j in range(3)) not in S for i in range(3)):
                return False, 'maximal de grado %d < %d' % (sum(m), d)
    if cnt != list(h):
        return False, 'función de Hilbert distinta'
    return True, 'ok'

# ---------------------------------------------------------------- D'' firmado

def signed_data(npts, lines, w):
    n = sum(w)
    wl = [(sum(w[p] for p in L), L) for L in lines]
    wl.sort(key=lambda t: -t[0])
    K = wl[0][0]
    k = n-K
    sec = [x for x, _ in wl[1:]]
    J = sec[0]-2 if sec else 0
    d = [0]*npts
    for L in lines:
        for p in L:
            d[p] += 1
    beta = {}
    for j in range(1, J+1):
        beta[j] = sum(1 for x in sec if x >= j+2) - sum(d[p]-1 for p in range(npts) if w[p] >= j+2)
    R = [sum(beta[j] for j in range(i, J+1)) for i in range(1, J+1)]
    bprime = len(sec) - sum(d[p]-1 for p in range(npts) if w[p] >= 2)
    return dict(n=n, K=K, k=k, J=J, beta=beta, R=R, bprime=bprime, sec=sec)

class Falla(Exception):
    pass

VIDA = []  # registro de violaciones de la vida (necesidades positivas no estrictas)

def dprime(K, k, R, poda=True, rows0=None):
    """D' comprimido (informe, sección 2), con poda D'' opcional.

    Devuelve lista de cadenas (lista de etiquetas por nivel 1..).
    Lanza Falla si falta una fila o una etiqueta no cabe."""
    if any(x < 0 for x in R):
        raise Falla('necesidad negativa')
    rows = sorted([k]*K + list(range(1, k))) if rows0 is None else sorted(rows0)
    nu = list(R)
    chains = []
    ronda = 0
    while any(nu):
        if poda:
            while nu and nu[-1] == 0:
                nu.pop()
        p = len(nu)
        pos = [x for x in nu if x > 0]
        if any(x <= y for x, y in zip(nu, nu[1:]) if y > 0 and not (ronda == 0 and x == y == k)):
            VIDA.append((ronda, list(nu)))
            raise Falla('vida violada en ronda %d' % ronda)
        ronda += 1
        if len(rows) < p+1:
            raise Falla('falta f_p')
        f = rows[::-1]  # decreciente
        fp = f[p]
        u = [min(k, fp+p-i) for i in range(p+1)]
        q = 0
        while q < p and nu[q] >= u[q+1]:
            q += 1
        chain = []
        for i in range(q):
            chain.append(u[i+1]); nu[i] -= u[i+1]
        if q > 0:
            for i in range(q+1):
                rows.remove(f[i])
        for i in range(q, p):
            v = nu[i]
            if v > 0:
                for _ in range(2 if i == 0 else 1):
                    j = bisect_left(rows, v)
                    if j == len(rows):
                        raise Falla('salida sin fila')
                    rows.pop(j)
                chain.append(v)
            else:
                # una necesidad nula en medio de la salida corta la cadena
                pass
            nu[i] = 0
        if q == 0 and not chain:
            raise Falla('ronda vacía')
        chains.append(chain)
        nu = nu[:q]
    # controles de la proposición 4
    for c in chains:
        for x, y in zip(c, c[1:]):
            if not (x > y or x == y == k):
                raise Falla('cadena no decreciente %s' % c)
    for i, r in enumerate(R):
        if sum(c[i] for c in chains if len(c) > i) != r:
            raise Falla('suma de nivel')
    return chains

def chains_to_ideal(n, k, chains):
    """Sección 4 del informe: composiciones anidadas y unión de escaleras."""
    parts = [(t, len(c)+1) for t, c in enumerate(chains) if c and c[0] >= 1]
    # tamaño al piso 1: 1 + #etiquetas >= 1
    parts = [(t, 1+sum(1 for x in chains[t] if x >= 1)) for t, _ in parts]
    W1 = n-1
    tot = sum(s for _, s in parts)
    if tot > W1:
        raise Falla('ladrillos exceden el piso')
    parts += [(None, 1)]*(W1-tot)
    monos = []
    for s in range(1, k+1):
        Ws = n-s
        assert sum(x for _, x in parts) == Ws
        if len(parts) < 2:
            raise Falla('composición de una parte')
        cuts = []
        acc = 0
        for _, x in parts[:-1]:
            acc += x; cuts.append(acc)
        cells = set()
        for l in cuts:
            for x in range(Ws-l):
                for y in range(l):
                    cells.add((x, y))
        monos.extend((x, y, s-1) for x, y in cells)
        if s == k:
            break
        aff = [j for j, (t, x) in enumerate(parts) if t is not None and s in chains[t] and x > 1]
        # una etiqueta igual a s hace perder una unidad al pasar a s+1
        aff = [j for j, (t, x) in enumerate(parts)
               if t is not None and sum(1 for y in chains[t] if y >= s) != sum(1 for y in chains[t] if y >= s+1)]
        if not aff:
            j = next((j for j, (t, x) in enumerate(parts) if x == 1), None)
            if j is None:
                raise Falla('sin unidad suelta')
            parts.pop(j)
        else:
            for j in reversed(aff):
                t, x = parts[j]
                parts[j] = (t if x-1 > 1 else None, x-1)
                if j != aff[-1]:
                    parts.insert(j+1, (None, 1))
    return monos

def staircase(groups):
    W = sum(groups)
    cuts = []
    acc = 0
    for g in groups[:-1]:
        acc += g; cuts.append(acc)
    E = set()
    for l in cuts:
        for x in range(W-l):
            for y in range(l):
                E.add((x, y))
    return E

# ---------------------------------------------------------------- estructura apuntada

def pointed(npts, lines, p):
    rays = [L - {p} for L in lines if p in L]
    ext = [L for L in lines if p not in L]
    return rays, ext

def remove_point(npts, lines, p):
    """Q = N - p con índices renumerados."""
    idx = [x for x in range(npts) if x != p]
    pos = {x: i for i, x in enumerate(idx)}
    newl = set()
    for L in lines:
        M = frozenset(pos[x] for x in L if x != p)
        if len(M) >= 2:
            newl.add(M)
    newl = list(newl)
    # completar pares que quedaron sueltos (rayos de 2 puntos generan una recta de 2 en Q)
    return len(idx), newl, pos

def is_rank2(npts, lines):
    return any(len(L) == npts for L in lines)

def ideal_unit(npts, lines):
    """Ideal de D' para un espacio simple con pesos unitarios (teorema A)."""
    w = [1]*npts
    sd = signed_data(npts, lines, w)
    if sd['J'] == 0:
        chains = []
    else:
        chains = dprime(sd['K'], sd['k'], sd['R'], poda=False)
    return chains_to_ideal(sd['n'], sd['k'], chains)

PERMS = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]

def glue(E, IQ, a):
    """(15): E x [0,a) U (IQ + (0,0,a)), probando permutaciones de ejes de IQ."""
    for pm in PERMS:
        I2 = [(m[pm[0]], m[pm[1]], m[pm[2]]) for m in IQ]
        sec = {(x, y) for x, y, z in I2 if z == 0}
        if sec <= E:
            return [(x, y, z) for (x, y) in E for z in range(a)] + [(x, y, z+a) for x, y, z in I2]
    return None

# ---------------------------------------------------------------- sombras

def depth_counts(groups):
    W = sum(groups)
    D = W-2
    return [(W-1-j) - sum(max(0, g-1-j) for g in groups) for j in range(D+1)]

def find_word(groups, F, maxstates=20000):
    """Busca palabra c_0..c_D (c_0=0, c_i in {0,c_{i-1}+1}) con capacidades >= F_j.

    Programación dinámica con frente de Pareto truncado. F: dict j->demanda."""
    f = depth_counts(groups)
    D = len(f)-1
    Jm = max([j for j in F if F[j] > 0], default=0)
    if Jm == 0:
        return [0]*(D+1)
    need = tuple(F.get(j, 0) for j in range(1, Jm+1))
    # estado: (label, capvector) -> palabra
    frontier = {(0, tuple([0]*Jm)): [0]}
    for i in range(1, D+1):
        new = {}
        for (lab, cap), word in frontier.items():
            for nl in (0, lab+1):
                c = list(cap)
                if 1 <= nl <= Jm:
                    c[nl-1] = min(need[nl-1], c[nl-1]+f[i])
                key = (min(nl, Jm+1), tuple(c))
                if key not in new:
                    new[key] = word+[nl]
        if len(new) > maxstates:
            keys = list(new.keys())
            keys.sort(key=lambda t: -sum(t[1]))
            new = {kk: new[kk] for kk in keys[:maxstates]}
        frontier = new
    for (lab, cap), word in frontier.items():
        if cap == need:
            return word
    return None

def shadow_ideal(groups, ext_sizes, word, a):
    """Construye marcas por el criterio de sombras y el ideal pegado de MARCAS."""
    W = sum(groups)
    D = W-2
    E = staircase(groups)
    F = {}
    for l in ext_sizes:
        for j in range(1, l-1):
            F[j] = F.get(j, 0) + (l-1-j)
    Jm = max([j for j in F if F[j] > 0], default=0)
    lab = {c: word[D-c[0]-c[1]] for c in E}
    S = {}
    S[Jm+1] = set()
    for j in range(Jm, 0, -1):
        dS = set()
        for (x, y) in S[j+1]:
            for c in ((x+1, y), (x, y+1)):
                if c in E:
                    dS.add(c)
        assert all(lab[c] == j for c in dS)
        if len(dS) > F[j]:
            raise Falla('sombra excede demanda')
        cand = sorted(c for c in E if lab[c] == j and c not in dS)
        need = F[j]-len(dS)
        if len(cand) < need:
            raise Falla('capacidad insuficiente')
        S[j] = dS | set(cand[:need])
    unmarked = set().union(*[S[j] for j in range(1, Jm+1)]) if Jm else set()
    # distancia a la marca dominante más próxima
    dist = {}
    for c in sorted(E, key=lambda t: -(t[0]+t[1])):
        if c not in unmarked:
            dist[c] = 0
        else:
            succ = [dist[s] for s in ((c[0]+1, c[1]), (c[0], c[1]+1)) if s in E]
            if not succ:
                raise Falla('sitio sin sucesor no marcado')
            dist[c] = 1+min(succ)
    monos = [(x, y, z) for (x, y) in E for z in range(a)]
    for (x, y), dd in dist.items():
        hgt = W-2-x-y-dd
        for z in range(hgt):
            monos.append((x, y, z+a))
    return monos

# ---------------------------------------------------------------- tablero de rayos

def tablero_ideal(rays, ext_sizes, a):
    """TABLERO_DE_RAYOS: filas r*k + {1..k-1} - {z_u}; necesidades E_i; parte distinguida a+d_s."""
    g = sorted(rays, reverse=True)
    r = g[0]; W = sum(g); k = W-r
    H = max(ext_sizes); J = H-2
    g2 = g[1]
    z = [sum(max(0, x-u) for x in g[1:]) for u in range(1, g2)]
    assert len(set(z)) == len(z) and all(0 < x < k for x in z)
    rows = [k]*r + [l for l in range(1, k) if l not in set(z)]
    E = [sum(max(0, l-i-1) for l in ext_sizes) for i in range(1, J+1)]
    chains = dprime(r, k, E, poda=True, rows0=rows) if J > 0 else []
    n = W+a
    def dcount(s):
        return sum(1 for x in z if x >= s)
    # partes: ('D',) distinguida, (t,) cadena, None unidad
    parts = [('D', a+dcount(1))] + [(t, 1+len(c)) for t, c in enumerate(chains)]
    tot = sum(x for _, x in parts)
    if tot > n-1:
        raise Falla('tablero: partes exceden')
    parts += [(None, 1)]*(n-1-tot)
    monos = []
    for s in range(1, k+1):
        Ws = n-s
        assert sum(x for _, x in parts) == Ws
        if len(parts) < 2:
            raise Falla('tablero: una parte')
        acc = 0; cells = set()
        for _, x in parts[:-1]:
            acc += x
            for xx in range(Ws-acc):
                for yy in range(acc):
                    cells.add((xx, yy))
        monos.extend((xx, yy, s-1) for xx, yy in cells)
        if s == k:
            break
        def loses(t):
            if t is None:
                return False
            if t == 'D':
                return dcount(s) != dcount(s+1)
            c = chains[t]
            return sum(1 for y in c if y >= s) != sum(1 for y in c if y >= s+1)
        aff = [j for j, (t, x) in enumerate(parts) if loses(t)]
        if not aff:
            j = next((j for j, (t, x) in enumerate(parts) if x == 1), None)
            if j is None:
                raise Falla('tablero: sin unidad')
            parts.pop(j)
        else:
            for j in reversed(aff):
                t, x = parts[j]
                nt = t if (x-1 > 1 or t == 'D') else None
                parts[j] = (nt, x-1)
                if j != aff[-1]:
                    parts.insert(j+1, (None, 1))
    return monos, dict(k=k, J=J, e=len(ext_sizes), h=g2-1)
