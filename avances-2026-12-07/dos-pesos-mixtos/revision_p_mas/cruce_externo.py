# Cruce de las soluciones propias con dos verificadores ajenos:
#  - segmentos/ds_prima.construir2 y segmentos/ds_alineada.verificar
#    (infraestructura de DS′ en segmentos/, que el encargo permite usar;
#    no es código del Teorema P+ y la revisión de SEGMENTOS no la leyó);
#  - el modelo z3 de DS′ de revision_segmentos/lib_seg.py, con las incógnitas fijas.
# Uso: python3 cruce_externo.py CANT SEMILLA
import os
import random
import sys
import time
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from lib_pmas import construir_y_verificar, conteos, Falla  # noqa: E402

sys.path.insert(0, os.path.join(AQUI, '..', 'segmentos'))
import ds_prima  # noqa: E402
import ds_alineada  # noqa: E402

sys.path.insert(0, os.path.join(AQUI, '..', 'revision_segmentos'))
import lib_seg  # noqa: E402
import z3  # noqa: E402


def perfil_azar(r, nmin, nmax, mmin, mmax, sesgo):
    while True:
        n = r.choice([x for x in range(nmin, nmax + 1) if x % 2 == 0])
        m = r.randint(mmin, mmax)
        pts = []
        for _ in range(n):
            while True:
                k = r.randint(0, m // 2)
                if r.random() < sesgo:
                    h = v = 0
                else:
                    h = r.randint(0, m)
                    v = r.randint(0, m // 2)
                if k + h > n - 1:
                    continue
                rr = m - h - 2 * k - 2 * v
                if rr < 0:
                    continue
                x = rr // 3 if r.random() < 0.6 else r.randint(0, rr // 3)
                pts.append((k, h, v, x))
                break
        if sum(q[0] for q in pts) % 2 or sum(q[1] for q in pts) % 2:
            continue
        if sum(q[1] + q[2] for q in pts) == 0:
            continue
        return n, m, pts


def a_ds_prima(sol):
    s2 = dict(sol)
    s2['ct'] = list(sol['c'])
    s2['ga'] = list(sol['gam'])
    s2['c'] = [a + b for a, b in zip(sol['c'], sol['gam'])]
    return s2


def fijo_z3(sol, d):
    n, m = sol['n'], sol['m']
    S, var, cnt = lib_seg.modelo_ds(n, m, timeout_ms=60000)
    for key in ('s', 'h', 't', 'g', 'c', 'v', 'z', 'gam'):
        for x, val in zip(var[key], sol[key]):
            S.add(x == val)
    for key in ('es', 'ew', 'gl'):
        S.add(var[key] == 0)
    H, C, V, V3 = conteos(sol)
    S.add(cnt['H'] == H, cnt['C'] == C, cnt['V'] == V, cnt['V3'] == V3)
    if S.check() != z3.sat:
        raise Falla('z3 rechaza la solución')
    mdl = S.model()
    val = [[mdl.eval(var['val'][j][i], model_completion=True).as_long() for i in range(m)] for j in range(n)]
    if val != d:
        raise Falla('la cuadrícula de z3 difiere')
    for f in var['solapes']:
        if z3.is_true(mdl.eval(f, model_completion=True)):
            raise Falla('solape en z3')


def main():
    cant, sem = int(sys.argv[1]), int(sys.argv[2])
    r = random.Random(sem)
    res = Counter()
    t0 = time.time()
    for it in range(cant):
        sesgo = 0.85 if it % 2 else 0.0
        n, m, pts = perfil_azar(r, 2, 12, 1, 14, sesgo)
        sol, d, ev = construir_y_verificar(n, m, pts, rng=random.Random(it), parejas='azar',
                                           eleccion='azar', empates='azar')
        H, C, V, V3 = conteos(sol)
        s2 = a_ds_prima(sol)
        P = ds_prima.construir2(s2)
        if P != d:
            raise Falla('ds_prima.construir2 difiere', n, m, pts)
        ds_alineada.verificar(P, n, m, H, C, V, V3, s2)
        res['ds_prima'] += 1
        if it < 600:
            fijo_z3(sol, d)
            res['z3'] += 1
        res['colgantes'] += sum(sol['gam'])
        res['G_movida'] += sum(v for k, v in ev.items() if k in ('G_T1', 'G_T2', 'G_T3', 'G_T4', 'G_TC', 'G_T5'))
        res['con_G'] += ev['G_en_orden']
    print('cruce externo: %s  [%.0f s]' % (dict(res), time.time() - t0))
    print('SIN FALLAS')


if __name__ == '__main__':
    main()
