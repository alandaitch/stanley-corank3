"""Lema 10.5: compara (*) directa (definicion de PUD 10.1' con phi del lema 10.0') con la forma explicita.
Datos D' de Q tomados de continuacion-2026-11-27/informe.md: L0 recta maxima de Q, m_L=|L|-1,
J=max_{L!=L0} m_L - 1, R_i = sum_{L!=L0} (m_L - i)^+, k' = W - K'.
Perfiles numericos al azar (rectas de Q = rayos con >=2 puntos + exteriores), y ordenes al azar
de los rayos no designados (el lema afirma la equivalencia para orden decreciente; probamos ambos)."""
import random, sys
from itertools import accumulate

def datos(rayos, ext3, e2):
    W = sum(rayos)
    Ls = [g for g in rayos if g >= 2] + list(ext3) + [2] * e2
    Ls.sort(reverse=True)
    K = Ls[0]; sec = Ls[1:]
    k = W - K
    J = max([s - 2 for s in sec], default=-1)
    R = {i: sum(max(s - 1 - i, 0) for s in sec) for i in range(0, max(J, 0) + 2)}
    return W, K, k, J, R

def phi(s, J, R, k):
    return 1 + sum(1 for i in range(1, J + 1) if min(R[i], k) >= s)

def directa(gam, k, J, R):
    cuts = list(accumulate(gam))
    if not cuts: return True
    for Z in range(0, min(k, cuts[-1])):
        nxt = min(c for c in cuts if c >= Z + 1)
        if nxt > Z + 1 + phi(Z + 1, J, R, k): return False
    return True

def explicita(gam, k, J, R):
    cuts = [0] + list(accumulate(gam))
    top = min(k, cuts[-1])
    for j in range(1, len(gam) + 1):
        g = gam[j - 1]; c = cuts[j - 1]
        if g >= 3 and c < top:
            if not (g - 2 <= J and R.get(g - 2, 0) >= c + 1): return False
    return True

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    n = dif = difo = 0; nt = 0
    for it in range(40000):
        t = rng.randint(2, 7)
        rayos = sorted([rng.choice([1,1,2,3,3,4,5,6,8]) for _ in range(t)], reverse=True)
        pares = sum(rayos[i]*rayos[j] for i in range(t) for j in range(i+1, t))
        ext = []
        while True:
            l = rng.randint(3, max(3, t))
            if l > t or sum(x*(x-1)//2 for x in ext + [l]) > pares or rng.random() < 0.15: break
            ext.append(l)
        e2 = pares - sum(x*(x-1)//2 for x in ext)
        W, K, k, J, R = datos(rayos, ext, e2)
        gam = rayos[1:]  # designado: el mayor
        a = directa(gam, k, J, R); b = explicita(gam, k, J, R)
        n += 1; nt += a
        if a != b:
            dif += 1
            if dif <= 5: print("DIF dec", rayos, ext, a, b)
        g2 = gam[:]; rng.shuffle(g2)
        if directa(g2, k, J, R) != explicita(g2, k, J, R):
            difo += 1
    print("perfiles", n, "con (*)", nt, "difs orden decreciente", dif, "difs orden al azar", difo)
