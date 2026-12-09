"""Teorema P+ (n par, H + V >= 1): construcción explícita de DS' con aserciones.

Implementa la prueba de TEOREMA_P_MAS.md paso a paso:
1 parejas por clase (k mod 2, h mod 2); 2 cruzados; 3 M1; 4 fusiones de déficits;
5 G sin aceptante: transferencia; 6 fusiones; 7 orden; 8 quita; 9 verificación.
Cada afirmación de la prueba es una aserción: si alguna falla, el programa lo dice.

Perfil por punto: lista de (k, h, v, x), q en Q, con h + 2k + 2v + 3x <= m.
Uso:
  python3 p_mas.py todo N MMIN MMAX          todo perfil con n = N y m en el rango
  python3 p_mas.py azar CANT NMIN NMAX MMIN MMAX SEMILLA
"""
import sys
import itertools
import random
from collections import Counter

INF = 10 ** 6
DEFIC = ('T', 'S', 'P')
USO = Counter()


class Falla(Exception):
    pass


def chequear(cond, *msg):
    if not cond:
        raise Falla(msg)


# ---------- celdas de un par ----------

def columna(alto, ct, v, z, ga):
    """Zona libre: 2 = 2a, 1 = a, 0 = cero. Ternas, verticales, ceros y colgante."""
    col = [2, 1, 0] * ct + [1, 0] * v + [0] * z + ([2, 1, 0] if ga else [])
    chequear(len(col) == alto, 'altura de zona', alto, ct, v, z, ga)
    return col


def celdas_L(m, s, h, L):
    E = m - 2 * s - h
    return columna(E, L['ct'], L['v'], L['z'], 0) + [3] * (m - E)     # 3: segmento


def celdas_R(m, s, h, t, g, R):
    E = m - 2 * s - h
    zona = columna(E + t + 2 * g, R['ct'], R['v'], R['z'], R['ga'])
    seg = []
    for e in ['H'] * t + ['S'] * s + ['H'] * (h - t):
        seg += [0] if e == 'H' else [1, 0]                            # frente
    return zona + seg[t + 2 * g:]


def enfrenta(izq, der):
    return all(not (a == 2 and b == 0) for a, b in zip(izq, der))


def acc(cL):
    """Menor b con la fila 3b de L nula; INF si no hay."""
    b = 0
    while 3 * b < len(cL):
        if cL[3 * b] == 0:
            return b
        b += 1
    return INF


def salida(cR):
    """Si las 2a de R están en las filas 0, 3, ..., 3(e-1), devuelve e. Si no, None."""
    f = [i for i, c in enumerate(cR) if c == 2]
    return len(f) if f == [3 * i for i in range(len(f))] else None


def filas2a(c):
    return [i for i, x in enumerate(c) if x == 2]


def acepta(cL, filas):
    return all(r >= len(cL) or cL[r] != 0 for r in filas)


# ---------- tabla de tipos ----------

def canon(E, nu, s, h):
    """Disposición canónica: t, g y contenido (ct, v, z) de L y R. None si no hay."""
    x = E - nu
    if x < 0:
        return None

    def D(t, g, L, R, tipo):
        chequear(min(L) >= 0 and min(R) >= 0, 'contenido negativo', E, nu, s, h, tipo)
        return dict(t=t, g=g, tipo=tipo, L=dict(ct=L[0], v=L[1], z=L[2], ga=0),
                    R=dict(ct=R[0], v=R[1], z=R[2], ga=g))
    r = x % 3
    if r == 0:
        if nu % 2 == 0:
            return D(0, 0, (x // 3, nu // 2, 0), (x // 3, nu // 2, 0), 'Z')
        if h >= 1:
            return D(1, 0, (x // 3, (nu - 1) // 2, 1), (x // 3, (nu + 1) // 2, 0), 'Q')
        if x == 0:
            return None
        if nu >= 3:
            return D(0, 0, (x // 3 - 1, (nu + 3) // 2, 0), (x // 3 + 1, (nu - 3) // 2, 0), 'S')
        if s >= 1:
            return D(0, 1, (x // 3 - 1, 2, 0), (x // 3, 0, 0), 'P')
        return D(0, 0, (x // 3 - 1, 1, 2), (x // 3, 0, 1), 'W')
    if r == 1:
        a = (x - 1) // 3
        if h >= 1 and nu >= 1:
            if nu % 2:
                return D(1, 0, (a, (nu + 1) // 2, 0), (a + 1, (nu - 1) // 2, 0), 'U-')
            return D(1, 0, (a + 1, nu // 2 - 1, 0), (a, nu // 2 + 1, 0), 'U-')
        if nu % 2 == 0:
            return D(0, 0, (a, nu // 2, 1), (a, nu // 2, 1), 'U')
        return D(0, 0, (a, (nu + 1) // 2, 0), (a, (nu - 1) // 2, 2), 'U1')
    b = (x - 2) // 3
    if nu >= 1:
        if nu % 2 == 0:
            return D(0, 0, (b, nu // 2 + 1, 0), (b + 1, nu // 2 - 1, 1), 'Y')
        return D(0, 0, (b, (nu + 1) // 2, 1), (b + 1, (nu - 1) // 2, 0), 'Y1')
    if h >= 1:
        return D(1, 0, (b, 0, 2), (b + 1, 0, 0), 'T')
    if s >= 1:
        return D(0, 1, (b, 1, 0), (b, 0, 1), 'G')
    return D(0, 0, (b, 0, 2), (b, 0, 2), 'F')


def par(m, s, h, nu):
    """Datos del par (s, h, nu) con su disposición canónica, o None."""
    E = m - 2 * s - h
    if s < 0 or h < 0 or nu < 0 or E < 0:
        return None
    d = canon(E, nu, s, h)
    if d is None:
        return None
    cL = celdas_L(m, s, h, d['L'])
    cR = celdas_R(m, s, h, d['t'], d['g'], d['R'])
    chequear(enfrenta(cL, cR), 'L no enfrenta R', m, s, h, nu)
    k = d['L']['z'] + d['R']['z'] - d['t']
    return dict(tipo=d['tipo'], k=k, d=d, cL=cL, cR=cR, x=E - nu, E=E, acc=acc(cL), out=salida(cR))


def estado_info(m, est):
    return [par(m, *e) for e in est]


def kap(infos):
    return sum(i['k'] for i in infos)


def mover(est, u, i, j, k=1):
    """Pasa k unidades de la componente u (0 = S, 1 = H, 2 = V) del par i al par j."""
    e = [list(x) for x in est]
    chequear(e[i][u] >= k, 'movida imposible', est, u, i, j, k)
    e[i][u] -= k
    e[j][u] += k
    return tuple(tuple(x) for x in e)


def acepta_G(ib, ig):
    return acepta(ib['cL'], filas2a(ig['cR']))


# ---------- pasos 1 y 2: parejas y cruzados ----------

def perfil_a_pares(perfil):
    cl = {}
    for q in perfil:
        cl.setdefault((q[0] % 2, q[1] % 2), []).append(q)
    pares, sobra = [], []
    for key in sorted(cl):
        g = sorted(cl[key])
        for i in range(0, len(g) - 1, 2):
            pares.append((g[i], g[i + 1]))
        if len(g) % 2:
            sobra.append(g[-1])
    if not sobra:
        return pares, []
    chequear(len(sobra) == 4, 'sobrantes', sobra)
    d = {(q[0] % 2, q[1] % 2): q for q in sobra}
    return pares, [(d[(1, 1)], d[(1, 0)]), (d[(0, 1)], d[(0, 0)])]


def estado_y_dt(m, pts, h_par):
    k = sum(q[0] for q in pts)
    nu = sum(q[2] for q in pts)
    X = sum(q[3] for q in pts)
    s = k // 2
    x = m - 2 * s - h_par - nu
    return 2 * x - 3 * X, (s, h_par, nu)


def D_par(m, pts):
    return sum(m - q[1] - 2 * q[0] - 2 * q[2] - 3 * q[3] for q in pts)


def armar(m, perfil):
    pares, cruz = perfil_a_pares(perfil)
    est, total = [], 0
    for a, b in pares:
        dt, e = estado_y_dt(m, (a, b), (a[1] + b[1]) // 2)
        ip = par(m, *e)
        chequear(ip is not None, 'par regular sin tipo', e)
        chequear(ip['k'] <= dt, 'lema D', e, ip['tipo'], ip['k'], dt)
        est.append(e)
        total += dt
    if cruz:
        (a, b), (c, d) = cruz                 # A = {(1,1),(1,0)}, B = {(0,1),(0,0)}
        sA, sB = a[1] + b[1], c[1] + d[1]
        DA, DB = D_par(m, (a, b)), D_par(m, (c, d))
        ops = []
        for o in (0, 1):                      # o = 0: A techo, B piso
            hA = (sA + 1) // 2 if o == 0 else (sA - 1) // 2
            hB = (sB - 1) // 2 if o == 0 else (sB + 1) // 2
            dA, eA = estado_y_dt(m, (a, b), hA)
            dB, eB = estado_y_dt(m, (c, d), hB)
            iA, iB = par(m, *eA), par(m, *eB)
            chequear(iA is not None and iB is not None, 'cruzado sin tipo', eA, eB)
            piso = (iB, dB) if o == 0 else (iA, dA)
            chequear(piso[0]['k'] <= piso[1], 'lema X: piso', o, eA, eB)
            ops.append((eA, eB, iA, iB, dA, dB))
        elegido = None
        for o, (eA, eB, iA, iB, dA, dB) in enumerate(ops):
            if iA['k'] + iB['k'] <= dA + dB:
                elegido = (eA, eB)
                USO['X%d' % o] += 1
                break
            te, tD = (eA, DA) if o == 0 else (eB, DB)
            chequear(tD == 0 and te[2] == 0, 'lema X: techo', o, eA, eB)
        if elegido is None:
            eA, eB = ops[0][0], ops[0][1]
            eA2, eB2 = (eA[0] - 1, eA[1], eA[2]), (eB[0] + 1, eB[1], eB[2])
            iA2, iB2 = par(m, *eA2), par(m, *eB2)
            chequear(iA2 is not None and iB2 is not None and iA2['tipo'] == iB2['tipo'] == 'Z',
                     'lema X: arreglo', eA, eB)
            elegido = (eA2, eB2)
            USO['XS'] += 1
        est += list(elegido)
        total += ops[0][4] + ops[0][5]
    return tuple(est), total


# ---------- pasos 3 a 6: normalización ----------

def M1(m, est, i, j):
    e2 = mover(est, 0, i, j)
    a, b = par(m, *e2[i]), par(m, *e2[j])
    chequear(a and b and a['tipo'] == 'U' and b['tipo'] == 'Z', 'M1', est, i, j)
    USO['M1'] += 1
    return e2


def fusion(m, est, inf, i, j):
    a, b = inf[i]['tipo'], inf[j]['tipo']
    if a == b == 'T':
        movs, nombre = [(1, i, j, 1)], 'FTT'
    elif {a, b} == {'T', 'S'}:
        x, y = (i, j) if a == 'S' else (j, i)
        movs, nombre = [(2, x, y, 1)], 'FTS'
    elif {a, b} == {'T', 'P'}:
        x, y = (i, j) if a == 'P' else (j, i)
        movs, nombre = [(2, x, y, 1)], 'FTP'
    elif a == b == 'S':
        movs, nombre = [(2, i, j, 3)], 'FSS'
    elif {a, b} == {'S', 'P'}:
        x, y = (i, j) if a == 'S' else (j, i)
        movs, nombre = [(2, x, y, 3)], 'FSP'
    elif a == b == 'P':
        movs, nombre = [(2, i, j, 1), (0, i, j, 1)], 'FPP'
    else:
        raise Falla(('fusión desconocida', a, b))
    e2 = est
    for (u, x, y, k) in movs:
        e2 = mover(e2, u, x, y, k)
    a2, b2 = par(m, *e2[i]), par(m, *e2[j])
    chequear(a2 and b2, 'fusión sin tipo', nombre, est)
    chequear(a2['tipo'] not in DEFIC + ('G',) and b2['tipo'] not in DEFIC + ('G',), 'fusión deja problema', nombre)
    chequear(a2['k'] + b2['k'] <= inf[i]['k'] + inf[j]['k'], 'fusión sube kappa', nombre)
    USO[nombre] += 1
    return e2


def mov_G(m, est, g, j):
    """Tabla de transferencia (§6). Devuelve (nombre, movidas) o ('ACEPTA', None)."""
    s, h, nu = est[j]
    x = m - 2 * s - h - nu
    r = x % 3
    if s >= 1:
        return 'T4', [(0, j, g, 1)]
    if nu >= 2:
        if h == 0 and nu == 2 and r == 0:
            return 'ACEPTA', None
        return 'T1', [(2, j, g, 2)]
    if r == 2:
        return ('T2', [(2, j, g, 1)]) if nu == 1 else ('T3', [(1, j, g, 1)])
    if r == 1:
        if nu == 0:
            return ('T3', [(1, j, g, 1)]) if h >= 2 else ('T5', [(0, g, j, 1)])
        if h >= 1:
            return 'TC', [(1, j, g, 1), (0, g, j, 1)]
        return 'T5', [(0, g, j, 1)]
    if nu == 1 and h >= 1:
        return ('T3', [(1, j, g, 1)]) if h >= 2 else ('T5', [(0, g, j, 1)])
    if nu == 1:
        return 'T2', [(2, j, g, 1)]
    return 'ACEPTA', None


def transferir(m, est, inf, g, j):
    nombre, movs = mov_G(m, est, g, j)
    chequear(nombre != 'ACEPTA', 'la tabla dice que acepta', est, g, j)
    e2 = est
    for (u, x, y, k) in movs:
        e2 = mover(e2, u, x, y, k)
    a2, b2 = par(m, *e2[g]), par(m, *e2[j])
    chequear(a2 and b2, 'transferencia sin tipo', nombre, est, g, j)
    chequear(a2['tipo'] not in DEFIC + ('G',) and b2['tipo'] != 'G', 'transferencia: tipos', nombre)
    chequear(a2['k'] + b2['k'] <= inf[g]['k'] + inf[j]['k'], 'transferencia sube kappa', nombre)
    USO[nombre] += 1
    return e2


def fusionar_todo(m, est):
    while True:
        inf = estado_info(m, est)
        ds = [i for i, x in enumerate(inf) if x['tipo'] in DEFIC]
        if len(ds) < 2:
            return est
        est = fusion(m, est, inf, ds[0], ds[1])


def normalizar(m, est):
    k0 = kap(estado_info(m, est))
    while True:                                           # paso 3
        inf = estado_info(m, est)
        gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
        if len(gs) < 2:
            break
        est = M1(m, est, gs[0], gs[1])
    est = fusionar_todo(m, est)                           # paso 4
    inf = estado_info(m, est)
    gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
    if gs:                                                # paso 5
        g = gs[0]
        if not any(acepta_G(inf[b], inf[g]) for b in range(len(est)) if b != g):
            flex = [j for j in range(len(est)) if j != g and (est[j][1] or est[j][2])]
            chequear(flex, 'sin par flexible', est)       # H + V >= 1 lo garantiza
            est = transferir(m, est, inf, g, flex[0])
            est = fusionar_todo(m, est)                   # paso 6
    inf = estado_info(m, est)
    chequear(kap(inf) <= k0, 'kappa subió')
    gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
    ds = [i for i, x in enumerate(inf) if x['tipo'] in DEFIC]
    chequear(len(gs) <= 1 and len(ds) <= 1, 'quedan problemas', gs, ds)
    if gs:
        chequear(any(acepta_G(inf[b], inf[gs[0]]) for b in range(len(est)) if b != gs[0]), 'G sin aceptante')
    return est


# ---------- paso 7: orden ----------

def ordenar(inf):
    gs = [i for i, x in enumerate(inf) if x['tipo'] == 'G']
    claves = []
    for i, x in enumerate(inf):
        if i in gs:
            continue
        chequear(x['out'] is not None, 'R no contigua', x['tipo'])
        if x['out'] <= x['acc']:
            claves.append(((x['out'], 0), i))
        else:
            chequear(x['out'] == x['acc'] + 1 and x['tipo'] in DEFIC, 'déficit inesperado', x['tipo'])
            claves.append(((x['acc'] + 0.5, 1), i))
    orden = [i for _, i in sorted(claves)]
    for g in gs:
        pos = next(idx for idx, b in enumerate(orden) if acepta_G(inf[b], inf[g]))
        orden.insert(pos, g)
    for a, b in zip(orden, orden[1:]):
        chequear(enfrenta(inf[a]['cR'], inf[b]['cL']), 'orden inválido', inf[a]['tipo'], inf[b]['tipo'])
    ult = inf[orden[-1]]['d']
    chequear(not (ult['g'] and (ult['R']['v'] or ult['R']['z'])), 'colgante con v o z al final')
    return orden


# ---------- paso 8: quita ----------

def quitar(n, m, est, inf, orden, V3):
    """Quita ternas de izquierda a derecha. En la última columna suelta primero el colgante."""
    cols, ss, hh, tt, gg = [], [], [], [], []
    for i in orden:
        d = inf[i]['d']
        cols.append(dict(d['L']))
        cols.append(dict(d['R']))
        ss.append(est[i][0]); hh.append(est[i][1]); tt.append(d['t']); gg.append(d['g'])
    sobra = sum(c['ct'] + c['ga'] for c in cols) - V3
    chequear(sobra >= 0, 'faltan ternas', sobra)

    def soltar(j):
        c, k = cols[j], j // 2
        c['ga'] = 0
        c['z'] += 1
        Lc = cols[2 * k]
        chequear(Lc['v'] >= 1, 'colgante sin vertical en L')
        Lc['v'] -= 1
        Lc['z'] += 2
        gg[k] = 0

    j = 0
    while sobra > 0:
        c = cols[j]
        if j == len(cols) - 1 and c['ga'] == 1:
            soltar(j); sobra -= 1
            continue
        if c['ct'] > 0:
            q = min(c['ct'], sobra)
            c['ct'] -= q; c['z'] += 3 * q; sobra -= q
            continue
        if c['ga'] == 1:
            soltar(j); sobra -= 1
            continue
        j += 1
        chequear(j < len(cols), 'quita sin columnas')
    return dict(n=n, m=m, s=ss, h=hh, t=tt, g=gg, ct=[c['ct'] for c in cols], ga=[c['ga'] for c in cols],
                c=[c['ct'] + c['ga'] for c in cols], v=[c['v'] for c in cols],
                z=[c['z'] for c in cols], es=0, ew=0, gl=0)


def resolver(n, m, perfil, verificar_celdas=True):
    H = sum(q[1] for q in perfil) // 2
    C = sum(q[0] for q in perfil) // 2
    V = sum(q[2] for q in perfil)
    V3 = sum(q[3] for q in perfil)
    Delta = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    est, total = armar(m, perfil)
    chequear(total == Delta, 'suma de D~', total, Delta)
    chequear(kap(estado_info(m, est)) <= Delta, 'cuenta inicial')
    est = normalizar(m, est)
    inf = estado_info(m, est)
    chequear(kap(inf) <= Delta, 'cuenta final')
    orden = ordenar(inf)
    sol = quitar(n, m, est, inf, orden, V3)
    if verificar_celdas:
        from ds_prima import construir2
        from ds_alineada import verificar
        verificar(construir2(sol), n, m, H, C, V, V3, sol)
    return sol


def puntos(n, m):
    """Puntos del modelo por punto (con k + h <= n - 1). x es el máximo posible."""
    for k in range(0, m // 2 + 1):
        for h in range(0, m - 2 * k + 1):
            if k + h > n - 1:
                continue
            for v in range(0, (m - 2 * k - h) // 2 + 1):
                yield (k, h, v, (m - 2 * k - h - 2 * v) // 3)


def perfiles(n, m):
    """Perfiles con x máximo por punto. Bajar x solo agrega holgura."""
    P = list(puntos(n, m))
    for perfil in itertools.combinations_with_replacement(P, n):
        if sum(q[0] for q in perfil) % 2 or sum(q[1] for q in perfil) % 2:
            continue
        if sum(q[1] for q in perfil) + sum(q[2] for q in perfil) == 0:
            continue
        yield list(perfil)


def perfil_azar(n, m, rng):
    P = list(puntos(n, m))
    while True:
        perfil = [rng.choice(P) for _ in range(n)]
        perfil = [(k, h, v, rng.randint(0, x)) if rng.random() < 0.3 else (k, h, v, x) for (k, h, v, x) in perfil]
        if sum(q[0] for q in perfil) % 2 or sum(q[1] for q in perfil) % 2:
            continue
        if sum(q[1] for q in perfil) + sum(q[2] for q in perfil) == 0:
            continue
        return perfil


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'todo':
        n, m0, m1 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        for m in range(m0, m1 + 1):
            ok, fallas, ej = 0, Counter(), {}
            for perfil in perfiles(n, m):
                try:
                    resolver(n, m, perfil)
                    ok += 1
                except Falla as e:
                    k = e.args[0][0]
                    fallas[k] += 1
                    ej.setdefault(k, (perfil, e.args[0]))
            print('n', n, 'm', m, 'ok', ok, 'fallas', dict(fallas), 'reglas', dict(sorted(USO.items())), flush=True)
            for k, v in ej.items():
                print('    ', k, v, flush=True)
    else:
        N, n0, n1, m0, m1, sem = map(int, sys.argv[2:8])
        rng = random.Random(sem)
        ok, fallas, ej = 0, Counter(), {}
        for it in range(N):
            n = 2 * rng.randint(max(1, n0 // 2), n1 // 2)
            m = rng.randint(m0, m1)
            perfil = perfil_azar(n, m, rng)
            try:
                resolver(n, m, perfil)
                ok += 1
            except Falla as e:
                k = e.args[0][0]
                fallas[k] += 1
                ej.setdefault(k, (n, m, perfil, e.args[0]))
            if (it + 1) % 2000 == 0:
                print('azar', it + 1, 'ok', ok, 'fallas', dict(fallas), flush=True)
        print('azar FIN', N, 'ok', ok, 'fallas', dict(fallas), 'reglas', dict(sorted(USO.items())), flush=True)
        for k, v in ej.items():
            print('    ', k, v, flush=True)
