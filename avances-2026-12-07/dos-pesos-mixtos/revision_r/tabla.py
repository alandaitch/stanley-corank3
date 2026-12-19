# Resume los registros cob_*.log y res_*.log en una tabla por (n, m).
# Las filas de res_*.log no tienen construcciones: solo hipótesis R y residuo.
# Las filas de res_dp_*.log usan solo el modelo por punto de lib_seg. Llevan un asterisco.
# Una fila de barrido.factible reemplaza a la de res_dp_*.log con el mismo (n, m).
# Uso: python3 tabla.py
import ast
import glob
import re
from collections import defaultdict, Counter

filas = {}
archivos = sorted(glob.glob('res_dp_*.log'))
archivos += sorted(f for f in glob.glob('cob_*.log') + glob.glob('res_*.log') if not f.startswith('res_dp_'))
for f in archivos:
    for linea in open(f):
        mt = re.match(r"n (\d+) m (\d+) (\{.*?\}) vias (\{.*?\}) e (\{.*?\})", linea)
        if not mt:
            continue
        n, m = int(mt.group(1)), int(mt.group(2))
        d = ast.literal_eval(mt.group(3))
        vias = ast.literal_eval(mt.group(4))
        e = ast.literal_eval(mt.group(5))
        filas[(n, m)] = (d, vias, e, f.startswith('cob_'), f.startswith('res_dp_'))


def fmt(x):
    return '{:,}'.format(x).replace(',', '.')


campos = ['vectores', 'hipotesis_R', 'residuo', 'residuo_delta<=1', 'residuo_saturado', 'residuo_otros',
          'F_admitidas']
print('| $n$ | $m$ | vectores | con hipótesis R | residuo | $\\Delta \\le 1$ | saturado, $\\Delta \\ge 2$ '
      '| otros | $F$ admitidas | construcciones |')
print('|---|---|---|---|---|---|---|---|---|---|')
tot = defaultdict(Counter)
vias_tot = Counter()
e_tot = Counter()
for (n, m) in sorted(filas):
    d, vias, e, con, dp = filas[(n, m)]
    if d.get('vectores', 0) == 0:
        continue
    cons = fmt(d.get('construcciones', 0)) if con else '—'
    print('| %d | %d%s | ' % (n, m, '\\*' if dp else '') + ' | '.join(fmt(d.get(c, 0)) for c in campos)
          + ' | %s |' % cons)
    tot['con construcción' if con else 'solo residuo'].update(d)
    tot['todos'].update(d)
    vias_tot.update(vias)
    e_tot.update(e)
for k in ('con construcción', 'solo residuo', 'todos'):
    d = tot[k]
    cons = fmt(d.get('construcciones', 0)) if k != 'solo residuo' else '—'
    print('| total | %s | ' % k + ' | '.join(fmt(d.get(c, 0)) for c in campos) + ' | %s |' % cons)
if any(filas[k][4] for k in filas):
    print('* solo el modelo por punto de lib_seg (programación dinámica).')
print('vías de las construcciones:', dict(vias_tot))
print('e en las construcciones:', dict(e_tot))
