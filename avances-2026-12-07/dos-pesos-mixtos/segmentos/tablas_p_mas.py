"""Teorema P+: control de los lemas locales (§3 a §6 de TEOREMA_P_MAS.md) en una caja finita.
Uso: python3 tablas_p_mas.py MMAX_PARES MMAX_PUNTOS
Recorre todo estado de par con m <= MMAX_PARES y toda pareja de puntos con m <= MMAX_PUNTOS."""
import sys
from collections import Counter
from p_mas import par, mover, mov_G, acepta_G, fusion, Falla, DEFIC, INF

KAPPA = {'Z': 0, 'Q': 0, 'S': 0, 'P': 0, 'W': 3, 'U-': -1, 'U': 2, 'U1': 2,
         'Y': 1, 'Y1': 1, 'T': 1, 'G': 1, 'F': 4}
AUTO = {'Z', 'Q', 'W', 'U-', 'U', 'U1', 'Y', 'Y1', 'F'}

cuenta = Counter()


def falla(*msg):
    raise SystemExit('FALLA ' + repr(msg))


def estados(m):
    for s in range(0, m // 2 + 1):
        for h in range(0, m - 2 * s + 1):
            for nu in range(0, m - 2 * s - h + 1):
                yield (s, h, nu)


def tipo_esperado(x, nu, s, h):
    r = x % 3
    if r == 0:
        if nu % 2 == 0: return 'Z'
        if h >= 1: return 'Q'
        if x == 0: return None
        if nu >= 3: return 'S'
        return 'P' if s >= 1 else 'W'
    if r == 1:
        if h >= 1 and nu >= 1: return 'U-'
        return 'U' if nu % 2 == 0 else 'U1'
    if nu >= 1: return 'Y' if nu % 2 == 0 else 'Y1'
    if h >= 1: return 'T'
    return 'G' if s >= 1 else 'F'


def lema_tipos(m):
    for (s, h, nu) in estados(m):
        x = m - 2 * s - h - nu
        i = par(m, s, h, nu)
        te = tipo_esperado(x, nu, s, h)
        if i is None:
            if te is not None: falla('sin disposición', m, s, h, nu)
            continue
        t = i['tipo']
        if t != te: falla('tipo', m, s, h, nu, t, te)
        if i['k'] != KAPPA[t]: falla('kappa', m, s, h, nu, t, i['k'])
        if (i['k'] - 2 * x) % 3: falla('kappa mod 3', m, s, h, nu)
        if t in AUTO:
            if i['out'] is None or i['out'] > i['acc']: falla('autocompatible', m, s, h, nu, t)
        elif t in DEFIC:
            if i['out'] is None or i['out'] != i['acc'] + 1: falla('déficit', m, s, h, nu, t)
        else:
            cR = i['cR']; f2 = [r for r, c in enumerate(cR) if c == 2]
            E = i['E']
            if i['acc'] < INF or f2[-1] != E - 1 or (E - 1) % 3 != 1: falla('G', m, s, h, nu)
            if any(r % 3 for r in f2[:-1]): falla('G banda', m, s, h, nu)
        if i['d']['g'] and t == 'P' and (i['d']['R']['v'] or i['d']['R']['z']): falla('P al final', m, s, h, nu)
        cuenta['tipos'] += 1


def lema_transferencia(m):
    gs = [(s, 0, 0) for s in range(1, m // 2 + 1) if (m - 2 * s) >= 2 and (m - 2 * s) % 3 == 2]
    for eg in gs:
        ig = par(m, *eg)
        for ej in estados(m):
            if not (ej[1] or ej[2]):
                continue
            ij = par(m, *ej)
            if ij is None:
                continue
            est = (eg, ej)
            nombre, movs = mov_G(m, est, 0, 1)
            if nombre == 'ACEPTA':
                if not acepta_G(ij, ig): falla('tabla dice acepta', m, eg, ej)
                cuenta['acepta'] += 1
                continue
            e2 = est
            try:
                for (u, a, b, k) in movs:
                    e2 = mover(e2, u, a, b, k)
            except Falla:
                falla('movida imposible', m, eg, ej, nombre)
            a2, b2 = par(m, *e2[0]), par(m, *e2[1])
            if a2 is None or b2 is None: falla('sin tipo', m, eg, ej, nombre)
            if a2['tipo'] in DEFIC + ('G',) or b2['tipo'] == 'G': falla('tipo tras transferir', m, eg, ej, nombre, a2['tipo'], b2['tipo'])
            if a2['k'] + b2['k'] > ig['k'] + ij['k']: falla('kappa', m, eg, ej, nombre)
            cuenta[nombre] += 1


def lema_fusion(m):
    ds = [e for e in estados(m) if (par(m, *e) or {}).get('tipo') in DEFIC]
    for a in ds:
        for b in ds:
            est = (a, b)
            inf = [par(m, *a), par(m, *b)]
            try:
                fusion(m, est, inf, 0, 1)
            except Falla as e:
                falla('fusión', m, a, b, e.args)
            cuenta['fusion'] += 1


def lema_M(m):
    gs = [(s, 0, 0) for s in range(1, m // 2 + 1) if (m - 2 * s) >= 2 and (m - 2 * s) % 3 == 2]
    for a in gs:
        for b in gs:
            e2 = mover((a, b), 0, 0, 1)
            i1, i2 = par(m, *e2[0]), par(m, *e2[1])
            if not (i1 and i2 and i1['tipo'] == 'U' and i2['tipo'] == 'Z'): falla('M1', m, a, b)
            cuenta['M1'] += 1


def puntos_libres(m):
    for k in range(0, m // 2 + 1):
        for h in range(0, m - 2 * k + 1):
            for v in range(0, (m - 2 * k - h) // 2 + 1):
                for x in range(0, (m - 2 * k - h - 2 * v) // 3 + 1):
                    yield (k, h, v, x)


def agregados(m, pts, c1, c2):
    """Agregados (s, suma_h, nu, X, D) de parejas de puntos de clases c1 y c2."""
    a1 = [q for q in pts if (q[0] % 2, q[1] % 2) == c1]
    a2 = [q for q in pts if (q[0] % 2, q[1] % 2) == c2]
    out = set()
    for i, p in enumerate(a1):
        for j, q in enumerate(a2):
            if c1 == c2 and j < i:
                continue
            D = sum(m - r[1] - 2 * r[0] - 2 * r[2] - 3 * r[3] for r in (p, q))
            out.add(((p[0] + q[0]) // 2, p[1] + q[1], p[2] + q[2], p[3] + q[3], D))
    return out


def lema_desperdicio_y_cruzados(m):
    pts = list(puntos_libres(m))
    for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        for (s, sh, nu, X, D) in agregados(m, pts, c, c):
            h = sh // 2
            i = par(m, s, h, nu)
            x = m - 2 * s - h - nu
            if 2 * x - 3 * X != D: falla('D~ regular', m, c)
            if i is None or i['k'] > D: falla('desperdicio', m, c, (s, h, nu, X, D))
            cuenta['regular'] += 1
    techos_malos = {}
    for nombre, (c1, c2) in (('A', ((1, 1), (1, 0))), ('B', ((0, 1), (0, 0)))):
        malos = []
        for (s, sh, nu, X, D) in agregados(m, pts, c1, c2):
            for rol in ('piso', 'techo'):
                h = (sh - 1) // 2 if rol == 'piso' else (sh + 1) // 2
                x = m - 2 * s - h - nu
                Dt = 2 * x - 3 * X
                if Dt != (D + 1 if rol == 'piso' else D - 1): falla('D~ cruzado', m, nombre, rol)
                i = par(m, s, h, nu)
                if i is None: falla('cruzado sin tipo', m, nombre, rol, (s, h, nu))
                if rol == 'piso' and i['k'] > Dt: falla('piso con exceso', m, nombre, (s, sh, nu, X, D))
                if rol == 'techo' and i['k'] > Dt:
                    if not (D == 0 and nu == 0 and i['tipo'] == 'U'): falla('techo malo raro', m, nombre, (s, sh, nu, X, D))
                    malos.append((s, sh))
                cuenta['cruzado'] += 1
        techos_malos[nombre] = set(malos)
    for (sA, shA) in techos_malos['A']:
        for (sB, shB) in techos_malos['B']:
            eA = (sA - 1, (shA + 1) // 2, 0); eB = (sB + 1, (shB - 1) // 2, 0)
            iA, iB = par(m, *eA), par(m, *eB)
            if not (iA and iB and iA['tipo'] == 'Z' and iB['tipo'] == 'Z'): falla('arreglo cruzado', m, (sA, shA), (sB, shB))
            cuenta['doble falla'] += 1


if __name__ == '__main__':
    M1max = int(sys.argv[1]); M2max = int(sys.argv[2])
    for m in range(3, M1max + 1):
        lema_tipos(m); lema_transferencia(m); lema_M(m)
        if m <= 30:
            lema_fusion(m)
        print('m', m, 'pares ok', dict(cuenta), flush=True)
    for m in range(3, M2max + 1):
        lema_desperdicio_y_cruzados(m)
        print('m', m, 'puntos ok', dict(cuenta), flush=True)
    print('TODO OK')
