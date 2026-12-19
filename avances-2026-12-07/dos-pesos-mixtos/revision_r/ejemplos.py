# Detalle de vectores del residuo para las observaciones O3 y O5 y los vectores pedidos.
# Para cada vector y cada F que cumple (E):
#   - estado de (F) y acceso;
#   - construcción canónica del Teorema R con esa F (tres verificadores), con e;
#   - DS′ del modelo lib_seg con F fija y es = ew = 0 (z3).
# Además muestra la columna libre y los rasgos de la solución de ds_prima.resolver2.
# Uso: python3 ejemplos.py SEGUNDOS n,m,H,C,V,V3 [n,m,H,C,V,V3 ...]
import sys
import lib_r as L
from negativos import F_candidatas, construir_sin_F, ds_con_F

seg = int(sys.argv[1])
for a in sys.argv[2:]:
    vec = tuple(int(t) for t in a.split(','))
    n, m, H, C, V, V3 = vec
    print(vec, 'modelo por punto', L.factible(*vec), 'Delta', L.holgura(*vec), 'F admitidas', L.admitidas(*vec))
    for F, okF, okE in F_candidatas(*vec):
        if not okE:
            continue
        acc = L.acc_formula(*F)
        if okF:
            L.control_completo(n, m, H, C, V, V3, F)
            cons = 'pasa (F admitida)'
        else:
            r = construir_sin_F(vec, F)
            cons = '%s, e = %s, vía %s' % (r[0], r[1], r[2]) if r[0] == 'pasa' else 'falla %s' % (r[1],)
        ds = ds_con_F(vec, F, seg)
        print('   F', F, 'acc', acc, '(F)', okF, '| construcción canónica:', cons, '| DS′ con F fija, es = ew = 0:', ds)
    s = L.resolver2(n, m, H, C, V, V3, tope=seg)
    if isinstance(s, dict):
        Fs = (s['c'][n - 1], s['v'][n - 1], s['z'][n - 1])
        print('   resolver2: columna libre', Fs, 'es', s['es'], 'ew', s['ew'], 'colgantes', sum(s['g']) + s['gl'],
              'ternas de R_{p-1}', s['c'][n - 2] + s['ga'][n - 2])
    else:
        print('   resolver2:', 'unsat' if s is None else 'tope')
