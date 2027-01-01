# Enumera todos los omega insertables (cámara) para un sigma chico.
from disjuntas_ag_search import ok_form

def enum_all(sigma, pos, want_na=True, cap=10**6):
    n = len(sigma)
    P = sorted(set(pos(sigma[i], sigma[j]) for i in range(n) for j in range(i + 1, n)), key=str)
    L = len(P)
    pid = {u: i for i, u in enumerate(P)}
    eff = [[[0] * n for _ in range(n - 1)] for _ in range(L)]
    anchors = [[] for _ in range(L)]
    for s in range(n - 1):
        for t in range(s + 1, n):
            eff[pid[pos(sigma[s], sigma[t])]][s][t] += 1
        for t in range(s + 2, n):
            eff[pid[pos(sigma[s + 1], sigma[t])]][s][t] -= 1
            anchors[pid[pos(sigma[s], sigma[t])]].append((s, t))
    out = []
    order = []
    def rec(mask, D):
        if len(out) >= cap:
            return
        if mask == (1 << L) - 1:
            out.append(list(order)); return
        for u in range(L):
            if mask >> u & 1: continue
            okk = True
            if want_na:
                for (s, t) in anchors[u]:
                    c = [-x for x in D[s]]; c[s + 1] += 1; c[t] -= 1
                    if not ok_form(c): okk = False; break
            if not okk: continue
            D2 = [[D[s][i] + eff[u][s][i] for i in range(n)] for s in range(n - 1)]
            for s in range(n - 1):
                c = [-x for x in D2[s]]; c[s + 1] += 1
                if not ok_form(D2[s]) or not ok_form(c): okk = False; break
            if not okk: continue
            order.append(P[u]); rec(mask | (1 << u), D2); order.pop()
    rec(0, [[0] * n for _ in range(n - 1)])
    return out
