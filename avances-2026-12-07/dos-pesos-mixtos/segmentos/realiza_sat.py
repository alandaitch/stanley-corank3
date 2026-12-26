"""Busca con CaDiCaL una configuración con vector (n, m, H3, C, 0, 0).

No es parte de ninguna prueba. Decide por cómputo si un vector es realizable.

Uso:
  python3 realiza_sat.py n,m,H3,C,0,0 [tope_s] [k/K]

Con k/K corre solo los subcasos con índice congruente con k módulo K.

Pide H = V = 0 y carga nm o nm - 1. Necesita python-sat.

Modelo. Cada columna t de T parte Q en ternas (rectas (3,1)) y pares
(rectas (2,2)). Cada par (q, t) está en una sola de esas rectas. Con carga
nm - 1, el par (q*, t*) queda fuera. Cada par de Q y cada par de T está en
a lo sumo una recta.

Casos. Los tipos (d_q, e_q) de Q salen del Lema 7, con (u_q) gráfica
(Lema 9). Los tipos (e_t, c_t) de T salen de 3e_t + 2c_t = n - [t = t*],
con (c_t) gráfica. Una columna llena tiene e_t = 0 y 2c_t = n. Si hay
columnas llenas, la primera es un emparejamiento fijo de Q. Recorremos
sus clases de emparejamiento.

Simetría. Los puntos de cada clase son intercambiables. Fijamos el
emparejamiento de la primera columna llena. Ordenamos las demás columnas de
cada clase por el compañero del punto 0. Si el punto 0 está en una sola
terna, su ápice es la primera columna de su clase.
"""
import itertools as it
import sys
import threading
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver


def grafica(seq):
    d = sorted((x for x in seq if x > 0), reverse=True)
    if sum(d) % 2:
        return False
    for k in range(1, len(d) + 1):
        if sum(d[:k]) > k * (k - 1) + sum(min(x, k) for x in d[k:]):
            return False
    return True


def multiconjuntos(tipos, cant, sumas):
    """Cuenta x_i >= 0 con sum x_i = cant y sum x_i * tipos[i][k] = sumas[k]."""
    out = []

    def rec(i, resto, acum, xs):
        if i == len(tipos):
            if resto == 0 and all(a == s for a, s in zip(acum, sumas)):
                out.append(tuple(xs))
            return
        for x in range(resto + 1):
            nuevo = [a + x * c for a, c in zip(acum, tipos[i][:len(sumas)])]
            if any(a > s for a, s in zip(nuevo, sumas)):
                break
            rec(i + 1, resto - x, nuevo, xs + [x])

    rec(0, cant, [0] * len(sumas), [])
    return out


def casos(v):
    n, m, H3, C, H, V = v
    assert H == 0 and V == 0
    delta = n * m - (3 * H3 + 4 * C)
    assert delta in (0, 1), 'la carga debe ser nm o nm - 1'
    # tipos de Q: (d, e, u) con 2d + e = m - dq
    def tq(dq):
        return [((m - dq - e) // 2, e, n - 1 - (m - dq - e) // 2 - 2 * e)
                for e in range(m + 1)
                if m - dq - e >= 0 and (m - dq - e) % 2 == 0
                and n - 1 - (m - dq - e) // 2 - 2 * e >= 0]

    def tt(dt):
        return [(e, (n - dt - 3 * e) // 2) for e in range(n // 3 + 1)
                if n - dt - 3 * e >= 0 and (n - dt - 3 * e) % 2 == 0
                and (n - dt - 3 * e) // 2 <= m - 1]

    res = []
    especiales_q = tq(1) if delta else [None]
    especiales_t = tt(1) if delta else [None]
    for qe in especiales_q:
        d0, e0 = (qe[0], qe[1]) if qe else (0, 0)
        TQ = tq(0)
        for xs in multiconjuntos([(e, d) for d, e, u in TQ], n - delta, [3 * H3 - e0, 2 * C - d0]):
            clasesQ = [(TQ[i], x) for i, x in enumerate(xs) if x]
            useq = [u for (d, e, u), x in clasesQ for _ in range(x)] + ([qe[2]] if qe else [])
            if not grafica(useq):
                continue
            for te in especiales_t:
                e1, c1 = te if te else (0, 0)
                TT = tt(0)
                for ys in multiconjuntos(TT, m - delta, [H3 - e1, 2 * C - c1]):
                    clasesT = [(TT[i], y) for i, y in enumerate(ys) if y]
                    cseq = [c for (e, c), y in clasesT for _ in range(y)] + ([c1] if te else [])
                    if not grafica(cseq):
                        continue
                    res.append((clasesQ, qe, clasesT, te))
    return res


def puntos(clasesQ, qe, clasesT, te, n):
    """Ordena Q: clases por e creciente; q* al final. T: llenas primero; t* al final."""
    eq, dq, claseq = [], [], []
    for k, ((d, e, u), x) in enumerate(sorted(clasesQ, key=lambda c: c[0][1])):
        for _ in range(x):
            eq.append(e)
            dq.append(d)
            claseq.append(k)
    qstar = None
    if qe:
        qstar = len(eq)
        eq.append(qe[1])
        dq.append(qe[0])
        claseq.append(-1)
    et, ct, claset = [], [], []
    orden = sorted(clasesT, key=lambda c: (c[0][0] != 0 or 2 * c[0][1] != n, c[0]))
    for k, ((e, c), y) in enumerate(orden):
        for _ in range(y):
            et.append(e)
            ct.append(c)
            claset.append(k)
    tstar = None
    if te:
        tstar = len(et)
        et.append(te[0])
        ct.append(te[1])
        claset.append(-1)
    return eq, dq, claseq, qstar, et, ct, claset, tstar


def emparejamientos(claseq):
    """Tipos de emparejamiento perfecto de Q por clases: matrices k_ij."""
    clases = sorted(set(claseq))
    tam = {c: claseq.count(c) for c in clases}
    pares = [(a, b) for i, a in enumerate(clases) for b in clases[i:]]
    out = []

    def rec(i, resto, k):
        if i == len(pares):
            if all(r == 0 for r in resto.values()):
                out.append(dict(k))
            return
        a, b = pares[i]
        tope = resto[a] // 2 if a == b else min(resto[a], resto[b])
        for x in range(tope + 1):
            r2 = dict(resto)
            if a == b:
                r2[a] -= 2 * x
            else:
                r2[a] -= x
                r2[b] -= x
            k[(a, b)] = x
            rec(i + 1, r2, k)
        k.pop((a, b), None)

    rec(0, tam, {})
    return out


def realiza(k, claseq):
    """Emparejamiento canónico con el tipo k."""
    libres = {c: [q for q, cq in enumerate(claseq) if cq == c] for c in set(claseq)}
    M = []
    for (a, b), x in sorted(k.items()):
        for _ in range(x):
            if a == b:
                M.append((libres[a].pop(0), libres[a].pop(0)))
            else:
                M.append((libres[a].pop(0), libres[b].pop(0)))
    return sorted(tuple(sorted(p)) for p in M)


def resuelve(n, m, eq, dq, claseq, qstar, et, ct, claset, tstar, M1, tope):
    Q = range(n)
    T = range(m)
    pool = IDPool()
    cl = []

    def card(lits, k, tipo):
        if tipo == 'eq':
            f = CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
        else:
            f = CardEnc.atmost(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
        cl.extend(f.clauses)

    tr = {}
    for t in T:
        if et[t]:
            for tau in it.combinations(Q, 3):
                tr[(tau, t)] = pool.id(('tr', tau, t))
    rc = {}
    for t, s in it.combinations(T, 2):
        if ct[t] and ct[s]:
            for q, p in it.combinations(Q, 2):
                rc[(q, p, t, s)] = pool.id(('rc', q, p, t, s))

    def rcv(q, p, t, s):
        q, p = min(q, p), max(q, p)
        t, s = min(t, s), max(t, s)
        return rc.get((q, p, t, s))

    # cada par (q, t) en una sola recta; (q*, t*) en ninguna
    for q in Q:
        for t in T:
            lits = [x for (tau, s), x in tr.items() if s == t and q in tau]
            lits += [rcv(q, p, t, s) for p in Q if p != q for s in T if s != t and rcv(q, p, t, s)]
            if (q, t) == (qstar, tstar):
                cl.extend([[-x] for x in lits])
            else:
                card(lits, 1, 'eq')
    # cada par de Q en a lo sumo una recta
    for q, p in it.combinations(Q, 2):
        lits = [x for (tau, s), x in tr.items() if q in tau and p in tau]
        lits += [x for (a, b, t, s), x in rc.items() if (a, b) == (q, p)]
        card(lits, 1, 'le')
    # cada par de T en a lo sumo una recta
    for t, s in it.combinations(T, 2):
        lits = [x for (a, b, u, w), x in rc.items() if (u, w) == (t, s)]
        if lits:
            card(lits, 1, 'le')
    # columnas
    for t in T:
        card([x for (tau, s), x in tr.items() if s == t], et[t], 'eq')
        card([x for (a, b, u, w), x in rc.items() if t in (u, w)], ct[t], 'eq')
    # filas
    for q in Q:
        card([x for (tau, s), x in tr.items() if q in tau], eq[q], 'eq')
        card([x for (a, b, u, w), x in rc.items() if q in (a, b)], dq[q], 'eq')
    # compañero del punto 0 en cada columna
    p0 = {}
    for t in T:
        for j in range(1, n):
            ls = [rcv(0, j, t, s) for s in T if s != t and rcv(0, j, t, s)]
            if not ls:
                continue
            y = pool.id(('p0', t, j))
            p0[(t, j)] = y
            cl.append([-y] + ls)
            cl.extend([[-x, y] for x in ls])
    # simetría: primera columna llena fija
    llenas = [t for t in T if et[t] == 0 and 2 * ct[t] == n and t != tstar]
    if llenas and M1 is not None:
        t1 = llenas[0]
        Ms = set(M1)
        for q, p in it.combinations(Q, 2):
            if (q, p) not in Ms:
                cl.extend([[-rcv(q, p, t1, s)] for s in T if s != t1 and rcv(q, p, t1, s)])
    # simetría: orden por el compañero del punto 0
    grupos = {}
    for t in T:
        if t == tstar:
            continue
        grupos.setdefault(claset[t], []).append(t)
    for c, cols in grupos.items():
        if llenas and M1 is not None and cols[0] == llenas[0]:
            cols = cols[1:]
        if eq[0] == 1 and et[cols[0]] if cols else False:
            for t in cols[1:]:
                cl.extend([[-x] for (tau, s), x in tr.items() if s == t and 0 in tau])
        for a, b in zip(cols, cols[1:]):
            for j in range(1, n):
                for jj in range(1, j):
                    if (a, j) in p0 and (b, jj) in p0:
                        cl.append([-p0[(a, j)], -p0[(b, jj)]])
    s = Solver(name='cadical195', bootstrap_with=cl)
    reloj = threading.Timer(tope, s.interrupt) if tope else None
    if reloj:
        reloj.start()
    r = s.solve_limited(expect_interrupt=True)
    if reloj:
        reloj.cancel()
    rectas = None
    if r:
        mo = set(x for x in s.get_model() if x > 0)
        rectas = [('31', tau, t) for (tau, t), x in tr.items() if x in mo]
        rectas += [('22', (a, b), (u, w)) for (a, b, u, w), x in rc.items() if x in mo]
    s.delete()
    return r, rectas, pool.top, len(cl)


def controla(n, m, v, rectas, qstar, tstar):
    """Controla una configuración sin el modelo: rectas, pares y vector."""
    Qp = [('q', i) for i in range(n)]
    Tp = [('t', i) for i in range(m)]
    lineas = []
    for k, a, b in rectas:
        if k == '31':
            lineas.append(frozenset([('q', x) for x in a] + [('t', b)]))
        else:
            lineas.append(frozenset([('q', x) for x in a] + [('t', x) for x in b]))
    visto = {}
    for L in lineas:
        for p in it.combinations(sorted(L), 2):
            assert p not in visto, ('par repetido', p)
            visto[p] = L
    for q in Qp:
        for t in Tp:
            p = tuple(sorted((q, t)))
            if (q[1], t[1]) == (qstar, tstar):
                assert p not in visto
            else:
                assert p in visto, ('par (q, t) sin recta', p)
    # completamos con rectas de dos puntos: espacio lineal
    H3 = sum(1 for L in lineas if len(L) == 4 and sum(1 for x in L if x[0] == 'q') == 3)
    C = sum(1 for L in lineas if len(L) == 4 and sum(1 for x in L if x[0] == 'q') == 2)
    assert H3 + C == len(lineas)
    assert (n, m, H3, C, 0, 0) == tuple(v), ((n, m, H3, C), v)
    return True


def principal(v, tope, parte=(0, 1)):
    n, m = v[0], v[1]
    cs = casos(v)
    print(f'vector {v}: {len(cs)} casos de tipos', flush=True)
    total = {'sat': 0, 'unsat': 0, 'unknown': 0}
    indice = -1
    for clasesQ, qe, clasesT, te in cs:
        eq, dq, claseq, qstar, et, ct, claset, tstar = puntos(clasesQ, qe, clasesT, te, n)
        llenas = [t for t in range(m) if et[t] == 0 and 2 * ct[t] == n and t != tstar]
        tiposM = emparejamientos(claseq) if llenas else [None]
        for k in tiposM:
            indice += 1
            if indice % parte[1] != parte[0]:
                continue
            M1 = realiza(k, claseq) if k is not None else None
            t0 = time.time()
            r, rectas, nv, nc = resuelve(n, m, eq, dq, claseq, qstar, et, ct, claset, tstar, M1, tope)
            est = {True: 'sat', False: 'unsat', None: 'unknown'}[r]
            total[est] += 1
            desc = (f"Q {[(t[1], x) for t, x in sorted(clasesQ, key=lambda c: c[0][1])]}"
                    f"{' q*=' + str(qe[1]) if qe else ''} T {[(t, y) for t, y in clasesT]}"
                    f"{' t*=' + str(te) if te else ''} M1 {sorted((a, b, x) for (a, b), x in k.items() if x) if k else '-'}")
            print(f'  {desc}: {est} ({time.time() - t0:.0f} s, {nv} variables, {nc} cláusulas)', flush=True)
            if r:
                controla(n, m, v, rectas, qstar, tstar)
                print('  configuración controlada:', flush=True)
                for x in sorted(rectas):
                    print('    ', x, flush=True)
                print(f'vector {v}: realizable', flush=True)
                return 'sat'
    veredicto = 'no realizable' if total['unknown'] == 0 else 'sin decidir'
    print(f'vector {v}: {veredicto} {total}', flush=True)
    return veredicto


if __name__ == '__main__':
    v = tuple(int(x) for x in sys.argv[1].split(','))
    tope = float(sys.argv[2]) if len(sys.argv) > 2 else 0
    parte = tuple(int(x) for x in sys.argv[3].split('/')) if len(sys.argv) > 3 else (0, 1)
    principal(v, tope, parte)
