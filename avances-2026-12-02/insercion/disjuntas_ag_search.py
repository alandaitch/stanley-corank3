# Búsqueda propia (en profundidad, con memoria de estados muertos) de un omega insertable
# para un sigma dado, en toda la cámara a(r_2) >= ... >= a(r_n) >= 0, a(r_1) libre.
import sys, itertools, time

def ok_form(c):
    if c[0] != 0:
        return False
    acc = 0
    for x in c[1:]:
        acc += x
        if acc < 0:
            return False
    return True

def search(sigma, pos, limit=2_000_000, want_na=True):
    n = len(sigma)
    P = sorted(set(pos(sigma[i], sigma[j]) for i in range(n) for j in range(i + 1, n)), key=str)
    L = len(P)
    pid = {u: i for i, u in enumerate(P)}
    # efecto de cada posición sobre D_s: vector de coeficientes (n entradas) por etapa s
    eff = [[[0] * n for _ in range(n - 1)] for _ in range(L)]
    anchors = [[] for _ in range(L)]  # (s, t) con pos(s,t) = u, t > s+1
    for s in range(n - 1):
        for t in range(s + 1, n):
            eff[pid[pos(sigma[s], sigma[t])]][s][t] += 1
        for t in range(s + 2, n):
            eff[pid[pos(sigma[s + 1], sigma[t])]][s][t] -= 1
        for t in range(s + 2, n):
            anchors[pid[pos(sigma[s], sigma[t])]].append((s, t))
    dead = set()
    count = [0]
    order = []

    def rec(mask, D):
        if mask == (1 << L) - 1:
            return True
        if mask in dead:
            return False
        count[0] += 1
        if count[0] > limit:
            raise TimeoutError
        for u in range(L):
            if mask >> u & 1:
                continue
            # NA para anclas en u, con D actual (prefijo antes de u)
            okk = True
            if want_na:
                for (s, t) in anchors[u]:
                    c = [-x for x in D[s]]
                    c[s + 1] += 1
                    c[t] -= 1
                    if not ok_form(c):
                        okk = False
                        break
            if not okk:
                continue
            D2 = [[D[s][i] + eff[u][s][i] for i in range(n)] for s in range(n - 1)]
            for s in range(n - 1):
                if not ok_form(D2[s]):
                    okk = False
                    break
                c = [-x for x in D2[s]]
                c[s + 1] += 1
                if not ok_form(c):
                    okk = False
                    break
            if not okk:
                continue
            order.append(P[u])
            if rec(mask | (1 << u), D2):
                return True
            order.pop()
        dead.add(mask)
        return False

    D0 = [[0] * n for _ in range(n - 1)]
    if rec(0, D0):
        return list(order)
    return None
