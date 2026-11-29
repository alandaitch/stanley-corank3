"""Teorema 10 de punta a punta en subconjuntos de PG(2,5) y PG(2,3) con 10 a 13 puntos.

(B) con L rayo mayor -> T -> Lema 4 -> Teorema 1 -> ideal verificado contra h para a en {1,2,3,W}.
Uso: python3 p1_pgfull.py iteraciones semilla
"""
import sys, random
from p1_lib import *
from p1_algT import *

it_n, sem = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(sem)
planos = [pg_puntos(5), pg_puntos(3)]
st = dict(probados=0, conB=0, ideal_ok=0, ideal_mal=0, T_falla=0)
for _ in range(it_n):
    M, rect = rng.choice(planos)
    m0 = rng.randint(10, min(13, M))
    m, rs = subespacio(M, rect, rng.sample(range(M), m0))
    if any(len(L) == m for L in rs) or not es_espacio(m, rs):
        continue
    p = rng.randrange(m)
    rayos = [R for R in rs if p in R]
    L = max(rayos, key=len)
    gL, otros, ext = perfil(m, rs, p, L)
    st["probados"] += 1
    if not presupuesto_B(gL, otros, ext):
        continue
    st["conB"] += 1
    d = datos(gL, otros, ext)
    ok, cad, info = algoritmo_T(d)
    if not ok:
        st["T_falla"] += 1
        print("T FALLA CON B", (gL, otros, ext), info)
        continue
    pared = lema4(d, cad, rng) if d["J"] > 0 else [[1] * d["Hs"][s] for s in range(1, d["k"] + 1)]
    assert controlar_pared(d, ext, pared) is None
    W = m - 1
    for a in sorted({1, 2, 3, W}):
        pila = [pared[s] + [a + d["j"][s + 1]] for s in range(d["k"])]
        okv, msg = verificar_pila(m, rs, p, a, pila)
        st["ideal_ok" if okv else "ideal_mal"] += 1
        if not okv:
            print("IDEAL", m, p, a, msg)
print(st)
