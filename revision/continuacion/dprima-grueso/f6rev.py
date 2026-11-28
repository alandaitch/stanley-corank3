# Teorema F6: construcción propia, escrita desde el texto de RESULTADO.md, sección 6.
import itertools
from geo import Esp

def candidatos_L0(E):
    U = [p for p in range(E.m) if E.w[p] == 1]
    if not U: return []
    return [L for L in E.lines if set(U) <= L]

def hipotesis(E, L0, exigir_C=True):
    if any(E.wl(L) > 6 for L in E.lines if L != L0): return False
    X = [p for p in range(E.m) if p not in L0]
    lam = lambda m: sum(1 for L in E.lines if L != L0 and E.wl(L) == m)
    C = lam(6) == 0 or lam(4) + lam(6) >= len(X)
    return C or not exigir_C

def construir(E, L0):
    """Devuelve (pisos, motivo). motivo='ok' o la causa de falla del voraz."""
    U = [p for p in L0 if E.w[p] == 1]; X = [p for p in range(E.m) if p not in L0]
    u0, a0, x = len(U), len(L0) - len(U), len(X)
    lam = lambda m: sum(1 for L in E.lines if L != L0 and E.wl(L) == m)
    Ecnt, F = lam(5), lam(6)
    R = {j: x - j + a0 for j in range(1, x + 1)}
    s = {}; f = {}; resto = Ecnt
    for j in range(1, x + 1):
        b = min(u0, R[j], u0 + R[j] - 2)
        s[j] = max(0, min(b, resto)); resto -= s[j]
    if resto: return None, "treses"
    resto = F
    for j in range(1, x + 1):
        f[j] = min((R[j] - s[j]) // 2, resto); resto -= f[j]
    if resto: return None, "cuatros"
    pisos = []
    for j in range(1, x + 1):
        t = R[j] - s[j] - 2 * f[j]
        comp = [4] * f[j] + [2] * t + [3] * s[j] + [1] * (u0 - s[j])
        if len(comp) < 2: return None, "partes"
        pisos.append((2, comp))
    return pisos, "ok"

def parabola(q, unidades, pg):
    """Parábola {(t,t^2)} de AG(2,q) más las q pendientes finitas. 'unidades': índices de pendientes."""
    F, pts, idx, lines = pg
    one = F.one
    X = [idx[(one, t, F.mul[t][t])] for t in range(q)]
    pend = [idx[(0, one, m)] for m in range(q)]
    sub = X + pend
    from geo import restringir
    B = restringir(sub, lines)
    w = [2] * q + [1 if m in unidades else 2 for m in range(q)]
    E = Esp(len(sub), B, w)
    L0 = frozenset(range(q, 2 * q))
    assert L0 in E.lines
    return E, L0
