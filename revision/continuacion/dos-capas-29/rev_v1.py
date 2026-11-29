# Control de la Proposición V1, la Proposición V1.1 y la Observación de la sección 5 (D′ propio).
import sys, random, itertools, time
from math import comb
from rev_base import catalogo
from rev_w import todas_rectas, tau_
from rev_dprima import dprima, propiedades

def perfil(P, R, pesos, L0):
    w = lambda L: sum(pesos[p] for p in L)
    n = sum(pesos); K = w(L0); H = n - K
    ws = [w(L) for L in R if L != L0]
    return n, K, H, ws

def analiza(n, K, H, ws, f):
    g = (H - f) // 2
    ps = [x // 2 for x in ws]
    Kf = K // 2
    Jf = max(ps) - 2
    bv = Kf * g + comb(g, 2) - sum(comb(p, 2) - 1 for p in ps if p >= 2)
    Va = Jf < g
    Vb = Jf >= 1 and bv >= g // 2 + comb(Jf, 2) + Jf - 1
    return g, ps, Kf, Jf, bv, Va, Vb

def main(m, N, seed):
    rnd = random.Random(seed)
    cat = catalogo(m)
    items = [(P, lines) for P in cat for lines in cat[P] if P >= 4 and not any(len(L) == P for L in lines)]
    st = dict(v1_casos=0, v1_falla=0, v11_casos=0, v11_falla_hip=0, v11_falla_dp=0, obs=0, obs_falla=0)
    t0 = time.time()
    for _ in range(N):
        if time.time() - t0 > 150: break
        P, lines = rnd.choice(items)
        R = todas_rectas(P, lines)
        modo = rnd.random() < 0.5
        if modo:
            # unidades sólo en una recta L0 elegida; resto dobles; agregamos unidades extra en L0 al azar
            L0 = rnd.choice(R)
            pesos = [2 if p not in L0 else rnd.choice([1, 2]) for p in range(P)]
            extra = rnd.randint(0, 6)
            if extra:
                pesos += [1] * extra
                lines2 = [tuple(L) for L in lines if frozenset(L) != L0] + [tuple(sorted(L0)) + tuple(range(P, P + extra))]
                R = todas_rectas(P + extra, lines2)
                L0 = frozenset(tuple(sorted(L0)) + tuple(range(P, P + extra)))
        else:
            pesos = [rnd.choice([1, 2]) for _ in range(P)]
            L0 = None
        w = lambda L: sum(pesos[p] for p in L)
        Kmax = max(w(L) for L in R)
        cands = [L for L in R if w(L) == Kmax]
        if L0 is None: L0 = rnd.choice(cands)
        if w(L0) != Kmax: continue
        n, K, H, ws = perfil(P, R, pesos, L0)
        for f in [H % 2, H % 2 + 2]:
            if f > H: continue
            g, ps, Kf, Jf, bv, Va, Vb = analiza(n, K, H, ws, f)
            if g < 1: continue
            # Observación
            T = sum(tau_(x) for x in ws)
            AT = sum(n - f - 2 * j for j in range(1, g + 1))
            Bb = T - AT
            L4 = sum(1 for x in ws if x >= 4)
            rhs2 = 2 * L4 + (sum(x // 2 for x in ws if x % 2 == 1) - Bb - (K % 2) * g)
            st['obs'] += 1
            if 2 * bv != rhs2: st['obs_falla'] += 1
            if Jf < 1: continue
            if Va and Vb:
                st['v1_casos'] += 1
                cad = dprima(Kf, g, ps)
                e = ['falla'] if cad is None else propiedades(cad, Kf, g, ps)
                if e:
                    st['v1_falla'] += 1
                    print('V1 FALLA', P, lines, pesos, sorted(L0), f, e[:2])
            unidades_en_L0 = all(pesos[p] == 2 for p in range(len(pesos)) if p not in L0)
            if unidades_en_L0 and f == 0:
                st['v11_casos'] += 1
                if not (Va and Vb):
                    st['v11_falla_hip'] += 1
                    print('V1.1 FALLA', P, lines, pesos, sorted(L0), Va, Vb, bv, Jf, g)
    print('m=%d seed=%d' % (m, seed), st, '%.0fs' % (time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
