# 6.6 bis: las tres condiciones contra "toda clase sin h_1, h_2 pesa <= a(r_{s+1}) + 1" (s < k).
from revision_s7_lib import *
from revision_s6_lib import instancia, ordenar_decr
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); est = {}
for _ in range(n):
    k, pos, Lpts, lines = instancia(rng, 2, 7); R = R_(k)
    a = {x: rng.randint(1, 8) for x in R}
    for u in Lpts: a[u] = rng.choice([1, 1, 2, 3, rng.randint(1, 10)])
    hs = rng.sample(Lpts, 2); sig = ordenar_decr(rng, R, a); idx = {x: i for i, x in enumerate(sig)}
    st = etapas(lines, R + Lpts, sig)
    cl_ok = all(sum(a[y] for y in c) <= a[sig[s + 1]] + 1 for s in range(k - 1) for c in st[s] if not (c & set(hs)))
    tres = True
    for u in Lpts:
        if u in hs: continue
        if a[u] > a[sig[-1]] + 1: tres = False
        for p, v in pos.items():
            if v != u: continue
            s, t = sorted(idx[('r', i)] for i in p)
            if t == s + 1 and a[u] > 1: tres = False
            if t >= s + 2 and a[u] > a[sig[s + 1]] - a[sig[t]] + 1: tres = False
    est[(cl_ok, tres)] = est.get((cl_ok, tres), 0) + 1
print("(clases <= ventana + 1, tres condiciones):", est)
