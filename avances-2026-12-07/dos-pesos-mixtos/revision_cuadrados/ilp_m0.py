# Modelo M0 como programa lineal entero (HiGHS), para instancias donde z3 no decide.
import sys, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def m0_ilp(n, m, w, a, C, V3, borders=False, time_limit=600):
    vals = sorted(set([0, a, 2 * a, w, w + a]))
    cnt = {v: 0 for v in vals}
    cnt[a] += C + V3; cnt[2 * a] += V3; cnt[w] += C; cnt[w + a] += C
    cnt[0] += n * m - sum(cnt[v] for v in vals if v)
    idx = {}
    for j in range(n):
        for i in range(m):
            for v in vals:
                idx[(j, i, v)] = len(idx)
    N = len(idx)
    rows = []  # (coef dict, lo, hi)
    b = lambda j, i: (n - 1 - j) * w + (m - 1 - i) * a
    ub = np.ones(N)
    for j in range(n):
        for i in range(m):
            rows.append(({idx[(j, i, v)]: 1 for v in vals}, 1, 1))
            for v in vals:
                if v > b(j, i): ub[idx[(j, i, v)]] = 0
                if borders and i == m - 1 and v > w: ub[idx[(j, i, v)]] = 0
    for v in vals:
        rows.append(({idx[(j, i, v)]: 1 for j in range(n) for i in range(m)}, cnt[v], cnt[v]))
    for j in range(n):
        for i in range(m):
            for v1 in vals:
                if j < n - 1:
                    for v2 in vals:
                        if v1 - v2 > w:
                            rows.append(({idx[(j, i, v1)]: 1, idx[(j + 1, i, v2)]: 1}, 0, 1))
                if i < m - 1:
                    for v2 in vals:
                        if v1 - v2 > a:
                            rows.append(({idx[(j, i, v1)]: 1, idx[(j, i + 1, v2)]: 1}, 0, 1))
                if v1 == 0: continue
                # pureza: x[j,i,v1] <= x[j+1,i,v1-w] + x[j,i+1,v1-a]
                cf = {idx[(j, i, v1)]: 1}
                if j < n - 1 and (v1 - w) in cnt: cf[idx[(j + 1, i, v1 - w)]] = cf.get(idx[(j + 1, i, v1 - w)], 0) - 1
                if i < m - 1 and (v1 - a) in cnt: cf[idx[(j, i + 1, v1 - a)]] = cf.get(idx[(j, i + 1, v1 - a)], 0) - 1
                rows.append((cf, -np.inf, 0))
    A = lil_matrix((len(rows), N))
    lo = np.zeros(len(rows)); hi = np.zeros(len(rows))
    for r, (cf, l, h) in enumerate(rows):
        for k, c in cf.items(): A[r, k] = c
        lo[r] = l; hi[r] = h
    res = milp(c=np.zeros(N), constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=np.ones(N),
               bounds=Bounds(np.zeros(N), ub), options={'time_limit': time_limit})
    return res.status, res.message

if __name__ == '__main__':
    t = time.time()
    print(m0_ilp(3, 4, 7, 2, 3, 0), time.time() - t)
    print(m0_ilp(4, 4, 7, 2, 4, 0), time.time() - t)
    print(m0_ilp(5, 8, 7, 2, 4, 8), time.time() - t)
