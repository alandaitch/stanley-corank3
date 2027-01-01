# Búsqueda exhaustiva (sin SAT) del modelo M0, para validar la codificación z3 en instancias chicas.
import sys, signal, time, json
signal.alarm(int(sys.argv[1]) if len(sys.argv) > 1 else 900)

def dfs_m0(n, m, w, a, C, V3, purity='todas', limit_sol=1):
    vals = sorted(set([0, a, 2 * a, w, w + a]))
    cnt = {v: 0 for v in vals}
    cnt[a] += C + V3; cnt[2 * a] += V3; cnt[w] += C; cnt[w + a] += C
    cnt[0] += n * m - sum(cnt[v] for v in vals if v)
    if cnt[0] < 0: return 'imposible', 0
    order = [(j, i) for j in range(n - 1, -1, -1) for i in range(m - 1, -1, -1)]
    d = {}
    sols = []
    nodes = [0]
    def ok(j, i, v):
        b = (n - 1 - j) * w + (m - 1 - i) * a
        if v > b: return False
        if j < n - 1 and v - d[(j + 1, i)] > w: return False
        if i < m - 1 and v - d[(j, i + 1)] > a: return False
        if v > 0 and not (purity == 'h>0' and v == b):
            if not ((j < n - 1 and d[(j + 1, i)] == v - w) or (i < m - 1 and d[(j, i + 1)] == v - a)):
                return False
        return True
    def rec(k):
        nodes[0] += 1
        if len(sols) >= limit_sol: return
        if k == len(order):
            sols.append(dict(d)); return
        j, i = order[k]
        for v in vals:
            if cnt[v] == 0: continue
            if not ok(j, i, v): continue
            cnt[v] -= 1; d[(j, i)] = v
            rec(k + 1)
            cnt[v] += 1; del d[(j, i)]
    rec(0)
    return ('sat' if sols else 'unsat'), nodes[0], (sols[0] if sols else None)

t0 = time.time()
out = []
inst = []
for n in (1, 3, 5, 7):
    for m in (1, 2, 4, 5, 7, 8):
        if n * m > 35: continue
        for C in range(0, n * m // 4 + 1):
            r = n * m - 4 * C
            if r % 3 == 0: inst.append((n, m, C, r // 3))
tot = {'sat': 0, 'unsat': 0}
for (n, m, C, V3) in inst:
    for (w, a) in [(7, 2), (4, 1)]:
        for pur in ('todas', 'h>0'):
            st, nodes, sol = dfs_m0(n, m, w, a, C, V3, purity=pur)
            tot[st] = tot.get(st, 0) + 1
            out.append((n, m, C, V3, (w, a), pur, st, nodes))
            if st == 'sat': print('SAT', n, m, C, V3, (w, a), pur, sol)
# controles positivos (fuera de la hipótesis): n par o m = 0 mod 3
ctrl = []
for (n, m, C, V3) in [(4, 4, 4, 0), (2, 4, 2, 0), (4, 3, 0, 4), (3, 6, 0, 6), (5, 6, 3, 6)]:
    st, nodes, sol = dfs_m0(n, m, 7, 2, C, V3)
    ctrl.append((n, m, C, V3, st))
print(json.dumps(tot), 'instancias', len(inst), 'segundos', round(time.time() - t0, 1))
print('controles fuera de hipótesis', ctrl)
for o in out: print(o)
