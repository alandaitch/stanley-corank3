"""Teorema R: n impar por reducción a n - 1 (TEOREMA_R.md).

Modo plano de DS′ (es = ew = 0). La columna libre F = n - 1 lleva c ternas arriba, v verticales y z ceros,
con 3c + 2v + z = m. Las n - 1 columnas restantes salen del Teorema P o del Teorema P+.

Hipótesis R para (n, m, H, C, V, V3) y F = (c, v, z):
  (F) c <= V3, v <= V y acc(F) >= min(floor(m/3), V3 - c)          (Lema de frente)
  (E) W >= max(0, Omin(n-1, m, V3 - c) - 2H), con W = Delta - z     (Lema E, empaque exacto)
Delta = nm - 4C - 2H - 2V - 3V3. Omin(N, m, T) = menor cantidad de cajas con resto impar al poner T treses
en N cajas de capacidad m (a lo sumo floor(m/3) por caja).

Uso:
  python3 reduccion_r.py residuo NS MMIN MMAX      # cuenta los vectores sin F admitida (el residuo)
  python3 reduccion_r.py construir NS MMIN MMAX    # además construye y verifica con TODA F admitida
  python3 reduccion_r.py residuo_ds NS MMIN MMAX   # resuelve el residuo con DS′ (z3) y, si falla, con DS″
NS es una lista de n impares >= 5 separados por comas.
"""
import sys
import collections
from ds_alineada import verificar  # noqa: E402  (fija las rutas)
from ds_prima import construir2
from barrido import factible
import p_mas as PM
import par_constructivo as PC

INF = 10 ** 9


# ---------- F y el Lema de frente ----------

def acc_F(c, v, z):
    """Acceso de F: menor b con la fila 3b nula; INF si no hay."""
    if v == 0:
        return c if z >= 1 else INF
    if v == 1:
        return c + 1 if z >= 2 else INF
    return c + 1


def admitidas(m, V, V3):
    """Toda F = (c, v, z) que cumple (F)."""
    fs = []
    for c in range(0, min(V3, m // 3) + 1):
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            z = m - 3 * c - 2 * v
            if acc_F(c, v, z) >= min(m // 3, V3 - c):
                fs.append((c, v, z))
    return fs


# ---------- Lema E: empaque ----------

def reparto3(N, m, T):
    """Reparte T treses en N cajas con la menor cantidad de restos impares. Devuelve la lista o None."""
    M3 = m // 3
    dp = [[INF] * (T + 1) for _ in range(N + 1)]
    el = [[None] * (T + 1) for _ in range(N + 1)]
    dp[0][0] = 0
    for i in range(N):
        for s in range(T + 1):
            if dp[i][s] >= INF:
                continue
            for t in range(0, min(M3, T - s) + 1):
                c = dp[i][s] + (m - 3 * t) % 2
                if c < dp[i + 1][s + t]:
                    dp[i + 1][s + t] = c
                    el[i + 1][s + t] = t
    if dp[N][T] >= INF:
        return None
    ts, s = [], T
    for i in range(N, 0, -1):
        t = el[i][s]
        ts.append(t)
        s -= t
    return ts[::-1]


def omin(N, m, T):
    ts = reparto3(N, m, T)
    return INF if ts is None else sum((m - 3 * t) % 2 for t in ts)


def hipotesis(n, m, H, C, V, V3, F):
    c, v, z = F
    N = n - 1
    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    om = omin(N, m, V3 - c)
    return om < INF and D - z >= max(0, om - 2 * H)


def empacar(N, m, A, B, T):
    """Cajas (unos, doses, treses), o None. Doses primero, unos al final."""
    if A + 2 * B + 3 * T > N * m:
        return None
    ts = reparto3(N, m, T)
    if ts is None:
        return None
    cap2 = [(m - 3 * t) // 2 for t in ts]
    if sum(cap2) < B:
        return None
    dos, b = [], B
    for cc in cap2:
        d = min(cc, b)
        dos.append(d)
        b -= d
    unos, a = [], A
    for t, d in zip(ts, dos):
        u = min(m - 3 * t - 2 * d, a)
        unos.append(u)
        a -= u
    if a:
        return None
    return list(zip(unos, dos, ts))


# ---------- construcción ----------

def perfil_P_mas(cajas, C2, Vr):
    """Puntos (k, h, v, x): los doses van primero a k (total C2) y luego a v."""
    pts, c = [], C2
    for u, d, t in cajas:
        k = min(d, c)
        c -= k
        pts.append((k, u, d - k, t))
    assert c == 0 and sum(p[2] for p in pts) == Vr
    return pts


def perfil_P(cajas, C2):
    """Puntos (k, x) para el Teorema P: k lo más parejo posible dentro de la capacidad de doses."""
    N = len(cajas)
    cap = [d for u, d, t in cajas]
    k = [0] * N
    for _ in range(C2):
        i = max(range(N), key=lambda j: cap[j] - k[j])
        assert cap[i] - k[i] > 0
        k[i] += 1
    return [(k[i], cajas[i][2]) for i in range(N)]


def solo_cuadrados(N, m, cajas, C2):
    """H = V = 0 en los pares y sin ternas: parejas por paridad de k, zonas de ceros."""
    ks = sorted((k for k, x in perfil_P(cajas, C2)), key=lambda k: k % 2)
    p = N // 2
    ss = [(ks[2 * i] + ks[2 * i + 1]) // 2 for i in range(p)]
    assert all(ks[2 * i] % 2 == ks[2 * i + 1] % 2 for i in range(p))
    cols = []
    for s in ss:
        E = m - 2 * s
        cols += [dict(ct=0, ga=0, v=0, z=E), dict(ct=0, ga=0, v=0, z=E)]
    return dict(n=N, m=m, s=ss, h=[0] * p, t=[0] * p, g=[0] * p,
                ct=[c['ct'] for c in cols], ga=[0] * N, c=[0] * N, v=[0] * N, z=[c['z'] for c in cols],
                es=0, ew=0, gl=0)


def construir(n, m, H, C, V, V3, F):
    """Solución de DS′ (modo plano) con la columna F. Lanza AssertionError si algo falla."""
    c, v, z = F
    N = n - 1
    Vr, T = V - v, V3 - c
    cajas = empacar(N, m, 2 * H, 2 * C + Vr, T)
    assert cajas is not None, 'empaque'
    if H + Vr >= 1:
        sol = PM.resolver(N, m, perfil_P_mas(cajas, 2 * C, Vr), verificar_celdas=False)
    elif T >= 1:
        sol = PC.resolver_perfil(N, m, perfil_P(cajas, 2 * C))
        assert sol is not None, 'Teorema P'
    else:
        sol = solo_cuadrados(N, m, cajas, 2 * C)
    s = dict(sol)
    for key in ('ct', 'ga', 'c', 'v', 'z'):
        s[key] = list(sol[key])
    s['n'] = n
    s['ct'].append(c)
    s['ga'].append(0)
    s['c'].append(c)
    s['v'].append(v)
    s['z'].append(z)
    s['es'] = s['ew'] = s['gl'] = 0
    verificar(construir2(s), n, m, H, C, V, V3, s)
    return s


# ---------- residuo: DS′ con z3 y, si falla, DS″ ----------

def resolver_ds(n, m, H, C, V, V3):
    from ds_prima import resolver2
    from bandas import resolver3, construir3, verificar3
    s1 = resolver2(n, m, H, C, V, V3, 300)
    if isinstance(s1, dict):
        verificar(construir2(s1), n, m, H, C, V, V3, s1)
        return 'resuelto por DS′'
    s2 = resolver3(n, m, H, C, V, V3, tope=900)
    if not isinstance(s2, dict):
        print('FALLA DS″', (n, m, H, C, V, V3), 'DS′', s1, 'DS″', s2, flush=True)
        return 'FALLA DS″'
    verificar3(construir3(s2), s2, H, C, V, V3)
    print('   DS″', (n, m, H, C, V, V3), 'DS′', s1, 'bandas', s2.get('b'), 'U', s2.get('U'), flush=True)
    return 'resuelto por DS″'


# ---------- recorrido ----------

def recorrer(modo, ns, m0, m1):
    for n in ns:
        assert n % 2 == 1 and n >= 5
        p = n // 2
        for m in range(m0, m1 + 1):
            mu = m // 2
            est = collections.Counter()
            resid = []
            for C in range(1, p * m + 1):
                for H in range(0, p * m + 1):
                    for V in range(0, n * mu + 1):
                        for V3 in range(1, n * m // 3 + 1):
                            D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                            if D < 0:
                                break
                            if not factible(n, m, H, C, V, V3):
                                continue
                            est['vectores'] += 1
                            fs = [F for F in admitidas(m, V, V3) if hipotesis(n, m, H, C, V, V3, F)]
                            if not fs:
                                sat = m % 2 == 1 and C >= p * mu - 1
                                clase = 'saturado' if sat else ('holgura <= 1' if D <= 1 else 'OTRO')
                                est['residuo ' + clase] += 1
                                resid.append((n, m, H, C, V, V3, D))
                                if clase == 'OTRO':
                                    print('RESIDUO OTRO', (n, m, H, C, V, V3), 'D', D, flush=True)
                                if modo == 'residuo_ds':
                                    est[resolver_ds(n, m, H, C, V, V3)] += 1
                                continue
                            est['con hipótesis R'] += 1
                            if modo == 'construir':
                                for F in fs:
                                    try:
                                        construir(n, m, H, C, V, V3, F)
                                        est['F construida'] += 1
                                    except (AssertionError, PM.Falla, PC.Falla) as e:
                                        est['F FALLA'] += 1
                                        print('FALLA', (n, m, H, C, V, V3), F, repr(e)[:80], flush=True)
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
            for r in resid:
                print('   residuo', r, flush=True)


if __name__ == '__main__':
    recorrer(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
