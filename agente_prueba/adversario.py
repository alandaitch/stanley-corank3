"""Prueba adversaria de los Teoremas A y A': datos al azar que cumplen solo (F1) y (F3).
No se pide admisibilidad ni (F2). Si valen las hipotesis de A o de A', D debe terminar bien."""
import sys, random
from math import comb
from teoremaA import corrida, ruta_alfa, ruta_beta
from algoD import algoD, STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels

rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2])
tot = hyp = fallaD = 0
for _ in range(N):
    J = rng.randint(1, 9)
    K = J + 2 + rng.choice([0, 0, 0, 1, 2, 5])
    k = J + 1 + rng.choice([0, 1, 2, 3, rng.randint(0, 12), rng.randint(0, 60)])
    n = K + k
    area = k * K + comb(k, 2)
    modo = rng.choice(["chico", "medio", "grande", "mixto"])
    top = {"chico": 3, "medio": 2 * J + 3, "grande": area, "mixto": k}[modo]
    beta = sorted([rng.randint(1, max(1, top)) for _ in range(J)], reverse=True)
    need = sum((j + 2) * x for j, x in enumerate(beta))          # suma (j+1) beta_j, j = 1..J
    b = area - need                                               # (F1) fija b = beta_0
    if b < beta[0]:
        continue
    big = []
    for j in range(J, 0, -1):                                     # beta_j - beta_{j+1} rectas con m = j+1, tamano j+2
        cnt = beta[j - 1] - (beta[j] if j < J else 0)
        big += [j + 2] * cnt
    tot += 1
    ha, hb = ruta_alfa(K, k, big), ruta_beta(K, k, big)
    ch, info = algoD(K, k, big)
    if ch is None:
        fallaD += 1
        assert not (ha or hb), ("TEOREMA FALSO", K, k, beta, b, info)
        continue
    check_labels(n, K, big, ch)
    if ha or hb:
        hyp += 1
        corrida(K, k, big)                                        # chequea todos los lemas
print("datos con (F1) y (F3): %d | con hipotesis de A o A': %d (D termina bien en todos) | D falla (sin hipotesis): %d" % (tot, hyp, fallaD))
