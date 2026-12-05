"""revision_s6b_ni: control del Lema NI (§6.12 bis).

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano lo revisó.
Escrito desde el texto, sin leer lema_ni.py. Pares (instancia, omega al azar),
sigma al azar o "r_1; resto decreciente", pesos en cuatro regímenes.
Controla: (NI) => Lema 4 (check_1axis de otra IA); (F) => (NI);
y cuenta pares con Lema 4 y sin (NI) bajo la hipótesis del Teorema γ.
Uso: python3 revision_s6b_ni.py [semilla] [pares]
"""
import random
import sys
import time
from revision_s6b_lib import ag, config_LR, pila_recta_fija, gamma_R

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NP = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
rng = random.Random(SEED)


def lugar_fichas(geo, L, virt, sigma, s):
    q = sigma[s]
    Ls = set(L)
    out = {}
    for t in range(s + 1, len(sigma)):
        r = sigma[t]
        pr = frozenset((q, r))
        if pr in virt:
            out[virt[pr]] = r
        else:
            l = [x for x in geo.lines if q in x and r in x][0]
            (u,) = l & Ls
            out[u] = r
    return out


def condiciones(geo, L, virt, a, sigma, om):
    """Devuelve (NI, F) para toda la pila."""
    k = len(sigma)
    ni = f = True
    fch = [lugar_fichas(geo, L, virt, sigma, s) for s in range(k)]
    for s in range(k - 1):
        d = a[sigma[s + 1]]

        def Bvec(fc):
            v, acc = [0], 0
            for u in om:
                acc += a[fc[u]] if u in fc else 0
                v.append(acc)
            return v
        B0, B1 = Bvec(fch[s]), Bvec(fch[s + 1])
        T0, T1 = B0[-1], B1[-1]
        assert T1 == T0 - d
        for q in range(len(om) + 1):
            if not (0 <= B0[q] - B1[q] <= d):
                f = False
        for i, u in enumerate(om):
            w = a.get(u, 0) + (a[fch[s][u]] if u in fch[s] else 0)
            if w == 0 or w < d + 2:
                continue
            # bordes q_u = i, q_u^+ = i + 1
            if not (B1[i] <= B0[i]):
                ni = False
            if not ((T1 - B1[i + 1]) <= (T0 - B0[i + 1])):
                ni = False
    return ni, f


REG = ["L_liviano", "L_pesado", "mixto", "R_empatado"]
t0 = time.time()
st = {r: dict(pares=0, lema4=0, ni=0, F=0, ni_sin_l4=0, F_sin_ni=0) for r in REG}
gam = dict(pares=0, l4=0, ni=0, l4_sin_ni=0)
ej = None
for i in range(NP):
    reg = REG[i % 4]
    k = rng.randint(4, 6)
    geo, L, R, virt = config_LR(k, rng, p_abs=rng.choice([0.0, 0.2, 0.4]))
    if reg == "L_liviano":
        a = {r: rng.randint(4, 12) for r in R}
        a.update({u: rng.randint(1, 4) for u in L})
    elif reg == "L_pesado":
        a = {r: rng.randint(1, 8) for r in R}
        a.update({u: rng.randint(5, 15) for u in L})
    elif reg == "mixto":
        a = {p: rng.randint(1, 12) for p in geo.points}
    else:
        w = rng.randint(3, 8)
        a = {r: w for r in R}
        a.update({u: rng.randint(1, 3) for u in L})
    sigma = R[:]
    rng.shuffle(sigma)
    if rng.random() < 0.5:
        rest = sigma[1:]
        rest.sort(key=lambda r: -a[r])
        sigma = [sigma[0]] + rest
    om = list(L) + list(virt.values())
    rng.shuffle(om)
    stg = pila_recta_fija(geo, L, R, virt, a, sigma, om)
    l4 = ag.check_1axis(geo, a, stg)[0]
    ni, f = condiciones(geo, L, virt, a, sigma, om)
    x = st[reg]
    x["pares"] += 1
    x["lema4"] += l4
    x["ni"] += ni
    x["F"] += f
    if ni and not l4:
        x["ni_sin_l4"] += 1
        print("CONTRAEJEMPLO NI", sigma, om, a, [sorted(l) for l in geo.lines if len(l) > 2])
    if f and not ni:
        x["F_sin_ni"] += 1
    decr = all(a[sigma[j]] >= a[sigma[j + 1]] for j in range(1, k - 1))
    if decr and gamma_R([a[r] for r in R]) >= sum(a[u] for u in L):
        gam["pares"] += 1
        gam["l4"] += l4
        gam["ni"] += ni
        if l4 and not ni:
            gam["l4_sin_ni"] += 1
            if ej is None:
                ej = (sigma, om, a, [sorted(l) for l in geo.lines if len(l) > 2])
for r in REG:
    print(r, st[r])
print("TOTAL", {key: sum(st[r][key] for r in REG) for key in st[REG[0]]})
print("BAJO HIPOTESIS gamma (sigma decreciente desde r_2):", gam)
if ej:
    print("EJEMPLO l4 sin NI bajo gamma:", ej)
print("tiempo %.1fs" % (time.time() - t0))
