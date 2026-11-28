"""Datos al azar con (F1) y (F3), parametros grandes y sesgo hacia el borde de (S2)/(S2') y (S1)/(S1').
Chequea lemas incondicionales y Teoremas A, A'."""
import sys, random, time
from math import comb
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/revision/algoritmo_D"))
from miD import corre, hip, chequea_E, Rvec, e_cota

rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2])
t0 = time.time()
tot = hA = hAp = fallas = borde = 0
while tot < N:
    J = rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 12, 15])
    K = J + 2 + rng.choice([0, 0, 0, 1, 2, 3, 8, 20])
    k = J + 1 + rng.choice([0, 0, 1, 2, 3, rng.randint(0, 15), rng.randint(0, 40), rng.randint(0, 150)])
    n = K + k
    area = k * K + comb(k, 2)
    modo = rng.choice(["plano", "escalon", "azar", "borde", "borde", "min"])
    if modo == "plano":
        x = rng.randint(1, max(1, area // ((J + 1) * (J + 2) // 2)))
        beta = [x] * J
    elif modo == "escalon":
        cut = rng.randint(0, J)
        hi = rng.randint(1, max(1, area // (J * J + 2))); lo = rng.randint(1, hi)
        beta = [hi] * cut + [lo] * (J - cut)
    elif modo == "azar":
        top = rng.choice([2, 3, J + 2, 2 * J + 3, k, max(1, area // (J * J + 1))])
        beta = sorted([rng.randint(1, max(1, top)) for _ in range(J)], reverse=True)
    elif modo == "min":
        beta = sorted([rng.randint(1, 3) for _ in range(J)], reverse=True)
    else:
        # borde: beta_j apenas por encima / debajo del umbral de (S1) o (S1')
        top = rng.choice([J + 2, 2 * J + 3, k])
        beta = sorted([rng.randint(1, max(1, top)) for _ in range(J)], reverse=True)
        R = Rvec(beta)
        for j in range(J - 1, 0, -1):
            R = Rvec(beta)
            if R[j + 1] >= k:
                e = e_cota(n, k, j, R[j + 1])
                thr = e + rng.choice([J - j, 2 * (J - j - 1) + 1]) + rng.choice([0, 0, 0, 1])
                beta[j - 1] = max(beta[j], thr)
        beta = sorted(beta, reverse=True)
    need = sum((j + 1) * beta[j - 1] for j in range(1, J + 1))
    b = area - need
    if modo == "borde" and b > beta[0]:
        # subir beta_1 para acercar b a los umbrales de (S2)
        thrA = k // 2 + (J - 1) * (J + 2) // 2; thrAp = k // 2 + J * J
        obj = rng.choice([thrA, thrAp, thrA + 1, thrAp + 1])
        # b - 2*delta = obj -> delta
        delta = (b - obj) // 2
        if delta > 0:
            beta[0] += delta
            b -= 2 * delta
    if b < beta[0]:
        continue
    tot += 1
    a = hip(K, k, beta, b, False); ap = hip(K, k, beta, b, True)
    r = corre(K, k, beta)
    hA += a; hAp += ap
    thrA = k // 2 + (J - 1) * (J + 2) // 2; thrAp = k // 2 + J * J
    if b in (thrA, thrAp): borde += 1
    if not r["ok"]:
        fallas += 1
        if a or ap: print("TEOREMA FALSO", K, k, beta, b, r)
    else:
        chequea_E(K, k, beta, r["cadenas"])
    if a and not r["paso1A"]: print("PASO 1 de A FALSO", K, k, beta)
    if ap and not r["paso1Ap"]: print("PASO 1' de A' FALSO", K, k, beta)
    if ap and r["ok"] and not r["alfa"]: print("alfa FALSO bajo A'", K, k, beta)
print("al azar: %d | hip A: %d | hip A': %d | b en el borde exacto: %d | D falla: %d | %.0fs" % (tot, hA, hAp, borde, fallas, time.time() - t0))
