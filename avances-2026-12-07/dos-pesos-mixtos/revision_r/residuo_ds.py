# DS′ con z3 sobre el residuo de la hipótesis R.
# Uso: python3 residuo_ds.py SEGUNDOS archivo1.jsonl [archivo2.jsonl ...]
#      python3 residuo_ds.py SEGUNDOS n,m,H,C,V,V3 [n,m,H,C,V,V3 ...]
# Para cada vector:
#   1. ds_prima.resolver2 (modelo del autor). Si hay solución: construir2, constructor
#      independiente de lib_seg y tres verificadores para todo w >= a.
#   2. lib_seg.resuelve_ds (modelo independiente de la revisión de SEGMENTOS). Debe
#      coincidir con el paso 1 en sat o unsat.
#   3. Si DS′ no tiene solución: DS″ de bandas.resolver3, verificado con el verificador
#      propio y las unidades U de la solución.
import sys
import json
import time
from collections import Counter
import lib_r as L
import bandas


def verifica_ds(n, m, H, C, V, V3, sol):
    """sol de resolver2. Devuelve los rasgos de la solución."""
    P = L.construir2(sol)
    uq = {n - 3} if sol['es'] + sol['ew'] == 1 else set()
    fallas = L.verifica(P, n, m, H, C, V, V3, sol['c'][n - 1], unidades=uq)
    L.exige(not fallas, 'verificador propio', fallas[:5])
    L.verificar_autor(P, n, m, H, C, V, V3, sol)
    sls = dict(n=n, m=m, s=sol['s'], h=sol['h'], t=sol['t'], g=sol['g'], c=sol['ct'], v=sol['v'],
               z=sol['z'], gam=sol['ga'], es=sol['es'], ew=sol['ew'], gl=sol['gl'])
    d, f2, usa = L.lib_seg.comprueba_sol(sls, vector=(H, C, V, V3))
    L.exige(d == P, 'lib_seg.construye difiere de construir2')
    L.exige(not f2, 'lib_seg.verifica', f2[:5])
    r = []
    if sol['es']:
        r.append('es')
    if sol['ew']:
        r.append('ew')
    if sum(sol['g']) + sol['gl']:
        r.append('colgante')
    return r


def verifica_ds2(n, m, H, C, V, V3, sol, val):
    """Solución del modelo independiente lib_seg."""
    d, f2, usa = L.lib_seg.comprueba_sol(sol, val, vector=(H, C, V, V3))
    L.exige(not f2, 'lib_seg.verifica (modelo propio)', f2[:5])
    uq = {n - 3} if sol['es'] + sol['ew'] == 1 else set()
    c_ult = sol['c'][n - 1] + sol['gam'][n - 1]
    fallas = L.verifica(d, n, m, H, C, V, V3, c_ult, unidades=uq)
    L.exige(not fallas, 'verificador propio (modelo lib_seg)', fallas[:5])


def main():
    seg = int(sys.argv[1])
    vectores = []
    for a in sys.argv[2:]:
        if a.endswith('.jsonl'):
            for linea in open(a):
                x = json.loads(linea)
                vectores.append((tuple(x['v']), x['clase']))
        else:
            v = tuple(int(t) for t in a.split(','))
            vectores.append((v, 'pedido'))
    tot = Counter()
    t0 = time.time()
    for vec, clase in vectores:
        n, m, H, C, V, V3 = vec
        D = L.holgura(*vec)
        s1 = L.resolver2(n, m, H, C, V, V3, tope=seg)
        s2 = L.lib_seg.resuelve_ds(n, m, H, C, V, V3, timeout_ms=seg * 1000)
        e1 = 'sat' if isinstance(s1, dict) else ('unsat' if s1 is None else 'tope')
        e2 = 'sat' if isinstance(s2, tuple) else s2
        rasgos = []
        if e1 == 'sat':
            rasgos = verifica_ds(n, m, H, C, V, V3, s1)
        if e2 == 'sat':
            verifica_ds2(n, m, H, C, V, V3, *s2)
        acuerdo = (e1 == e2) or 'tope' in (e1, e2) or 'unknown' in (e1, e2)
        L.exige(acuerdo, 'los dos modelos DS′ difieren', vec, e1, e2)
        extra = ''
        if e1 != 'sat' and e2 != 'sat':
            s3 = bandas.resolver3(n, m, H, C, V, V3, tope=seg)
            if isinstance(s3, dict):
                P = bandas.construir3(s3)
                f3 = L.verifica(P, n, m, H, C, V, V3, s3['c'][n - 1], unidades=set(s3['U']))
                L.exige(not f3, 'DS″: verificador propio', f3[:5])
                bandas.verificar3(P, s3, H, C, V, V3)
                extra = 'DS″ sat U=%s' % (s3['U'],)
                tot['ds2_sat'] += 1
            else:
                extra = 'DS″ %s' % ('unsat' if s3 is None else 'tope')
                tot['ds2_' + ('unsat' if s3 is None else 'tope')] += 1
        tot[(clase, e1, e2)] += 1
        print(vec, 'clase', clase, 'Delta', D, 'DS′(autor)', e1, 'DS′(lib_seg)', e2, rasgos, extra,
              round(time.time() - t0, 1), flush=True)
    print('RESUMEN', len(vectores), 'vectores')
    for k, v in sorted(tot.items(), key=str):
        print('   ', k, v)


if __name__ == '__main__':
    main()
