"""Revisión independiente del Teorema 2.1, Lemas A, B, C y Teorema 2.3.

Genera particiones monótonas arbitrarias de una caja [0,B]^3 por cadena de Markov
(cambios de sector de un punto que conservan M1 y M2 dentro de la caja).
Controla cada lema sobre la caja y la identidad de Hilbert del Teorema 2.1.
Uso: python3 rev_inflado.py semilla casos
"""
import itertools
import random
import sys

E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def add(m, i, k=1):
    q = list(m)
    q[i] += k
    return tuple(q)


class Part:
    def __init__(self, B, rng, pasos):
        self.B = B
        self.pts = list(itertools.product(range(B + 1), repeat=3))
        c = [rng.random() * B for _ in range(3)]
        self.s = {m: max(range(3), key=lambda i: m[i] - c[i]) for m in self.pts}
        assert self.valida()
        for _ in range(pasos):
            m = rng.choice(self.pts)
            j = rng.randrange(3)
            if j != self.s[m] and self.puede(m, j):
                self.s[m] = j
        assert self.valida()

    def dentro(self, m):
        return all(0 <= x <= self.B for x in m)

    def puede(self, m, j):
        # restricciones salientes de m con sector j
        q = add(m, j)
        if self.dentro(q) and self.s[q] != j:
            return False
        for l in range(3):
            if l != j and m[l] >= 1 and self.s[add(m, l, -1)] != j:
                return False
        # restricciones entrantes
        for i in range(3):
            if m[i] >= 1 and self.s[add(m, i, -1)] == i and j != i:
                return False
        for l in range(3):
            q = add(m, l)
            if self.dentro(q):
                i = self.s[q]
                if i != l and j != i:
                    return False
        return True

    def valida(self):
        for m in self.pts:
            i = self.s[m]
            q = add(m, i)
            if self.dentro(q) and self.s[q] != i:
                return False
            for j in range(3):
                if j != i and m[j] >= 1 and self.s[add(m, j, -1)] != i:
                    return False
        return True

    def psi(self, m):
        return add(m, self.s[m])

    def enY(self, m):
        return not any(m[i] >= 1 and self.s[add(m, i, -1)] == i for i in range(3))


class PartDFS(Part):
    """Partición monótona de la caja al azar: orden lexicográfico, elección al azar, retroceso.

    Al asignar m, sus vecinos inferiores ya tienen sector. El sector i es válido
    si todo vecino m-e_j con j != i está en S_i. Eso equivale a M1 y M2 en la caja.
    sesgo: probabilidad de repetir el sector del vecino anterior (da regiones grandes).
    """

    def __init__(self, B, rng, sesgo=0.0):
        self.B = B
        self.pts = list(itertools.product(range(B + 1), repeat=3))
        self.s = {}
        sys.setrecursionlimit(100000)
        n = len(self.pts)
        pila = []  # (indice, opciones restantes)
        idx = 0
        while idx < n:
            if len(pila) == idx:
                m = self.pts[idx]
                ops = [i for i in range(3)
                       if all(self.s[add(m, j, -1)] == i for j in range(3) if j != i and m[j] >= 1)]
                rng.shuffle(ops)
                if idx > 0 and rng.random() < sesgo:
                    prev = self.s[self.pts[idx - 1]]
                    if prev in ops:
                        ops.remove(prev)
                        ops.append(prev)
                pila.append(ops)
            ops = pila[idx]
            if ops:
                self.s[self.pts[idx]] = ops.pop()
                idx += 1
            else:
                pila.pop()
                idx -= 1
                if idx < 0:
                    raise RuntimeError('sin particion')
                del self.s[self.pts[idx]]
        assert self.valida()


def separable(P):
    """¿Existe g_i no decreciente con s(m) = argmax g_i(m_i)? Prueba necesaria:
    s depende sólo de comparar coordenadas por pares en forma consistente."""
    # condición necesaria: para cada par (i,j), la relación "i le gana a j en (a,b)"
    # debe ser la misma en todos los m con m_i=a, m_j=b donde s(m) en {i,j}.
    gana = {}
    for m in P.pts:
        i = P.s[m]
        for j in range(3):
            if j != i:
                key = (i, m[i], j, m[j]) if i < j else (j, m[j], i, m[i])
                val = (i < j)
                if gana.setdefault(key, val) != val:
                    return False
    return True


def clausura(T):
    G = set()
    for t in T:
        for m in itertools.product(*(range(x + 1) for x in t)):
            G.add(m)
    return G


def hilb(G, n):
    h = [0] * (n + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def infl(P, T, k):
    return [add(t, P.s[t], k) for t in T]


MODO = 'dfs'


def main():
    global MODO
    if len(sys.argv) > 3:
        MODO = sys.argv[3]
    sem = int(sys.argv[1])
    casos = int(sys.argv[2])
    rng = random.Random(sem)
    st = dict(casos=0, c1=0, viol=0, lemaA=0, lemaB=0, lemaC=0, puro=0, t23=0, t23viol=0)
    K = 4
    for _ in range(casos):
        d = rng.randint(2, 7)
        B = d + K + 2
        if MODO == 'mcmc':
            P = Part(B, rng, rng.choice([200, 2000, 20000]))
        else:
            P = PartDFS(B, rng, rng.choice([0.0, 0.5, 0.9, 0.99]))
        st.setdefault('separables', 0)
        st['separables'] += separable(P)
        st['casos'] += 1
        # Lema A (b): psi inyectiva en la caja (donde psi cae en la caja)
        img = {}
        for m in P.pts:
            q = P.psi(m)
            if P.dentro(q):
                if q in img:
                    st['lemaA'] += 1
                img[q] = m
        tri = [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]
        T = rng.sample(tri, rng.randint(1, len(tri)))
        G = clausura(T)
        G1 = clausura(infl(P, T, 1))
        # Lema B, sin (C1)
        for m in itertools.product(range(d + 2), repeat=3):
            if P.psi(m) in G1 and m not in G:
                st['lemaB'] += 1
                break
        if not all(P.psi(m) in G1 for m in G):
            # Teorema 2.3 con caras nuevas al azar: se prueba aparte abajo
            pass
        else:
            st['c1'] += 1
            hG = hilb(G, d + K + 3)
            GY = {m for m in G if P.enY(m)}
            hY = hilb(GY, d + K + 3)
            for k in range(0, K + 1):
                Tk = infl(P, T, k)
                if len(set(Tk)) != len(T):
                    st['puro'] += 1
                Gk = clausura(Tk)
                if {m for m in Gk if P.enY(m)} != GY:
                    st['lemaC'] += 1
                Gk1 = clausura(infl(P, T, k + 1))
                if not all(P.psi(m) in Gk1 for m in Gk):
                    st['lemaC'] += 1
                pred = [0] * (d + K + 4)
                for i, v in enumerate(hG):
                    if i + k < len(pred):
                        pred[i + k] += v
                for r in range(k):
                    for i, v in enumerate(hY):
                        if i + r < len(pred):
                            pred[i + r] += v
                if hilb(Gk, d + K + 3) != pred[:d + K + 4]:
                    st['viol'] += 1
        # Teorema 2.3: caras nuevas en Y de grado d+1
        Ynue = [m for m in itertools.product(range(d + 2), repeat=3)
                if sum(m) == d + 1 and P.enY(m)]
        if Ynue:
            Tn = rng.sample(Ynue, rng.randint(1, min(4, len(Ynue))))
            Gp = clausura(infl(P, T, 1) + Tn)
            c1p = all(P.psi(m) in Gp for m in G)
            Gn = clausura(Tn)
            c2 = all(m in G for m in itertools.product(range(d + 2), repeat=3) if P.psi(m) in Gn)
            if c1p and c2:
                st['t23'] += 1
                GpY = {m for m in Gp if P.enY(m)}
                ok1 = hilb(Gp, d + 2) == [a + b for a, b in zip([0] + hilb(G, d + 1), hilb(GpY, d + 2))]
                ok2 = GpY == ({m for m in G if P.enY(m)} | {m for m in Gn if P.enY(m)})
                if not (ok1 and ok2):
                    st['t23viol'] += 1
    print(sem, st)


if __name__ == '__main__':
    main()
