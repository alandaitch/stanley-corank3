"""Control numérico propio de los Lemas 23 y 25: tableros con huecos y demandas arbitrarias,
cerca del borde de (N4) o (N4').
Uso: python3 p2_test3.py N semilla modo   (modo 23 o 25)
"""
import sys, random
from math import comb
from collections import Counter
from p2_core import dprima, control_cadenas
from p2_test2 import primera_ronda

N, seed, modo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
st = Counter()
ej = []
for it in range(N):
    k = rng.randint(2, 45)
    J = rng.randint(1, max(1, min(12, k - 1)))
    hmax = k - J - 1
    if hmax < 0:
        continue
    h = rng.randint(0, hmax)
    Z = set(rng.sample(range(1, k), min(h, k - 1)))
    h = len(Z)
    if k < h + J + 1:
        continue
    r = rng.randint(1, 3 * J + 3)
    filas = [k] * r + [l for l in range(1, k) if l not in Z]
    fs = sorted(filas, reverse=True)
    if len(fs) <= J or any(fs[j] < k - j for j in range(J + 1)):
        st["N2 no"] += 1
        continue
    area = sum(filas)
    if modo == 23:
        bound = k // 2 + comb(J, 2) + J * (h + 1)
    else:
        bound = k // 2  # se filtra después con (N4')
    T = area - bound - rng.randint(0, 6)
    if T < sum(j + 1 for j in range(1, J + 1)):
        continue
    # beta_j >= 1 con sum (j+1) beta_j <= T, sesgado a gastar casi todo
    beta = [1] * (J + 1)
    resto = T - sum(j + 1 for j in range(1, J + 1))
    estilo = rng.random()
    while resto > 0:
        if estilo < 0.5:
            j = rng.randint(1, J)
        else:
            j = min(J, 1 + int(rng.expovariate(1.0)))
        if (j + 1) > resto:
            js = [jj for jj in range(1, J + 1) if jj + 1 <= resto]
            if not js:
                break
            j = rng.choice(js)
        beta[j] += 1
        resto -= j + 1
        if rng.random() < 0.002:
            break
    nu = [sum(beta[j] for j in range(i, J + 1)) for i in range(1, J + 1)]
    # (N3)
    ok3 = all(any(nu[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta[i - 1] + 1)) for i in range(2, J + 1))
    if not ok3:
        st["N3 no"] += 1
        continue
    e = area - (2 * nu[0] + sum(nu[1:]))
    if modo == 23:
        if e < k // 2 + comb(J, 2) + J * (h + 1):
            continue
    else:
        pr = primera_ronda(filas, k, nu)
        if pr is None:
            st["primera ronda sin filas"] += 1
            continue
        q1, W1 = pr
        if not (q1 == 0 or e >= k // 2 + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1):
            continue
        st["q1=%d" % min(q1, 3)] += 1
        if e < k // 2 + comb(J, 2) + J * (h + 1):
            st["fuera de N4"] += 1
    st["hip"] += 1
    cads = dprima(filas, k, nu)
    if cads is None:
        st["FALLA"] += 1
        ej.append((k, r, sorted(Z), nu))
        continue
    cap = lambda s: sum(1 for f in filas if f >= s)
    if not control_cadenas(cads, nu, cap, k):
        st["cadenas mal"] += 1
        ej.append(("cad", k, r, sorted(Z), nu))
        continue
    st["ok"] += 1
print(dict(st))
for x in ej[:10]:
    print(x)
