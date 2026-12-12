# Recta pesada en PG(2,q): L = recta del infinito con pesos arbitrarios, R = AG(2,q) con peso 1.
# Lema de fichas con pesos iguales en R: hace falta un orden r_1..r_{q^2} de los puntos afines y un orden omega
# de las q+1 direcciones tal que, con e_t(u) = cantidad de puntos ya borrados (incluido r_t) en la recta por r_t
# con direccion u, el vector e_{t+1} - e_t tenga entradas en {-1,0,1} y sumas prefijas (en el orden omega) en {0,1}.
import sys, itertools, random, time
sys.setrecursionlimit(10000)

def setup(q):
    pts = [(x, y) for x in range(q) for y in range(q)]
    dirs = [(1, m) for m in range(q)] + [(0, 1)]          # pendientes m y la vertical
    def line_id(p, d):
        x, y = p; dx, dy = d
        if dx == 0: return (len(dirs) - 1, x)
        m = dy % q
        return (m, (y - m * x) % q)                          # (direccion, ordenada al origen)
    lid = {p: [line_id(p, d) for d in dirs] for p in pts}
    return pts, dirs, lid

def search(q, omega, tmax=60, seed=0):
    pts, dirs, lid = setup(q)
    nd = q + 1
    cnt = {}                                                   # borrados por recta
    rng = random.Random(seed)
    order = []
    t0 = time.time()
    nodes = [0]
    def e_of(p):
        return [cnt.get(lid[p][u], 0) + 1 for u in range(nd)]
    def ok(prev_e, new_e):
        s = 0
        for u in omega:
            d = new_e[u] - prev_e[u]
            if d < -1 or d > 1: return False
            s += d
            if s < 0 or s > 1: return False
        return True
    def rec(prev_e, used):
        nodes[0] += 1
        if len(order) == q * q: return True
        if time.time() - t0 > tmax: return None
        cands = [p for p in pts if p not in used]
        rng.shuffle(cands)
        for p in cands:
            ne = e_of(p)
            if prev_e is not None and not ok(prev_e, ne): continue
            order.append(p); used.add(p)
            for u in range(nd): cnt[lid[p][u]] = cnt.get(lid[p][u], 0) + 1
            r = rec(ne, used)
            if r: return True
            for u in range(nd): cnt[lid[p][u]] -= 1
            order.pop(); used.discard(p)
            if r is None: return None
        return False
    r = rec(None, set())
    return r, list(order), nodes[0]

if __name__ == "__main__":
    for q in (2, 3, 5):
        found = False
        for trial in range(40 if q > 3 else 30):
            om = list(range(q + 1)); random.Random(trial).shuffle(om)
            r, order, nodes = search(q, om, tmax=20, seed=trial)
            if r:
                print("q", q, "SOLUCION con omega", om, "nodos", nodes); print("  orden:", order); found = True; break
            if r is False and q <= 3:
                print("q", q, "omega", om, "sin solucion (busqueda completa, nodos %d)" % nodes)
        if not found: print("q", q, "sin solucion hallada en las pruebas")
        sys.stdout.flush()
