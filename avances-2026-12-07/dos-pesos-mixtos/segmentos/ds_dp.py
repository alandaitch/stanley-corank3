"""Solver exacto de DS′ por programación dinámica sobre los pares (n impar).

Sigue el modelo de ds_prima.resolver2 celda por celda. Cada par elige
(s, h, t, g) y el contenido de sus dos zonas. La regla de enfrentamiento
solo mira columnas vecinas: el estado guarda las filas con 2a de la última R.
Con smin se limita s >= smin en cada par. En la familia saturada
(C >= p*mu - 1) toda solución tiene s >= mu - 2: con smin = mu - 2 el
solver sigue siendo exacto.

Uso: python3 ds_dp.py n,m,H,C,V,V3
"""
import sys


def contenidos(E, ga):
    """(ct, v, z) con 3ct + 2v + z + 3ga = E."""
    res = []
    r = E - 3 * ga
    if r < 0:
        return res
    for ct in range(r // 3 + 1):
        for v in range((r - 3 * ct) // 2 + 1):
            res.append((ct, v, r - 3 * ct - 2 * v))
    return res


def llenar(col, hasta, ct, v, z, ga):
    i = 0
    for _ in range(ct):
        col[i], col[i + 1], col[i + 2] = 2, 1, 0
        i += 3
    for _ in range(v):
        col[i], col[i + 1] = 1, 0
        i += 2
    i += z
    if ga:
        if i + 3 != hasta or col[i + 1] != 1 or col[i + 2] != 0:
            return False
        col[i] = 2
        i += 3
    return i == hasta


def pares(m, smin, ultimo, modo):
    """Configuraciones de un par: (s, h, t, g, cl, cr, L, R)."""
    out = []
    for s in range(max(smin, 0), m // 2 + 1):
        for h in range(0, m - 2 * s + 1):
            for t in (0, 1):
                if t > h:
                    continue
                for g in (0, 1):
                    if g + t > 1 or g > s:
                        continue
                    seg = 2 * s + h
                    if ultimo and modo == 'es' and not (s >= 1 and h == t and (g == 0 or s >= 2)):
                        continue
                    if ultimo and modo == 'ew':
                        if seg < 1 or not (h - t >= 1 or (s == 0 and h >= 1)):
                            continue
                    l = m - seg
                    ER = l + t + 2 * g
                    if ultimo and modo == 'ew' and seg == 1 and t == 1:
                        ER -= 1
                    pal = ['H'] * t + ['S'] * s + ['H'] * (h - t)
                    for cl in contenidos(l, 0):
                        for cr in contenidos(ER, g):
                            L, R = [0] * m, [0] * m
                            i = l
                            for e in pal:
                                if e == 'H':
                                    L[i], R[i] = 3, 0
                                    i += 1
                                else:
                                    L[i], L[i + 1], R[i], R[i + 1] = 4, 3, 1, 0
                                    i += 2
                            if ultimo and modo == 'es':
                                R[m - 2], R[m - 1] = 4, 3
                            if ultimo and modo == 'ew':
                                R[m - 1] = 3
                            if not llenar(L, l, *cl, 0) or not llenar(R, ER, *cr, g):
                                continue
                            if any(L[r] == 2 and R[r] == 0 for r in range(m)):
                                continue
                            out.append((s, h, t, g, cl, cr, tuple(L), tuple(R)))
    return out


def libres(m, modo):
    out = []
    E0 = m - 2 if modo == 'es' else m
    for gl in ((0, 1) if modo == 'es' else (0,)):
        E = E0 + 2 * gl
        for c in contenidos(E, gl):
            if gl and (c[1] or c[2]):
                continue
            F = [0] * m
            if modo == 'es':
                F[m - 2], F[m - 1] = 1, 0
            if not llenar(F, E, *c, gl):
                continue
            out.append((gl, c, tuple(F)))
    return out


def resolver(n, m, H, C, V, V3, smin=0, modos=('es', 'plano', 'ew')):
    """Devuelve (modo, lista de pares, libre) o None. Solo n impar."""
    p = n // 2
    assert n % 2 == 1 and p >= 1
    for modo in modos:
        es, ew = int(modo == 'es'), int(modo == 'ew')
        comunes = pares(m, smin, False, modo)
        ult = pares(m, smin, True, modo)
        Fs = libres(m, modo)
        # estado: (S, Hh, T, NV, R2a) -> camino
        est = {(0, 0, 0, 0, frozenset()): ()}
        for k in range(p):
            cfg = ult if k == p - 1 else comunes
            nuevo = {}
            for (S, Hh, T, NV, R2a), cam in est.items():
                for c in cfg:
                    s, h, t, g, cl, cr, L, R = c
                    S2, H2 = S + s, Hh + h
                    T2 = T + cl[0] + cr[0] + g
                    NV2 = NV + cl[1] + cr[1] - g
                    if S2 + es > C or H2 + ew > H or T2 > V3:
                        continue
                    if any(L[r] == 0 for r in R2a):
                        continue
                    clave = (S2, H2, T2, NV2, frozenset(r for r in range(m) if R[r] == 2))
                    if clave not in nuevo:
                        nuevo[clave] = cam + (c,)
            est = nuevo
        for (S, Hh, T, NV, R2a), cam in est.items():
            if S + es != C or Hh + ew != H:
                continue
            for gl, cF, F in Fs:
                if T + cF[0] + gl != V3 or NV + cF[1] != V + es + gl:
                    continue
                if any(F[r] == 0 for r in R2a):
                    continue
                return modo, cam, (gl, cF, F)
    return None


def grilla(n, m, res):
    modo, cam, (gl, cF, F) = res
    P = []
    cs = []
    for c in cam:
        P += [list(c[6]), list(c[7])]
        cs += [c[4][0], c[5][0] + c[3]]
    P.append(list(F))
    cs.append(cF[0] + gl)
    return P, dict(c=cs, es=int(modo == 'es'), ew=int(modo == 'ew'))


if __name__ == '__main__':
    from ds_alineada import verificar
    v = tuple(map(int, sys.argv[1].split(',')))
    r = resolver(*v)
    print(v, r and r[0])
    if r:
        P, sol = grilla(v[0], v[1], r)
        verificar(P, *v, sol)
        for i in range(v[1]):
            print(' '.join('0a2wW'[P[j][i]] for j in range(v[0])))
