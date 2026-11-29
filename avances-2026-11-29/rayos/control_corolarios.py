"""Control de los Corolarios 18 y 19 (RESULTADO.md) contra el verificador de condiciones (D) y (E).

Para cada perfil: si vale la hipotesis numerica del corolario, el plan del corolario debe pasar `condiciones`.
Tambien controla que la primera cadena de D'(Q) tenga etiquetas min(k, R_i) (Lema 16).
Uso: python3 control_corolarios.py mmax
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import pegado as P
import mixto as M


def primera_cadena(K, k, sec):
    """Etiquetas min(k, R_i) y la primera cadena real de D'."""
    J = max(sec) - 2 if sec else 0
    Rs = [sum(max(0, l - 1 - i) for l in sec) for i in range(1, J + 1)]
    formula = [min(k, x) for x in Rs]
    chs, dem = P.cadenas_simple(K, k, sec)
    real = chs[0] if chs else []
    return formula, real, Rs


def lam_de(ch, k):
    return [(1 + sum(1 for lab in ch if lab >= s)) if (ch and ch[0] >= s) else 1 for s in range(1, k + 1)]


def cor18(rayos, exts):
    """Devuelve (hipotesis, plan_ok) o None si no aplica."""
    g = sorted(rayos, reverse=True)
    H = max(exts)
    W = sum(g)
    if not (g[0] >= H >= 3):
        return None
    k = W - g[0]
    otros = g[1:]
    hip = True
    for i in range(1, H - 2):
        n = sum(1 for x in otros if x >= i + 2)
        E = sum(max(0, l - 1 - i) for l in exts)
        z = sum(max(0, x - (i + 1)) for x in otros)
        if not (E >= (i + 1) * (n - 1) or z + E >= k):
            hip = False
    sec = sorted([x for x in otros if x >= 2] + list(exts), reverse=True)
    formula, real, Rs = primera_cadena(g[0], k, sec)
    assert formula == real, (formula, real)
    js = M.torre_mixta(otros, (), H - 1)
    ok = M.condiciones(js, lam_de(real, k), k)
    return hip, ok


def cor19(rayos, exts):
    g = sorted(rayos, reverse=True)
    ex = sorted(exts, reverse=True)
    H = ex[0]
    W = sum(g)
    if not (H >= g[0] and H >= 3):
        return None
    H2 = ex[1] if len(ex) > 1 else 2
    k = W - H
    sec = sorted([x for x in g if x >= 2] + ex[1:], reverse=True)
    formula, real, Rs = primera_cadena(H, k, sec)
    assert formula == real, (formula, real)
    alguna_hip = False
    for gf in sorted(set(g)):
        T = list(g)
        T.remove(gf)
        if not T:
            continue
        theta = max(2, H2 - 1, gf - 1)
        hip = True
        for i in range(1, theta - 1):
            n = sum(1 for x in T if x >= i + 2)
            Ep = sum(max(0, l - 1 - i) for l in ex[1:])
            Ri = Rs[i - 1] if i - 1 < len(Rs) else 0
            if not (max(0, gf - 1 - i) + Ep >= (i + 1) * (n - 1) or Ri >= k):
                hip = False
        js = M.torre_mixta(T, (), theta)
        ok = M.condiciones(js, lam_de(real, k), k)
        if hip:
            alguna_hip = True
            assert ok, ("Corolario 19 falla", g, Counter(ex), gf, theta)
    return alguna_hip, None


if __name__ == "__main__":
    mmax = int(sys.argv[1])
    cuenta = Counter()
    perfiles = set()
    for m in range(4, mmax + 1):
        for rectas in R.catalogo(m):
            for p in range(m):
                rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
                exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
                perfiles.add((rayos, exts))
    rng = Random(11)
    for it in range(60):
        q = rng.choice((4, 5, 7, 8))
        m, rectas = G.plano_proyectivo(q)
        t = rng.randint(8, min(m, 45))
        m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
        if G.no_colineal(m2, r2):
            for p in range(m2):
                rayos = tuple(sorted((len(L) - 1 for L in r2 if p in L), reverse=True))
                exts = tuple(sorted((len(L) for L in r2 if p not in L), reverse=True))
                perfiles.add((rayos, exts))
    for rayos, exts in perfiles:
        W = sum(rayos)
        if max([x for x in rayos if x >= 2] + list(exts)) == W:
            cuenta["colineal"] += 1
            continue
        H = max(exts)
        if H <= 3:
            cuenta["exteriores de hasta 3 puntos"] += 1
        a = cor18(rayos, exts)
        b = cor19(rayos, exts)
        if a is not None:
            hip, ok = a
            if hip:
                assert ok, ("Corolario 18 falla", rayos, Counter(exts))
            cuenta[("cor18", hip)] += 1
        if b is not None:
            cuenta[("cor19", b[0])] += 1
        cubre = (a is not None and a[0]) or (b is not None and b[0]) or H <= 2
        cuenta["cubierto por 18 o 19 o H<=2" if cubre else "no cubierto por los corolarios"] += 1
    print("perfiles %d | %s" % (len(perfiles), dict(sorted((str(k), v) for k, v in cuenta.items()))))
