# Prueba exacta (aritmética racional pura, certificados de Farkas, cero coma flotante
# en la verificación) de que el calendario st16 de 16 puntos (3 libres y 13 cabezas)
# viola la posición general formal para TODA terna de ápices libres (c_0, c_1, c_2) in (R^2)^3
# en el régimen infinitesimal decreciente T_3 >> T_4 >> ... >> T_15 > 0.
#
# Uso:
#   python3 certifica_st16_r6.py            genera el certificado y lo verifica sin scipy
#   python3 certifica_st16_r6.py verify     solo verifica el certificado guardado (sin scipy)
import json, sys, time
from fractions import Fraction as F

ST16 = [
    ('L',), ('L',), ('L',),
    ('C', 0, 1), ('C', 2, 3), ('C', 0, 4), ('C', 2, 5), ('C', 4, 6),
    ('C', 3, 7), ('C', 4, 8), ('C', 7, 9), ('C', 2, 10),
    ('C', 0, 2), ('C', 7, 12), ('C', 3, 6), ('C', 0, 14),
]

PATTERNS = [
    ( 1, -1,  1),
    (-1,  1, -1),
    ( 1,  1, -1),
    ( 1,  1,  1),
    (-1, -1,  1),
    (-1, -1, -1),
]

def add_v(a, b, s=1):
    lin = tuple(a[0][k] + s * b[0][k] for k in range(4))
    td = dict(a[1])
    for k, val in b[1].items():
        nv = td.get(k, 0) + s * val
        if nv:
            td[k] = nv
        elif k in td:
            del td[k]
    return (lin, td)

def apply_pat(Xp, Yp, Xq, Yq, idx, pat):
    sgx, sgy, sgd = pat
    dx = add_v(Xq, Xp, -1)
    if sgx > 0 and sgy < 0:
        nx = add_v(Xp, ((0, 0, 0, 0), {idx: -1}))
        ny = add_v(Yq, ((0, 0, 0, 0), {idx: -1}))
    elif sgy > 0 and sgx < 0:
        nx = add_v(Xq, ((0, 0, 0, 0), {idx: -1}))
        ny = add_v(Yp, ((0, 0, 0, 0), {idx: -1}))
    elif sgx > 0 and sgy > 0 and sgd < 0:
        nx = add_v(Xq, ((0, 0, 0, 0), {idx: 1}))
        ny = add_v(Yp, dx, 1)
    elif sgx > 0 and sgy > 0 and sgd > 0:
        nx = add_v(add_v(Xp, Yp, -1), Yq, 1)
        ny = add_v(Yq, ((0, 0, 0, 0), {idx: 1}))
    elif sgx < 0 and sgd > 0:
        nx = add_v(Xp, ((0, 0, 0, 0), {idx: 1}))
        ny = add_v(Yq, dx, -1)
    elif sgy < 0 and sgd < 0:
        nx = add_v(add_v(Xq, Yq, -1), Yp, 1)
        ny = add_v(Yp, ((0, 0, 0, 0), {idx: 1}))
    else:
        raise ValueError(f'patrón inválido: {pat}')
    return nx, ny

def in_span_coeffs(vec, eqs):
    """Exacto con Fraction: devuelve mu tal que sum(mu_j * eqs[j]) == vec, o None."""
    if all(x == 0 for x in vec):
        return [F(0)] * len(eqs)
    if not eqs:
        return None
    m = len(eqs)
    aug = [[F(eqs[j][i]) for j in range(m)] + [F(vec[i])] for i in range(4)]
    pivots = []
    row = 0
    for col in range(m):
        piv = None
        for r in range(row, 4):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        aug[row], aug[piv] = aug[piv], aug[row]
        inv = F(1, aug[row][col])
        aug[row] = [x * inv for x in aug[row]]
        for r in range(4):
            if r != row and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[row][c] for c in range(m + 1)]
        pivots.append((row, col))
        row += 1
    for r in range(row, 4):
        if aug[r][m] != 0:
            return None
    mu = [F(0)] * m
    for r, col in pivots:
        mu[col] = aug[r][m]
    for i in range(4):
        assert sum(mu[j] * eqs[j][i] for j in range(m)) == vec[i]
    return mu

def frac_to_pair(x):
    return [x.numerator, x.denominator]

def pair_to_frac(p):
    return F(p[0], p[1])

def verify_farkas(ineqs, eqs, lam_pairs, mu_pairs):
    """Verificación pura con enteros/racionales (sin scipy):
       lam >= 0, lam != 0, y sum(lam_i * ineqs[i]) + sum(mu_j * eqs[j]) == 0."""
    lam = [pair_to_frac(p) for p in lam_pairs]
    mu = [pair_to_frac(p) for p in mu_pairs]
    if len(lam) != len(ineqs) or len(mu) != len(eqs):
        return False
    if not all(l >= 0 for l in lam) or not any(l > 0 for l in lam):
        return False
    for r in range(4):
        s = sum(lam[j] * ineqs[j][r] for j in range(len(ineqs))) + \
            sum(mu[j] * eqs[j][r] for j in range(len(eqs)))
        if s != 0:
            return False
    return True

def generate_certificate():
    """Usa scipy solo para buscar soportes de certificados de Farkas exactos."""
    import itertools
    import numpy as np
    from scipy.optimize import linprog

    def find_farkas_or_feasible(ineqs, eqs):
        m_i, m_e = len(ineqs), len(eqs)
        A_eq = np.zeros((5, m_i + m_e), dtype=float)
        for j in range(m_i):
            for r in range(4):
                A_eq[r, j] = ineqs[j][r]
            A_eq[4, j] = 1.0
        for j in range(m_e):
            for r in range(4):
                A_eq[r, m_i + j] = eqs[j][r]
        b_eq = np.array([0.0, 0.0, 0.0, 0.0, 1.0])
        bounds = [(0, None)] * m_i + [(None, None)] * m_e
        res = linprog(np.zeros(m_i + m_e), A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
        if not res.success:
            return True, None
        x = res.x
        supp = [j for j in range(m_i) if x[j] > 1e-9]

        def solve_exact(cand):
            k = len(cand)
            aug = []
            for r in range(4):
                aug.append([F(ineqs[j][r]) for j in cand] + [F(eqs[j][r]) for j in range(m_e)] + [F(0)])
            aug.append([F(1)] * k + [F(0)] * m_e + [F(1)])
            nc = k + m_e
            pivs = []
            row = 0
            for col in range(nc):
                piv = None
                for r in range(row, 5):
                    if aug[r][col] != 0:
                        piv = r
                        break
                if piv is None:
                    continue
                aug[row], aug[piv] = aug[piv], aug[row]
                inv = F(1, aug[row][col])
                aug[row] = [val * inv for val in aug[row]]
                for r in range(5):
                    if r != row and aug[r][col] != 0:
                        fac = aug[r][col]
                        aug[r] = [aug[r][c] - fac * aug[row][c] for c in range(nc + 1)]
                pivs.append((row, col))
                row += 1
            for r in range(row, 5):
                if aug[r][nc] != 0:
                    return None
            sol = [F(0)] * nc
            for r, col in pivs:
                sol[col] = aug[r][nc]
            lams, mus = sol[:k], sol[k:]
            if all(l >= 0 for l in lams) and sum(lams) > 0:
                full_lam = [F(0)] * m_i
                for idx_s, j in enumerate(cand):
                    full_lam[j] = lams[idx_s]
                return full_lam, mus
            return None

        cert = solve_exact(supp)
        if cert is None:
            for sz in range(1, min(6, len(supp) + 1)):
                for sub in itertools.combinations(supp, sz):
                    cert = solve_exact(list(sub))
                    if cert is not None:
                        break
                if cert is not None:
                    break
        assert cert is not None
        full_lam, mus = cert
        lp_pairs = [frac_to_pair(l) for l in full_lam]
        mp_pairs = [frac_to_pair(m) for m in mus]
        assert verify_farkas(ineqs, eqs, lp_pairs, mp_pairs)
        return False, (lp_pairs, mp_pairs)

    X0 = [((0, 0, 0, 0), {}), ((1, 0, 0, 0), {}), ((0, 0, 1, 0), {})]
    Y0 = [((0, 0, 0, 0), {}), ((0, 1, 0, 0), {}), ((0, 0, 0, 1), {})]
    init_ineqs = [(1, 0, 0, 0), (0, -1, 0, 0)]

    def build_node(step, X, Y, ineqs, eqs):
        assert step < len(ST16), 'Se encontró una cámara viva!'
        _, p, q = ST16[step]
        dx = add_v(X[q], X[p], -1)
        dy = add_v(Y[q], Y[p], -1)
        dd = add_v(dx, dy, -1)

        def choices(expr):
            if in_span_coeffs(expr[0], eqs) is not None:
                if not expr[1]:
                    return []
                k = min(expr[1])
                return [(1 if expr[1][k] > 0 else -1, None, None)]
            res = [(1, expr[0], None), (-1, tuple(-c for c in expr[0]), None)]
            if expr[1]:
                k = min(expr[1])
                res.append((1 if expr[1][k] > 0 else -1, None, expr[0]))
            return res

        cx, cy, cd = choices(dx), choices(dy), choices(dd)
        children = []
        for sgx, ix, ex in cx:
            for sgy, iy, ey in cy:
                for sgd, id_, ed in cd:
                    pat = (sgx, sgy, sgd)
                    if pat not in PATTERNS:
                        continue
                    ni = list(ineqs)
                    ne = list(eqs)
                    for v in (ix, iy, id_):
                        if v is not None and v not in ni:
                            ni.append(v)
                    for v in (ex, ey, ed):
                        if v is not None and in_span_coeffs(v, ne) is None:
                            ne.append(v)
                    feas, cert = find_farkas_or_feasible(ni, ne)
                    if not feas:
                        children.append({
                            'kind': 'farkas',
                            'pat': list(pat),
                            'lam': cert[0],
                            'mu': cert[1],
                        })
                        continue
                    # Chequear colisiones viejas mod ne
                    old_hit = None
                    for a in range(step):
                        for b in range(a + 1, step):
                            for tag, ex_ab in (
                                ('dx', add_v(X[a], X[b], -1)),
                                ('dy', add_v(Y[a], Y[b], -1)),
                                ('dxy', add_v(add_v(X[a], Y[a], -1), add_v(X[b], Y[b], -1), -1)),
                            ):
                                if not ex_ab[1]:
                                    mu = in_span_coeffs(ex_ab[0], ne)
                                    if mu is not None:
                                        old_hit = (a, b, tag, [frac_to_pair(m) for m in mu])
                                        break
                            if old_hit:
                                break
                        if old_hit:
                            break
                    if old_hit is not None:
                        children.append({
                            'kind': 'collision_old',
                            'pat': list(pat),
                            'a': old_hit[0], 'b': old_hit[1], 'tag': old_hit[2],
                            'mu': old_hit[3],
                        })
                        continue
                    nx, ny = apply_pat(X[p], Y[p], X[q], Y[q], step, pat)
                    nxy = add_v(nx, ny, -1)
                    hit = None
                    for a in range(step):
                        for tag, diff in (
                            ('dx', add_v(X[a], nx, -1)),
                            ('dy', add_v(Y[a], ny, -1)),
                            ('dxy', add_v(add_v(X[a], Y[a], -1), nxy, -1)),
                        ):
                            if not diff[1]:
                                mu = in_span_coeffs(diff[0], ne)
                                if mu is not None:
                                    hit = (a, step, tag, [frac_to_pair(m) for m in mu])
                                    break
                        if hit:
                            break
                    if hit is not None:
                        children.append({
                            'kind': 'collision',
                            'pat': list(pat),
                            'a': hit[0], 'b': hit[1], 'tag': hit[2],
                            'mu': hit[3],
                        })
                        continue
                    children.append({
                        'kind': 'branch',
                        'pat': list(pat),
                        'sub': build_node(step + 1, X + [nx], Y + [ny], ni, ne),
                    })
        return {'step': step, 'children': children}

    return build_node(3, X0, Y0, init_ineqs, [])

def verify_certificate(tree):
    """Verificador independiente 100% exacto (solo Fraction, sin scipy ni numpy).
       Comprueba exhaustividad de la partición del espacio y exactitud de cada hoja."""
    X0 = [((0, 0, 0, 0), {}), ((1, 0, 0, 0), {}), ((0, 0, 1, 0), {})]
    Y0 = [((0, 0, 0, 0), {}), ((0, 1, 0, 0), {}), ((0, 0, 0, 1), {})]
    init_ineqs = [(1, 0, 0, 0), (0, -1, 0, 0)]
    stats = {'farkas': 0, 'collision': 0, 'collision_old': 0, 'by_hit': {}}

    def check_node(node, step, X, Y, ineqs, eqs):
        assert node['step'] == step
        _, p, q = ST16[step]
        dx = add_v(X[q], X[p], -1)
        dy = add_v(Y[q], Y[p], -1)
        dd = add_v(dx, dy, -1)

        def choices(expr):
            if in_span_coeffs(expr[0], eqs) is not None:
                if not expr[1]:
                    return []
                k = min(expr[1])
                return [(1 if expr[1][k] > 0 else -1, None, None)]
            # Nota: si expr[1] es vacío, el muro expr[0].v = 0 anula expr y viola PG en (p,q).
            res = [(1, expr[0], None), (-1, tuple(-c for c in expr[0]), None)]
            if expr[1]:
                k = min(expr[1])
                res.append((1 if expr[1][k] > 0 else -1, None, expr[0]))
            return res

        cx, cy, cd = choices(dx), choices(dy), choices(dd)
        expected = []
        for sgx, ix, ex in cx:
            for sgy, iy, ey in cy:
                for sgd, id_, ed in cd:
                    pat = (sgx, sgy, sgd)
                    # Por identidad dd = dx - dy: (1,-1,-1) y (-1,1,1) son imposibles en todo cuerpo ordenado.
                    if pat not in PATTERNS:
                        continue
                    expected.append((pat, ix, iy, id_, ex, ey, ed))
        assert len(node['children']) == len(expected), \
            f'Cantidad de hijos incorrecta en paso {step}: {len(node["children"])} vs {len(expected)}'

        for child, (pat, ix, iy, id_, ex, ey, ed) in zip(node['children'], expected):
            assert tuple(child['pat']) == pat
            ni = list(ineqs)
            ne = list(eqs)
            for v in (ix, iy, id_):
                if v is not None and v not in ni:
                    ni.append(v)
            for v in (ex, ey, ed):
                if v is not None and in_span_coeffs(v, ne) is None:
                    ne.append(v)
            kind = child['kind']
            if kind == 'farkas':
                assert verify_farkas(ni, ne, child['lam'], child['mu']), \
                    f'Certificado de Farkas inválido en paso {step}'
                stats['farkas'] += 1
            elif kind == 'collision_old':
                a, b, tag = child['a'], child['b'], child['tag']
                assert 0 <= a < b < step
                if tag == 'dx':
                    diff = add_v(X[a], X[b], -1)
                elif tag == 'dy':
                    diff = add_v(Y[a], Y[b], -1)
                else:
                    assert tag == 'dxy'
                    diff = add_v(add_v(X[a], Y[a], -1), add_v(X[b], Y[b], -1), -1)
                assert not diff[1]
                mu = [pair_to_frac(pr) for pr in child['mu']]
                assert len(mu) == len(ne)
                for r in range(4):
                    assert sum(mu[j] * ne[j][r] for j in range(len(ne))) == diff[0][r]
                stats['collision_old'] += 1
                key = f'old:{tag}({a},{b})@{step}'
                stats['by_hit'][key] = stats['by_hit'].get(key, 0) + 1
            elif kind == 'collision':
                nx, ny = apply_pat(X[p], Y[p], X[q], Y[q], step, pat)
                a, b, tag = child['a'], child['b'], child['tag']
                assert 0 <= a < step and b == step
                if tag == 'dx':
                    diff = add_v(X[a], nx, -1)
                elif tag == 'dy':
                    diff = add_v(Y[a], ny, -1)
                else:
                    assert tag == 'dxy'
                    diff = add_v(add_v(X[a], Y[a], -1), add_v(nx, ny, -1), -1)
                assert not diff[1]
                mu = [pair_to_frac(pr) for pr in child['mu']]
                assert len(mu) == len(ne)
                for r in range(4):
                    assert sum(mu[j] * ne[j][r] for j in range(len(ne))) == diff[0][r]
                stats['collision'] += 1
                key = f'{tag}({a},{b})'
                stats['by_hit'][key] = stats['by_hit'].get(key, 0) + 1
            elif kind == 'branch':
                nx, ny = apply_pat(X[p], Y[p], X[q], Y[q], step, pat)
                check_node(child['sub'], step + 1, X + [nx], Y + [ny], ni, ne)
            else:
                raise ValueError(f'kind desconocido: {kind}')

    check_node(tree, 3, X0, Y0, init_ineqs, [])
    return stats

def main():
    cert_path = 'certificado_st16_r6.json'
    t0 = time.time()
    if len(sys.argv) >= 2 and sys.argv[1] == 'verify':
        tree = json.load(open(cert_path))
    else:
        tree = generate_certificate()
        with open(cert_path, 'w') as f:
            json.dump(tree, f)
        print(f'certificado guardado en {cert_path} ({time.time()-t0:.2f}s)', flush=True)
    t1 = time.time()
    stats = verify_certificate(tree)
    print(f'ok verificacion_exacta_r6: farkas={stats["farkas"]} '
          f'colisiones={stats["collision"]} colisiones_muro_viejo={stats["collision_old"]} '
          f'vivas=0 ({time.time()-t1:.2f}s)', flush=True)
    for k, v in sorted(stats['by_hit'].items(), key=lambda x: -x[1]):
        print(f'  {k}: {v}', flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())
