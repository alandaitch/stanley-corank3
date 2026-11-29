# Control exhaustivo del Lema A y control al azar del Lema M (implementación propia).
import itertools, random, sys
from rev_base import cortes

def comps(W):
    for mask in range(1 << (W - 1)):
        cs = [i + 1 for i in range(W - 1) if mask >> i & 1]
        yield frozenset(cs)

def ventana(cs_lo, cs_hi, t):
    return all(any(l <= m <= l + t for m in cs_lo) for l in cs_hi)

def lema_A(Wmax):
    malos = 0; tot = 0
    for W in range(3, Wmax + 1):
        C = list(comps(W)); C2 = [c for c in comps(W - 2) if c]; C1 = list(comps(W - 1))
        for p in C:
            for p2 in C2:
                a = ventana(p, p2, 2)
                b = any(ventana(p, p1, 1) and ventana(p1, p2, 1) for p1 in C1)
                tot += 1
                if a != b: malos += 1; print('FALLA A', W, sorted(p), sorted(p2), a, b)
    print('Lema A: %d pares, %d fallas' % (tot, malos))

def lema_M(N, seed):
    rnd = random.Random(seed)
    malos = 0; probados = 0
    for _ in range(N):
        W = rnd.randint(2, 14); tau = rnd.randint(1, 3)
        # composición al azar
        cs = sorted(rnd.sample(range(1, W), rnd.randint(0, W - 1)))
        parts = [b - a for a, b in zip([0] + cs, cs + [W])]
        # paso 1: pérdidas. Q = lista de (tamaño, es_celda)
        Q = []
        for P in parts:
            d = rnd.randint(0, min(tau, P))
            if P - d > 0: Q.append([P - d, False])
            for _ in range(d): Q.append([1, True])
        # paso 2: U contiene todas las celdas y quizás otras partes de tamaño 1
        U = [i for i, (s, c) in enumerate(Q) if c or (s == 1 and rnd.random() < 0.5)]
        if len(U) < tau: continue
        borrar = set(U[-tau:])
        Q2 = [Q[i][0] for i in range(len(Q)) if i not in borrar]
        if not Q2: continue
        # paso 3: fusiones al azar
        out = [Q2[0]]
        for s in Q2[1:]:
            if rnd.random() < 0.4: out[-1] += s
            else: out.append(s)
        probados += 1
        if sum(out) != W - tau: print('total'); malos += 1; continue
        if not ventana(set(cs), set(cortes(out)), tau):
            malos += 1; print('FALLA M', parts, tau, out)
    print('Lema M: %d sistemas, %d fallas' % (probados, malos))

def lema_M_sin_hipotesis(N, seed):
    """Muestra que la hipótesis 'borrar los tau de más a la derecha de U' es necesaria."""
    rnd = random.Random(seed); malos = 0; prob = 0
    for _ in range(N):
        W = rnd.randint(2, 12); tau = rnd.randint(1, 2)
        cs = sorted(rnd.sample(range(1, W), rnd.randint(0, W - 1)))
        parts = [b - a for a, b in zip([0] + cs, cs + [W])]
        Q = []
        for P in parts:
            d = rnd.randint(0, min(tau, P))
            if P - d > 0: Q.append([P - d, False])
            for _ in range(d): Q.append([1, True])
        U = [i for i, (s, c) in enumerate(Q) if c]
        if len(U) < tau: continue
        borrar = set(rnd.sample(U, tau))
        Q2 = [Q[i][0] for i in range(len(Q)) if i not in borrar]
        prob += 1
        if not ventana(set(cs), set(cortes(Q2)), tau): malos += 1
    print('Variante con borrado al azar en U: %d de %d violan ventanas (esperado > 0)' % (malos, prob))

if __name__ == '__main__':
    lema_A(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
    lema_M(200000, 7)
    lema_M_sin_hipotesis(20000, 8)
