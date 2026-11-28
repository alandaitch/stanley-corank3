"""Teoremas B y C directos: enumeracion exhaustiva (area chica) y azar. Hipotesis de B => hip A' y D ok. Hipotesis de C => hip A y D ok."""
import sys, time, random
from math import comb
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/revision/algoritmo_D"))
from miD import corre, hip
from exhaustivo import betas


def hipB(K, k, beta, b):
    J = len(beta)
    if J > K - 2 or J > k - 1: return False
    return b >= k // 2 + J * J and 24 * k > 24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2

def hipB_F2(K, k, beta, b):
    J = len(beta)
    if J > K - 2 or J > k - 1: return False
    return b >= K + k - 1 and k >= 2 * J * J - 2 * J - 2

def hipC(K, k, beta, b):
    J = len(beta); n = K + k
    if J > K - 2 or J > k - 1: return False
    if b < n - 1: return False
    if J == 1: return True
    return k >= J * J - J - 4 and beta[J - 2] >= (n - 1) // 3 + 2 * J - 4


def prueba(K, k, beta, b, cnt):
    B, BF, C = hipB(K, k, beta, b), hipB_F2(K, k, beta, b), hipC(K, k, beta, b)
    if not (B or BF or C): return
    a = hip(K, k, beta, b, False); ap = hip(K, k, beta, b, True)
    if B: cnt["B"] += 1; assert ap, ("Teorema B no da A'", K, k, beta, b)
    if BF: cnt["BF2"] += 1; assert B and ap, ("Teorema B (F2) falla", K, k, beta, b)
    if C: cnt["C"] += 1; assert a, ("Teorema C no da A", K, k, beta, b)
    r = corre(K, k, beta, lemas=False)
    assert r["ok"], ("D FALLA bajo B o C", K, k, beta, b)


if __name__ == "__main__":
    t0 = time.time(); cnt = {"B": 0, "BF2": 0, "C": 0}
    Amax = int(sys.argv[1]); N = int(sys.argv[2])
    tot = 0
    for K in range(3, 30):
        for k in range(2, 60):
            area = k * K + comb(k, 2)
            if area > Amax: break
            for J in range(1, min(K - 2, k - 1) + 1):
                for beta in betas(J, area, area):
                    beta = list(beta)
                    b = area - sum((j + 1) * beta[j - 1] for j in range(1, J + 1))
                    tot += 1
                    prueba(K, k, beta, b, cnt)
    print("exhaustivo area <= %d: %d datos | B: %d | B con F2: %d | C: %d | %.0fs" % (Amax, tot, cnt["B"], cnt["BF2"], cnt["C"], time.time() - t0), flush=True)
    rng = random.Random(3); cnt = {"B": 0, "BF2": 0, "C": 0}; tot = 0
    while tot < N:
        J = rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 8])
        K = J + 2 + rng.choice([0, 0, 1, 2, 5, 12])
        base = rng.choice([J + 1, max(J + 1, J * J - J - 4), max(J + 1, 2 * J * J - 2 * J - 2),
                           max(J + 1, (24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2) // 24 + 1)])
        k = base + rng.choice([0, 0, 0, 1, 2, 5, rng.randint(0, 40)])
        n = K + k; area = k * K + comb(k, 2)
        low = (n - 1) // 3 + 2 * J - 4
        modo = rng.choice(["C", "C", "azar", "chico", "tope"])
        if modo == "C" and J >= 2:
            beta = sorted([max(1, low) + rng.choice([0, 0, 1, rng.randint(0, 6)]) for _ in range(J - 1)], reverse=True)
            beta.append(rng.randint(1, beta[-1]))
        elif modo == "chico":
            beta = sorted([rng.randint(1, J + 2) for _ in range(J)], reverse=True)
        elif modo == "tope":
            x = max(1, area // (J * J + J + 2)); beta = sorted([rng.randint(max(1, x - 3), x) for _ in range(J)], reverse=True)
        else:
            beta = sorted([rng.randint(1, max(1, rng.choice([3, 2 * J + 3, k, n]))) for _ in range(J)], reverse=True)
        b = area - sum((j + 1) * beta[j - 1] for j in range(1, J + 1))
        if b < beta[0]: continue
        tot += 1
        prueba(K, k, beta, b, cnt)
    print("azar: %d datos | B: %d | B con F2: %d | C: %d | %.0fs" % (tot, cnt["B"], cnt["BF2"], cnt["C"], time.time() - t0), flush=True)
