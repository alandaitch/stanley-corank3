"""Segundo barrido: regímenes de las pruebas y constructores independientes de a.

Para cada geometría real y cada posición no equivalente de p:
  - TAB: tablero de rayos (independiente de a), verificado con a en PESOS;
  - para a en PESOS: D'' firmado; se clasifica la falla (vida / falta f_p / otra)
    y se cruza con los regímenes donde las pruebas afirman la vida:
      R3 : a=3, delta3>=3, J<k, e>=W+2        (D'' completo afirmado)
      R4 : a=4, J<k, e>=W+2, g3>=3, #ext>=4 >=3 (vida afirmada)
      R5 : a=5, J<k, e>=W+2, g3>=3, #ext>=3 >=4, #ext>=4 >=3, #ext>=5 >=2 (vida)
      RG : a>=4, J<k, k>=11a                   (vida afirmada, reducción general)
  - si nada de lo anterior da ideal, pegado (15) y sombras.
Uso: python3 barrido2.py SEMILLA CANTIDAD PESOS
"""
import sys, random, json, time
from collections import Counter
from nucleo import *
import nucleo
from barrido import gen_geometries, profile, try_glue, try_shadow

def gen_dense(rng, count):
    out = []
    for q in (5, 7):
        P = pg_points(q); Lall = lines_of(P, q)
        for _ in range(count):
            kind = rng.choice(['menos', 'menos', 'rectas', 'rectas_y_azar', 'menos_rectas'])
            if kind == 'menos':
                S = set(range(len(P))) - set(rng.sample(range(len(P)), rng.randint(1, len(P)//2)))
            elif kind == 'rectas':
                S = set()
                for L in rng.sample(Lall, rng.randint(3, 9)):
                    S |= set(L)
            elif kind == 'rectas_y_azar':
                S = set()
                for L in rng.sample(Lall, rng.randint(2, 5)):
                    S |= set(L)
                S |= set(rng.sample(range(len(P)), rng.randint(3, len(P)//2)))
            else:
                S = set(range(len(P)))
                for L in rng.sample(Lall, rng.randint(1, 4)):
                    S -= set(rng.sample(sorted(L), rng.randint(1, len(L))))
            pts = [P[i] for i in sorted(S)]
            if len(pts) < 5:
                continue
            L = lines_of(pts, q)
            if any(len(l) == len(pts) for l in L):
                continue
            out.append((kind+str(q), pts, q))
    return out

def feats(npts, lines, p, a):
    rays, ext = pointed(npts, lines, p)
    g = sorted((len(r) for r in rays), reverse=True)
    es = [len(l) for l in ext]
    W = npts-1
    w = [1]*npts; w[p] = a
    sd = signed_data(npts, lines, w)
    c = lambda t: sum(1 for x in es if x >= t)
    return dict(W=W, g3=g[2] if len(g) > 2 else 0, e=len(es), J=sd['J'], k=sd['k'],
                c3=c(3), c4=c(4), c5=c(5), H=max(es) if es else 0)

def regimes(a, f):
    R = []
    base = f['J'] < f['k'] and f['e'] >= f['W']+2
    if a == 3 and f['c3'] >= 3 and base:
        R.append('R3')
    if a == 4 and base and f['g3'] >= 3 and f['c4'] >= 3:
        R.append('R4')
    if a == 5 and base and f['g3'] >= 3 and f['c3'] >= 4 and f['c4'] >= 3 and f['c5'] >= 2:
        R.append('R5')
    if a >= 4 and f['J'] < f['k'] and f['k'] >= 11*a:
        R.append('RG')
    return R

def main():
    seed = int(sys.argv[1]); count = int(sys.argv[2])
    pesos = [int(x) for x in sys.argv[3].split(',')]
    rng = random.Random(seed)
    geos = gen_dense(rng, count) + gen_geometries(rng, count, (3, 5, 7))
    st = Counter(); fallas = []
    t0 = time.time()
    for name, pts, q in geos:
        npts = len(pts); lines = lines_of(pts, q)
        check_linear_space(npts, lines)
        seen = set()
        for p in range(npts):
            pr = profile(npts, lines, p)
            if pr in seen:
                continue
            seen.add(pr)
            st['posiciones'] += 1
            rays, ext = pointed(npts, lines, p)
            gs = [len(r) for r in rays]; es = [len(l) for l in ext]
            tab_ok = True
            for a in pesos:
                w = [1]*npts; w[p] = a
                h = hvector_dual(npts, lines, w)
                # tablero
                try:
                    I, info = tablero_ideal(gs, es, a)
                    ok, why = verify_ideal(I, h)
                    if not ok:
                        fallas.append(dict(tipo='TAB verificador', nombre=name, pts=pts, p=p, a=a, why=why))
                        tab_ok = False
                except Falla as ex:
                    tab_ok = False
                    budget = info_b = None
                    sd_e = len(es); g2 = sorted(gs, reverse=True)[1]
                    k_ = sum(gs)-max(gs); J_ = max(es)-2
                    claim = sd_e >= k_//2 + comb(J_, 2) + J_*(g2-1)
                    st['TAB falla' + (' CON PRESUPUESTO' if claim else '')] += 1
                    if claim:
                        fallas.append(dict(tipo='TAB con presupuesto', nombre=name, pts=pts, p=p, a=a, why=str(ex)))
                # D''
                f = feats(npts, lines, p, a)
                R = regimes(a, f)
                sd = signed_data(npts, lines, w)
                okD = False
                if sd['J'] < sd['k'] and all(v >= 0 for v in sd['beta'].values()):
                    try:
                        ch = dprime(sd['K'], sd['k'], sd['R'], poda=True) if sd['J'] > 0 else []
                        I = chains_to_ideal(sd['n'], sd['k'], ch)
                        ok, why = verify_ideal(I, h)
                        if not ok:
                            fallas.append(dict(tipo='D2 verificador', nombre=name, pts=pts, p=p, a=a, why=why))
                        okD = ok
                        reason = 'ok' if ok else 'verificador'
                    except Falla as ex:
                        reason = str(ex).split(' en ronda')[0]
                else:
                    reason = 'fuera (J>=k o beta<0)'
                st['a=%d D2 %s' % (a, reason)] += 1
                for r in R:
                    st['a=%d %s casos' % (a, r)] += 1
                    st['a=%d %s D2 %s' % (a, r, reason)] += 1
                    if (r == 'R3' and not okD) or (r != 'R3' and reason.startswith('vida')):
                        fallas.append(dict(tipo='régimen '+r, nombre=name, pts=pts, p=p, a=a, why=reason, f=f))
            st['TAB ok en todos los pesos' if tab_ok else 'TAB no'] += 1
            if not tab_ok:
                hh = hvector_dual(npts, lines, [1 if x != p else 2 for x in range(npts)])
                Ig, wg = try_glue(npts, lines, p, 2, hh, rng)
                if Ig is None:
                    Is, ws = try_shadow(npts, lines, p, 2, hh)
                    st['sin TAB ni pegado: sombras ' + ('ok' if Is is not None else 'falla')] += 1
                    if Is is None:
                        fallas.append(dict(tipo='sin constructor independiente de a', nombre=name, pts=pts, p=p))
                else:
                    st['sin TAB: pegado ok'] += 1
        st['geometrias'] += 1
    st['segundos'] = int(time.time()-t0)
    print(json.dumps(dict(sorted(st.items())), indent=1, ensure_ascii=False))
    with open('barrido2_fallas_%d.json' % seed, 'w') as fh:
        json.dump(fallas, fh, ensure_ascii=False, default=str)
    for f in fallas[:40]:
        print({k: v for k, v in f.items() if k != 'pts'})

if __name__ == '__main__':
    main()
