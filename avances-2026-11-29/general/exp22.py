"""Experimento 22: control del Teorema 2.1 y del Lema C con particiones monotonas al azar.

La particion es s(m) = argmax_i lambda_i(m_i), con lambda_i crecientes al azar y sin empates.
T es un conjunto al azar de monomios de grado d. No se usa ninguna matroide.
Se revisa: (M1) y (M2); Gamma^(k) cortado con Y igual a Gamma cortado con Y;
y, cuando vale (C1), la identidad H(Gamma^(k)) = y^k H(Gamma) + [k] H(Gamma cortado con Y).
"""
import random
from pelar import clausura

def hacer_particion(rng, tope):
    lam = []
    for i in range(3):
        v = sorted(rng.sample(range(1, 40 * tope), tope + 1))
        lam.append([x * 3 + i for x in v])  # sin empates entre ejes
    def s(m):
        vals = [lam[i][m[i]] for i in range(3)]
        return max(range(3), key=lambda i: vals[i])
    return s

def hilb(G, D):
    h = [0] * (D + 1)
    for m in G:
        h[sum(m)] += 1
    return h

if __name__ == "__main__":
    rng = random.Random(1)
    casos = con_c1 = 0
    for _ in range(400):
        d = rng.randint(2, 6)
        K = 4
        tope = d + K + 2
        s = hacer_particion(rng, tope)
        # (M1), (M2) en la caja
        for x in range(d + K + 1):
            for y in range(d + K + 1 - x):
                for z in range(d + K + 1 - x - y):
                    m = (x, y, z)
                    i = s(m)
                    q = list(m); q[i] += 1
                    assert s(tuple(q)) == i
                    for j in range(3):
                        if j != i and m[j] >= 1:
                            q = list(m); q[j] -= 1
                            assert s(tuple(q)) == i
        tops = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
        T = rng.sample(tops, rng.randint(1, min(6, len(tops))))
        G = clausura(T)
        def psi(m):
            q = list(m); q[s(m)] += 1
            return tuple(q)
        imagen = set()
        for x in range(d + K + 1):
            for y in range(d + K + 1 - x):
                for z in range(d + K + 1 - x - y):
                    imagen.add(psi((x, y, z)))
        def enY(m):
            return m not in imagen
        GY = sorted(m for m in G if enY(m))
        c1 = all(psi(m) in clausura([psi(t) for t in T]) for m in G)
        casos += 1
        Tk = list(T)
        for k in range(1, K + 1):
            Tk = [psi(t) for t in Tk]
            Gk = clausura(Tk)
            assert sorted(m for m in Gk if enY(m)) == GY, "Lema C (i)"
            if c1:
                hG, hY, hk = hilb(G, d + k), hilb(GY, d + k), hilb(Gk, d + k)
                esperado = [0] * (d + k + 1)
                for i, v in enumerate(hG):
                    if v:
                        esperado[i + k] += v
                for j in range(k):
                    for i, v in enumerate(hY):
                        if v:
                            esperado[i + j] += v
                assert hk == esperado, "Teorema 2.1"
        con_c1 += c1
    print("casos", casos, "con (C1)", con_c1, "sin fallas del Lema C ni del Teorema 2.1")
