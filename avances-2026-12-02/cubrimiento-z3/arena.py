# Familia A2: pila (P1) general en 1 eje (ordenes libres por etapa), buscada con z3 por el criterio de cobertura.
import itertools, time
import z3
from cubrir import *

def class_forms(conf, sg):
    """W[s][x] = forma del peso de la clase del anfitrion x en la etapa s."""
    W = []
    for s in range(len(sg)):
        row = [form(conf, hs=[x]) for x in range(conf.nh)]
        for t in range(s + 1, len(sg)):
            row[conf.pos(sg[s], sg[t])][sg[t]] += 1
        W.append(row)
    return W

def solve_orders(conf, sg, w, timeout_ms=20000):
    nh = conf.nh
    m = len(sg)
    W = class_forms(conf, sg)
    Wn = [[ev(W[s][x], w) for x in range(nh)] for s in range(m)]
    M = [sum(Wn[s]) for s in range(m)]
    sol = z3.Solver()
    sol.set("timeout", timeout_ms)
    P = [[z3.Int("p_%d_%d" % (s, x)) for x in range(nh)] for s in range(m)]
    left = []
    for s in range(m):
        for x in range(nh):
            sol.add(P[s][x] >= 0, P[s][x] < nh)
        sol.add(z3.Distinct(P[s]))
        left.append([z3.Sum([z3.If(P[s][y] < P[s][x], Wn[s][y], 0) for y in range(nh) if y != x]) for x in range(nh)])
    for s in range(m - 1):
        d = w[sg[s + 1]]
        for x in range(nh):
            if Wn[s][x] > d:
                lx = left[s][x]
                rx = M[s] - lx - Wn[s][x]
                sol.add(z3.Or([z3.And(left[s + 1][y] <= lx, M[s + 1] - left[s + 1][y] - Wn[s + 1][y] <= rx) for y in range(nh)]))
    if sol.check() != z3.sat:
        return None
    md = sol.model()
    orders = []
    for s in range(m):
        ps = [md.eval(P[s][x]).as_long() for x in range(nh)]
        orders.append(sorted(range(nh), key=lambda x: ps[x]))
    return orders

def orders_cone(conf, sg, orders, w):
    """Cono por emparejamiento de cortes: para cada corte de pi_{s+1}, un corte de pi_s en la ventana."""
    W = class_forms(conf, sg)
    cone = []
    for s in range(len(sg) - 1):
        d = form(conf, rs=[sg[s + 1]])
        cs = []; acc = form(conf)
        for x in orders[s][:-1]:
            acc = add(acc, W[s][x]); cs.append(acc)
        acc = form(conf)
        for x in orders[s + 1][:-1]:
            acc = add(acc, W[s + 1][x])
            lp = ev(acc, w)
            best = None
            for c in cs:
                lv = ev(c, w)
                if lp <= lv <= lp + w[sg[s + 1]]:
                    # preferir el emparejamiento con mas holgura
                    slack = min(lv - lp, lp + w[sg[s + 1]] - lv)
                    if best is None or slack > best[0]: best = (slack, c)
            if best is None:
                return None
            cone.append(sub(best[1], acc))
            cone.append(sub(add(acc, d), best[1]))
    return cone

def sigma_candidates(conf, w):
    k = conf.k
    seen = []
    for f in range(k):
        rest = sorted([r for r in range(k) if r != f], key=lambda r: -w[r])
        seen.append(tuple([f] + rest))
    for sg in itertools.permutations(range(k)):
        if sg not in seen: seen.append(sg)
    return seen

def find_A2(conf, w, max_sigmas=None):
    for i, sg in enumerate(sigma_candidates(conf, w)):
        if max_sigmas is not None and i >= max_sigmas: break
        orders = solve_orders(conf, sg, w)
        if orders is not None:
            cone = orders_cone(conf, sg, orders, w)
            assert cone is not None, "cobertura sin emparejamiento"
            return ("A2", sg, orders), cone
    return None

if __name__ == "__main__":
    k = 4
    rl = rlines_from_triples(k, [])
    idx = {l: i for i, l in enumerate(rl)}
    g = lambda a, b, c, d: (idx[frozenset((a, b))], idx[frozenset((c, d))])
    host, nh = hosts_from_groups(len(rl), [g(0,1,2,3), g(0,2,1,3), g(0,3,1,2)])
    conf = Conf(k, rl, host, nh)
    print("GP4 Fano con familias A, C, A2")
    t0 = time.time()
    ok, cons = cover(conf, families=(find_A, find_C, find_A2), tmax=1500)
    print("resultado", ok, "seg %.1f" % (time.time() - t0))
    if ok is False:
        print("punto sin construccion:", cons[0])
