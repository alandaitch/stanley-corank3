"""Solver exacto propio de DS′ por programación dinámica sobre los pares (n impar).

Escrito desde SEGMENTOS.md §2 y la semántica de ds_prima.resolver2. No usa segmentos/ds_dp.py.
Cada par elige (s, h, t, g) y el contenido de sus dos zonas. La regla de enfrentamiento mira
solo columnas vecinas: el estado guarda las filas con 2a de la última R.
Con smin se pide s >= smin en cada par. En la familia saturada, smin = mu - 2 es exacto:
la suma de los s vale C - es >= p mu - 2 y cada s vale a lo sumo mu.
"""
from functools import lru_cache
import nucleo as N


def contenidos(E, colgante):
    """Toda (ct, v, z, ga) con 3 ct + 2 v + z + 3 ga = E."""
    res = []
    ga = 1 if colgante else 0
    resto = E - 3 * ga
    if resto < 0:
        return res
    for ct in range(resto // 3 + 1):
        for v in range((resto - 3 * ct) // 2 + 1):
            res.append((ct, v, resto - 3 * ct - 2 * v, ga))
    return res


def columnas_par(m, s, h, t, g, cL, cR, modo):
    """Columnas L y R de un par; modo None (par interior o modo plano), 'es' o 'ew' (último par)."""
    seg = 2 * s + h
    top = m - seg
    L, R = [None] * m, [None] * m
    i = top
    for e in ['H'] * t + ['S'] * s + ['H'] * (h - t):
        if e == 'H':
            L[i], R[i] = 3, 0
            i += 1
        else:
            L[i], L[i + 1], R[i], R[i + 1] = 4, 3, 1, 0
            i += 2
    EL, ER = top, top + t + 2 * g
    if modo == 'ew' and seg == 1 and t == 1:
        ER -= 1
    if modo == 'es':
        R[m - 2], R[m - 1] = 4, 3
    if modo == 'ew':
        R[m - 1] = 3
    zl, zr = N.zona(*cL), N.zona(*cR)
    if len(zl) != EL or len(zr) != ER:
        return None
    if cR[3] and not (ER >= 3 and R[ER - 2] == 1 and R[ER - 1] == 0):
        return None
    L[:EL] = zl
    R[:ER] = zr
    if None in L or None in R:
        return None
    return L, R


@lru_cache(maxsize=None)
def opciones(m, smin, modo):
    """Opciones de un par: (s, h, t, g, cL, cR, nnL, dosR, ds, dh, dtern, dvg)."""
    mu = m // 2
    res = []
    for s in range(smin, mu + 1):
        for h in range(0, m - 2 * s + 1):
            for t in (0, 1):
                for g in (0, 1):
                    if t > h or g + t > 1 or g > s:
                        continue
                    seg = 2 * s + h
                    if modo == 'es' and not (s >= 1 and h == t):
                        continue
                    if modo == 'es' and g == 1 and s < 2:
                        continue
                    if modo == 'ew' and not (seg >= 1 and (h - t >= 1 or (s == 0 and h >= 1))):
                        continue
                    EL = m - seg
                    ER = EL + t + 2 * g - (1 if (modo == 'ew' and seg == 1 and t == 1) else 0)
                    for cL in contenidos(EL, False):
                        for cR in contenidos(ER, g == 1):
                            cols = columnas_par(m, s, h, t, g, cL, cR, modo)
                            if cols is None:
                                continue
                            L, R = cols
                            if not N.filas_2a(L) <= N.no_nulas(R):
                                continue    # enfrentamiento dentro del par
                            res.append((s, h, t, g, cL, cR, frozenset(N.no_nulas(L)),
                                        frozenset(N.filas_2a(R)), s, h, cL[0] + cR[0] + g, cL[1] + cR[1] - g))
    return tuple(res)


def libres(m, modo):
    """Opciones de la columna libre: (ct, v, z, gl, no_nulas)."""
    res = []
    if modo == 'es':
        for gl in (0, 1):
            E = m - 2 + 2 * gl
            for c in contenidos(E, gl == 1):
                if gl and (c[1] or c[2]):
                    continue
                col = [None] * m
                col[m - 2], col[m - 1] = 1, 0
                z = N.zona(*c)
                if gl and not (col[E - 2] == 1 and col[E - 1] == 0):
                    continue
                col[:E] = z
                res.append((c[0], c[1], c[2], gl, frozenset(N.no_nulas(col))))
    else:
        for c in contenidos(m, False):
            col = N.zona(*c)
            res.append((c[0], c[1], c[2], 0, frozenset(N.no_nulas(col))))
    return res


def resolver(n, m, H, C, V, V3, smin=0, modos=('es', 'plano', 'ew')):
    """Devuelve una solución de DS′ (dict como ds_prima.resolver2) o None."""
    p, eps = divmod(n, 2)
    assert eps == 1 and p >= 1
    for modo in modos:
        es, ew = int(modo == 'es'), int(modo == 'ew')
        mu_last = None if modo == 'plano' else modo
        Cp, Hp = C - es, H - ew
        if Cp < 0 or Hp < 0:
            continue
        mu = m // 2
        # capa a capa
        capa = {(0, 0, 0, 0, frozenset()): None}
        historia = []
        for k in range(p):
            ops = opciones(m, smin, mu_last if k == p - 1 else None)
            quedan = p - 1 - k
            nueva = {}
            for est in capa:
                S, Hh, Tn, Vg, dosR = est
                for op in ops:
                    s, h, t, g, cL, cR, nnL, dR, ds, dh, dt, dv = op
                    if not dosR <= nnL:
                        continue
                    S2, H2, T2, V2 = S + ds, Hh + dh, Tn + dt, Vg + dv
                    # cada par baja v - g a lo sumo en 1; la columna libre suma v >= 0
                    if S2 > Cp or S2 + quedan * mu < Cp or H2 > Hp or T2 > V3 or V2 - quedan > V + 2 * es:
                        continue
                    clave = (S2, H2, T2, V2, dR)
                    if clave not in nueva:
                        nueva[clave] = (est, op)
            historia.append(nueva)
            capa = nueva
        for est in capa:
            S, Hh, Tn, Vg, dosR = est
            if S != Cp or Hh != Hp:
                continue
            for (ct, v, z, gl, nnF) in libres(m, modo):
                if not dosR <= nnF:
                    continue
                if Tn + ct + gl != V3 or Vg + v != V + es + gl:
                    continue
                # reconstrucción
                ops, e = [], est
                for k in range(p - 1, -1, -1):
                    prev, op = historia[k][e]
                    ops.append(op)
                    e = prev
                ops.reverse()
                sol = dict(n=n, m=m, s=[], h=[], t=[], g=[], ct=[], ga=[], v=[], z=[], es=es, ew=ew, gl=gl)
                for op in ops:
                    s, h, t, g, cL, cR = op[:6]
                    for key, x in zip(('s', 'h', 't', 'g'), (s, h, t, g)):
                        sol[key].append(x)
                    for c in (cL, cR):
                        for key, x in zip(('ct', 'v', 'z', 'ga'), c):
                            sol[key].append(x)
                for key, x in zip(('ct', 'v', 'z', 'ga'), (ct, v, z, gl)):
                    sol[key].append(x)
                sol['c'] = [a + b for a, b in zip(sol['ct'], sol['ga'])]
                return sol
    return None


def resolver_saturado(n, m, H, C, V, V3):
    mu = m // 2
    return resolver(n, m, H, C, V, V3, smin=max(0, mu - 2))


def resolver_delta(n, m, H, C, V, V3):
    """Solver exacto con delta libre. Con la cadena, los déficits suman delta, luego s >= mu - delta.
    Sin la cadena suman delta - 1. Así smin = max(0, mu - delta) es exacto en los tres modos."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    return resolver(n, m, H, C, V, V3, smin=max(0, mu - delta))
