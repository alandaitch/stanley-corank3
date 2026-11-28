"""Barrido sobre geometrías reales de PG(2,q) con un punto de peso a.

Para cada geometría y cada posición no equivalente de p (por perfil de rayos
y exteriores), y cada peso a, prueba:
  D2 : D'' firmado directo sobre la geometría ponderada (constructor de las
       pruebas para a=3,4,5 en el régimen residual).
  PEG: pegado (15) con el ideal D' de Q y varios órdenes de rayos.
  SOM: criterio de sombras (palabra por diagonales) + marcas.
Cada ideal obtenido se verifica con el verificador propio contra el vector h
calculado por definición. Registra las fallas y el régimen de cada caso.
Uso: python3 barrido.py SEMILLA CANTIDAD PESOS(coma) [qmax]
"""
import sys, random, json, time
from collections import Counter
from nucleo import *

def gen_geometries(rng, count, qs):
    out = []
    for q in qs:
        P = pg_points(q)
        out.append(('PG%d' % q, P, q))
        # afín
        Lall = lines_of(P, q)
        ell = next(iter(Lall))
        out.append(('AG%d' % q, [P[i] for i in range(len(P)) if i not in ell], q))
    while len(out) < count:
        q = rng.choice(qs)
        P = pg_points(q)
        Lall = lines_of(P, q)
        kind = rng.choice(['azar', 'rayos', 'exterior', 'rectas', 'menos'])
        if kind == 'azar':
            m = rng.randint(5, len(P))
            S = set(rng.sample(range(len(P)), m))
        elif kind == 'rayos':
            c = rng.randrange(len(P))
            through = [L for L in Lall if c in L]
            r = rng.randint(2, min(len(through), 6))
            S = {c}
            for L in rng.sample(through, r):
                keep = rng.randint(2, len(L))
                S |= set(rng.sample(sorted(L), keep)) | {c}
            S |= set(rng.sample(range(len(P)), rng.randint(0, len(P)//3)))
        elif kind == 'exterior':
            L = rng.choice(Lall)
            S = set(L)
            S |= set(rng.sample(range(len(P)), rng.randint(2, len(P)//2)))
        elif kind == 'rectas':
            S = set()
            for L in rng.sample(Lall, rng.randint(2, min(6, len(Lall)))):
                S |= set(L)
        else:
            S = set(range(len(P))) - set(rng.sample(range(len(P)), rng.randint(1, max(1, len(P)//4))))
        pts = [P[i] for i in sorted(S)]
        if len(pts) < 4:
            continue
        L = lines_of(pts, q)
        if any(len(l) == len(pts) for l in L):
            continue
        out.append((kind + str(q), pts, q))
    return out

def profile(npts, lines, p):
    rays, ext = pointed(npts, lines, p)
    return (tuple(sorted((len(r) for r in rays), reverse=True)), tuple(sorted((len(l) for l in ext), reverse=True)))

def regime(npts, lines, p, a):
    rays, ext = pointed(npts, lines, p)
    g = sorted((len(r) for r in rays), reverse=True)
    es = sorted((len(l) for l in ext), reverse=True)
    W = npts-1
    w = [1]*npts; w[p] = a
    sd = signed_data(npts, lines, w)
    return dict(W=W, rays=g, s=len(g), e=len(es), H=es[0] if es else 0,
                dl={j: sum(1 for x in es if x >= j) for j in range(3, 9)},
                g3=g[2] if len(g) >= 3 else 0, J=sd['J'], k=sd['k'], K=sd['K'],
                bprime=sd['bprime'], minbeta=min(sd['beta'].values()) if sd['beta'] else 0)

def claimed_D2(a, rg):
    """Régimen en que la prueba escrita afirma que D'' alcanza (sin paredes)."""
    if a == 3:
        return rg['dl'][3] >= 3 and rg['J'] < rg['k'] and rg['e'] >= rg['W']+2
    return False

def try_D2(npts, lines, w, h):
    sd = signed_data(npts, lines, w)
    if sd['J'] >= sd['k']:
        return None, 'J>=k'
    if any(v < 0 for v in sd['beta'].values()):
        return None, 'beta negativo'
    try:
        ch = dprime(sd['K'], sd['k'], sd['R'], poda=True) if sd['J'] > 0 else []
        I = chains_to_ideal(sd['n'], sd['k'], ch)
    except Falla as ex:
        return None, str(ex)
    ok, why = verify_ideal(I, h)
    if not ok:
        return None, 'VERIFICADOR: ' + why
    return I, 'ok'

def orders(g, rng):
    base = sorted(g, reverse=True)
    yield base
    yield base[::-1]
    if len(base) >= 2:
        yield [base[1]] + base[2:] + [base[0]]
        yield [base[0]] + base[2:] + [base[1]]
    for _ in range(3):
        x = base[:]; rng.shuffle(x); yield x

def try_glue(npts, lines, p, a, h, rng):
    nq, lq, pos = remove_point(npts, lines, p)
    rays, ext = pointed(npts, lines, p)
    g = [len(r) for r in rays]
    if is_rank2(nq, lq):
        E = staircase(sorted(g))
        I = [(x, y, z) for (x, y) in E for z in range(a)]
        ok, why = verify_ideal(I, h)
        return (I if ok else None), ('rango2 ' + why)
    IQ = ideal_unit(nq, lq)
    for o in orders(g, rng):
        E = staircase(o)
        I = glue(E, IQ, a)
        if I is not None:
            ok, why = verify_ideal(I, h)
            if ok:
                return I, 'ok'
            return None, 'VERIFICADOR pegado: ' + why
    return None, 'sin inclusión'

def try_shadow(npts, lines, p, a, h):
    rays, ext = pointed(npts, lines, p)
    g = sorted((len(r) for r in rays), reverse=True)
    es = [len(l) for l in ext]
    F = {}
    for l in es:
        for j in range(1, l-1):
            F[j] = F.get(j, 0)+(l-1-j)
    word = find_word(g, F)
    if word is None:
        return None, 'sin palabra'
    try:
        I = shadow_ideal(g, es, word, a)
    except Falla as ex:
        return None, str(ex)
    ok, why = verify_ideal(I, h)
    return (I if ok else None), ('ok' if ok else 'VERIFICADOR sombras: ' + why)

def main():
    seed = int(sys.argv[1]); count = int(sys.argv[2])
    pesos = [int(x) for x in sys.argv[3].split(',')]
    qmax = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    qs = [q for q in (2, 3, 5, 7) if q <= qmax]
    rng = random.Random(seed)
    geos = gen_geometries(rng, count, qs)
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
            # el pegado no depende de a: estadística independiente
            hh = hvector_dual(npts, lines, [1 if x != p else 2 for x in range(npts)])
            Ig, wg = try_glue(npts, lines, p, 2, hh, rng)
            st['pegado (cualquier a) ' + ('ok' if Ig is not None else 'falla')] += 1
            if Ig is None:
                Is, ws = try_shadow(npts, lines, p, 2, hh)
                st['sin pegado: sombras ' + ('ok' if Is is not None else 'falla')] += 1
                if 'VERIFICADOR' in wg or 'VERIFICADOR' in ws:
                    fallas.append(dict(tipo='verificador', nombre=name, why=[wg, ws]))
            for a in pesos:
                w = [1]*npts; w[p] = a
                h = hvector_dual(npts, lines, w)
                rg = regime(npts, lines, p, a)
                st['casos a=%d' % a] += 1
                I, why = try_D2(npts, lines, w, h)
                if I is not None:
                    st['D2 ok a=%d' % a] += 1
                    continue
                st['D2 falla a=%d' % a] += 1
                if 'VERIFICADOR' in why:
                    fallas.append(dict(tipo='D2 verificador', nombre=name, q=q, pts=pts, p=p, a=a, why=why))
                if claimed_D2(a, rg):
                    st['D2 falla EN REGIMEN a=%d' % a] += 1
                    fallas.append(dict(tipo='D2 en régimen', nombre=name, q=q, pts=pts, p=p, a=a, why=why, rg=rg))
                I2, why2 = try_glue(npts, lines, p, a, h, rng)
                if I2 is not None:
                    st['pegado ok a=%d' % a] += 1
                    continue
                I3, why3 = try_shadow(npts, lines, p, a, h)
                if I3 is not None:
                    st['sombras ok a=%d' % a] += 1
                    continue
                st['NINGUNO a=%d' % a] += 1
                fallas.append(dict(tipo='ninguno', nombre=name, q=q, pts=pts, p=p, a=a,
                                   why=[why, why2, why3], rg=rg))
        st['geometrias'] += 1
    st['segundos'] = int(time.time()-t0)
    print(json.dumps(dict(st), indent=1, ensure_ascii=False))
    with open('barrido_fallas_%d_%s.json' % (seed, sys.argv[3].replace(',', '-')), 'w') as fh:
        json.dump(fallas, fh, ensure_ascii=False, default=str)
    for f in fallas[:30]:
        print({k: v for k, v in f.items() if k != 'pts'})

if __name__ == '__main__':
    main()
