"""Control al azar del Lema 28 con tableros y demandas arbitrarios (no geométricos).

Para cada dato con (N1), (N2), (N3) y (B''), el algoritmo T debe terminar.
También controla el Lema 27 (cota de rondas con u1<k) en todas las corridas, terminen o no.
"""
import random, sys
from math import comb, isqrt
from algT import algoritmo_T
from crit import primera_ronda, hipotesis_N
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
prob = 0; falla = 0; lema27_viol = 0; corridas = 0; ajustados = 0; casi = 0
for it in range(N):
    k = random.randint(4, 70)
    g = random.randint(1, 12)
    h = random.randint(0, min(12, k - 2))
    Z = sorted(random.sample(range(1, k), h))
    J = random.randint(1, min(10, k - 1))
    # demandas estrictamente decrecientes
    top = random.randint(J, 4 * k * J // 2 + J)
    E = sorted(random.sample(range(1, top + 1), J), reverse=True)
    filas = sorted([k] * g + [x for x in range(k - 1, 0, -1) if x not in set(Z)], reverse=True)
    e = sum(filas) - 2 * E[0] - sum(E[1:])
    if e < 0:
        continue
    log = []
    ch = algoritmo_T(k, g, Z, E, log)
    corridas += 1
    # Lema 27: rondas regulares con u1<k antes del final: c^2 <= pagos del nivel 1 en ellas
    c = 0; pag = 0
    for r in log:
        if r.get('falla'):
            break
        if r['q'] > 0 and r['oferta'][0] < k:
            c += 1; pag += r['pago'][0]
    if c * c > pag:
        lema27_viol += 1
    if hipotesis_N(k, g, Z, E, filas):
        continue
    r = primera_ronda(k, g, Z, E)
    q1, W1 = r['q1'], r['W1']
    resto = E[0] - 1 - (k if (q1 >= 1 and r['d1'] == 0) else 0)
    kappa = min(k // 2, isqrt(max(resto, 0)))
    Bpp = kappa + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1 - 1
    if q1 == 0 or e >= Bpp:
        prob += 1
        if e - Bpp <= 2: casi += 1
        if ch is None:
            falla += 1
            print("FALLA", k, g, Z, E, e, Bpp)
print(f"datos={corridas} con hipótesis del Lema 28={prob} (a distancia <=2 del umbral: {casi}) fallas de T={falla} violaciones del Lema 27={lema27_viol}")
