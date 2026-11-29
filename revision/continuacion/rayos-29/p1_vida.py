"""Estrés del Lema 8 (vida) sin pedir (B), con perfiles abstractos densos y L rayo mayor.

La prueba usa sólo: Lema 5(a), 5(c), 5(d) y que las rondas anteriores terminaron.
Los perfiles cumplen 5(c) por filtro; 5(a) y 5(d) son numéricos para L mayor.
Uso: python3 p1_vida.py iteraciones semilla
"""
import sys, random
from math import comb
from p1_algT import datos, presupuesto_B

it_n, sem = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(sem)


def ok5c(otros, ext):
    k = sum(otros)
    for i in range(1, max(ext) - 1):
        B = sum(1 for l in ext if l >= i + 2)
        if sum(max(l - 1 - i, 0) for l in ext) - k > comb(B, 2) - i * B:
            return False
    return True


def vida(d):
    k, J = d["k"], d["J"]
    if J <= 0:
        return "sinJ"
    free = sorted(d["filas"], reverse=True)
    nu = [None] + [d["E"][i] for i in range(1, J + 1)]
    p = J
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            return "fin"
        for i in range(2, p + 1):
            if nu[i] > 0 and not nu[i - 1] > nu[i]:
                return "FALLA_VIDA"
        if len(free) <= p:
            return "sin_fp"
        fp = free[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        for i in range(1, q + 1):
            nu[i] -= u[i]
        if q > 0:
            free = free[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                for _ in range(2 if i == 1 else 1):
                    cand = [x for x in free if x >= nu[i]]
                    if not cand:
                        return "salida_sin_fila"
                    free.remove(min(cand))
                nu[i] = 0
        p = q
        if p == 0:
            return "fin"


st = {}
for _ in range(it_n):
    t = rng.randint(3, 14)
    gL = rng.randint(1, 14)
    otros = sorted([rng.randint(1, gL) for _ in range(t - 1)], reverse=True)
    g = [gL] + otros
    P = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
    ext, rest = [], P
    Hmax = rng.randint(3, t)
    for _ in range(rng.randint(0, 60 * t)):
        l = rng.randint(max(3, Hmax - 2), Hmax)
        if comb(l, 2) <= rest:
            ext.append(l)
            rest -= comb(l, 2)
    ext += [2] * rest
    if not ok5c(otros, ext):
        st["no5c"] = st.get("no5c", 0) + 1
        continue
    d = datos(gL, otros, ext)
    r = vida(d) + ("_B" if presupuesto_B(gL, otros, ext) else "_noB")
    st[r] = st.get(r, 0) + 1
    if r.startswith("FALLA"):
        print(r, (gL, otros, ext))
print(st)
