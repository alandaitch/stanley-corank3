"""Estrés de la Proposición 9 (Lemas 7 y 8) con perfiles numéricos y geométricos.

Modo 'abs': perfiles abstractos que cumplen sólo lo que usan las pruebas:
  g_L >= g_i (rayo mayor); exteriores de tamaño 2..t; sum C(l,2) = sum_{i<j} g_i g_j;
  Lema 5(c) para todo i. Si (B) vale y T falla, la prueba usa algo más o tiene un hueco.
Modo 'pg': subconjuntos al azar de PG(2,q), q en {5,7}; L rayo mayor por p.
Uso: python3 p1_estres.py modo iteraciones semilla
"""
import sys, random
from math import comb
from p1_algT import *
from p1_lib import pg_puntos, subespacio, perfil

modo, iters, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(sem)


def cumple_5c(otros, ext):
    k = sum(otros)
    H = max(ext)
    for i in range(1, H - 1):
        B = sum(1 for l in ext if l >= i + 2)
        Ei = sum(max(l - 1 - i, 0) for l in ext)
        if Ei - k > comb(B, 2) - i * B:
            return False
    return True


def perfil_abs():
    t = rng.randint(3, 12)
    gL = rng.randint(1, 12)
    otros = sorted([rng.randint(1, gL) for _ in range(t - 1)], reverse=True)
    g = [gL] + otros
    P = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
    ext = []
    rest = P
    Hmax = rng.randint(2, t)
    nb = rng.randint(0, 3 * t) if modo == "abs" else rng.randint(0, 40 * t)
    for _ in range(nb):
        if Hmax < 3:
            l = 2
        elif modo == "abs":
            l = rng.randint(3, Hmax)
        else:
            l = rng.randint(max(3, Hmax - 1), Hmax)
        if comb(l, 2) <= rest:
            ext.append(l)
            rest -= comb(l, 2)
    ext += [2] * rest
    return gL, otros, sorted(ext, reverse=True)


st = dict(perfiles=0, B=0, B_falla=0, T_falla_sinB=0, cad_mal=0, pared_mal=0)
if modo == "pg":
    planos = {q: pg_puntos(q) for q in (5, 7)}
for it in range(iters):
    if modo in ("abs", "denso"):
        gL, otros, ext = perfil_abs()
        if not ext or not cumple_5c(otros, ext):
            continue
    else:
        q = rng.choice((5, 7))
        M, rect = planos[q]
        keep = rng.sample(range(M), rng.randint(8, M))
        m, rs = subespacio(M, rect, keep)
        if any(len(L) == m for L in rs):
            continue
        p = rng.randrange(m)
        rayos = [R for R in rs if p in R]
        L = max(rayos, key=len)
        gL, otros, ext = perfil(m, rs, p, L)
        if len(otros) == 0:
            continue
    st["perfiles"] += 1
    d = datos(gL, otros, ext)
    B = presupuesto_B(gL, otros, ext)
    st["B"] += B
    if B:
        J = max(d["J"], 0)
        marg = d["e"] - (d["k"] // 2 + comb(J, 2) + J * max(otros))
        st["marg0"] = st.get("marg0", 0) + (marg <= 2)
    ok, cad, info = algoritmo_T(d)
    if not ok:
        if B:
            st["B_falla"] += 1
            print("B VALE Y T FALLA", (gL, otros, ext), info, flush=True)
        else:
            st["T_falla_sinB"] += 1
        continue
    if d["J"] > 0:
        e = controlar_cadenas(d, cad)
        if e:
            st["cad_mal"] += 1
            print("CADENAS", (gL, otros, ext), e)
            continue
        pared = lema4(d, cad, rng)
        e2 = controlar_pared(d, ext, pared)
        if e2:
            st["pared_mal"] += 1
            print("PARED", (gL, otros, ext), e2)
print(modo, st)
