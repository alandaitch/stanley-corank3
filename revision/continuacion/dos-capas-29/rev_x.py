# Control propio de la Proposición X: cadenas llenas, f_e pisos finos, x gruesos. Verificado contra h.
import sys, random, time, math
from rev_base import Geo, verificar, catalogo
from rev_w import pila_gruesa, todas_rectas, tau_

def cadenas_llenas(R, x):
    J = len(R) - 1
    niveles = []
    for i in range(1, J + 1):
        labs = [x] * (R[i] // x) + ([R[i] % x] if R[i] % x else [])
        niveles.append(labs)
    nch = len(niveles[0]) if niveles else 0
    cad = []
    for t in range(nch):
        c = []
        for labs in niveles:
            if t < len(labs): c.append(labs[t])
            else: break
        cad.append(c)
    return cad

def datos(g, L0i):
    pesos = g.pesos; L0s = g.rectas[L0i]
    n = g.n; K = g.masa(L0s)
    x = sum(1 for p in range(len(pesos)) if pesos[p] == 2 and p not in L0s)
    fe = sum(1 for p in range(len(pesos)) if pesos[p] == 1 and p not in L0s)
    u0 = sum(1 for p in L0s if pesos[p] == 1); a0 = sum(1 for p in L0s if pesos[p] == 2)
    ws = [g.masa(L) for i, L in enumerate(g.rectas) if i != L0i]
    ps = [w // 2 for w in ws]
    J = max(ps) - 2
    R = [0] + [sum(max(p - 1 - i, 0) for p in ps) for i in range(1, max(J, 0) + 1)]
    T = sum(tau_(w) for w in ws)
    AT = sum(n - fe - 2 * j for j in range(1, x + 1))
    B = T - AT
    L4 = sum(1 for w in ws if w >= 4)
    rho = (sum(math.ceil(R[i] / x) for i in range(1, J + 1)) + math.ceil(R[1] / x)) if J >= 1 else 0
    return dict(n=n, K=K, x=x, fe=fe, u0=u0, a0=a0, ws=ws, ps=ps, J=J, R=R, T=T, AT=AT, B=B, L4=L4, rho=rho)

def caso_X(g, L0i, rnd, estrategia):
    d = datos(g, L0i)
    cad = cadenas_llenas(d['R'], d['x']) if d['J'] >= 1 else []
    lp = [(p, w % 2 == 1) for p, w in zip(d['ps'], d['ws'])]
    if d['B'] < 0: return None, 'B<0', d
    if d['fe'] == 0 and d['B'] != 0: return None, 'fe=0 y B!=0', d
    pisos, msg = pila_gruesa(d['n'], d['K'], d['x'], cad, lp, estrategia, rnd, f_e=d['fe'], thin_floor1_twos=d['B'])
    if pisos is None: return None, msg, d
    ok, m2 = verificar(g, pisos, d['K'])
    return ok, m2, d

def main(m, N, seed, estrategia, margen):
    rnd = random.Random(seed)
    cat = catalogo(m)
    items = [(P, lines) for P in cat for lines in cat[P] if P >= 4]
    res = {}
    t0 = time.time(); casos = 0
    while casos < N and time.time() - t0 < 150:
        P, lines = rnd.choice(items)
        if any(len(L) == P for L in lines): continue
        R = todas_rectas(P, lines)
        L0 = sorted(rnd.choice(R))
        pesos = [rnd.choice([1, 2]) for _ in range(P)]
        if not any(pesos[p] == 2 for p in range(P) if p not in L0): continue
        # calcular umbral con u_extra = 0 y después agregar
        def armar(extra):
            pes = pesos + [1] * extra
            gr = [tuple(L) for L in lines if set(L) != set(L0)] + [tuple(L0) + tuple(range(P, P + extra))]
            g = Geo(pes, gr)
            L0i = [i for i, L in enumerate(g.rectas) if L == frozenset(gr[-1])][0]
            return g, L0i
        g, L0i = armar(0)
        d = datos(g, L0i)
        # el umbral depende de u0 sólo vía B? B = T - AT no depende de u0 cuando fe... comprobamos iterando
        extra = 0
        for _ in range(200):
            g, L0i = armar(extra); d = datos(g, L0i)
            need = 2.5 * d['rho'] + 3 * d['L4'] / d['x'] + 5
            if d['fe'] >= 1: need = max(need, 2 * d['B'])
            need += margen
            if d['u0'] >= need: break
            extra += max(1, int(need - d['u0']))
        if d['n'] > 90: continue
        ok, msg, d = caso_X(g, L0i, rnd, estrategia)
        casos += 1
        key = 'ok' if ok is True else ('fallaV' if ok is False else 'fallaX')
        res[key] = res.get(key, 0) + 1
        if d['fe'] > 0 and ok is True: res['ok_fe'] = res.get('ok_fe', 0) + 1
        if d['J'] >= 1 and ok is True: res['ok_lad'] = res.get('ok_lad', 0) + 1
        if ok is not True and res[key] <= 4:
            print('  EJ', key, msg, P, lines, L0, pesos, extra, {k: d[k] for k in ('n', 'K', 'x', 'fe', 'u0', 'a0', 'B', 'rho', 'L4')})
    print('X m=%d seed=%d estr=%s margen=%d:' % (m, seed, estrategia, margen), res, '%.0fs' % (time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]))
