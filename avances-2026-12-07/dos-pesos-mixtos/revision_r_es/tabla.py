"""Arma las tablas de la revisión desde los registros de todos.py, residuo.py, cruce_construir2.py
y es_sin_orden.py.

Uso: python3 tabla.py
"""
import ast
import re
from collections import Counter

AQUI = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'


def lineas(nombre):
    for li in open(AQUI + '/' + nombre, encoding='utf-8'):
        mo = re.match(r'^n (\d+) m (\d+) (\{.*\})', li)
        if mo:
            yield int(mo.group(1)), int(mo.group(2)), ast.literal_eval(mo.group(3))


def miles(x):
    return f'{x:,}'.replace(',', '.')


def tabla_todos():
    print('## Tarea 2: todo vector con holgura >= 0 (V3 >= 1)\n')
    print('| n | m | vectores | R-es | R-ew | alguna | construcciones es (P+ / P / n5 / S) | '
          'construcciones ew (P+ / P / n5 / S) | fallas |')
    print('|---|---|---|---|---|---|---|---|---|')
    tot = Counter()
    tot0 = Counter()
    for n in (5, 7, 9):
        for _, m, d in lineas(f'todos_n{n}.log'):
            g = 'V3>=1 '
            r = {md: [d.get(g + 'A ' + md + ' ' + b, 0) for b in ('P+', 'P', 'n5', 'S')] for md in ('es', 'ew')}
            fallas = sum(v for k, v in d.items() if 'FALLA' in k)
            for md in ('es', 'ew'):
                assert d.get(g + 'B ' + md, 0) == sum(r[md]), (n, m, md)
            fila = dict(vec=d.get(g + 'vectores', 0), res=d.get(g + 'vectores R-es', 0),
                        rew=d.get(g + 'vectores R-ew', 0), alg=d.get(g + 'vectores R-es o R-ew', 0), f=fallas)
            for md in ('es', 'ew'):
                for b, v in zip(('P+', 'P', 'n5', 'S'), r[md]):
                    fila[md + b] = v
            tot.update(fila)
            g0 = 'V3=0 '
            tot0.update(dict(vec=d.get(g0 + 'vectores', 0), res=d.get(g0 + 'vectores R-es', 0),
                             rew=d.get(g0 + 'vectores R-ew', 0), alg=d.get(g0 + 'vectores R-es o R-ew', 0),
                             es=sum(v for k, v in d.items() if k.startswith(g0 + 'A es ')),
                             ew=sum(v for k, v in d.items() if k.startswith(g0 + 'A ew ')),
                             f=sum(v for k, v in d.items() if 'FALLA' in k and k.startswith(g0))))
            print(f"| {n} | {m} | {miles(fila['vec'])} | {miles(fila['res'])} | {miles(fila['rew'])} | "
                  f"{miles(fila['alg'])} | {' / '.join(miles(v) for v in r['es'])} | "
                  f"{' / '.join(miles(v) for v in r['ew'])} | {fallas} |")
    t = tot
    es = [t['es' + b] for b in ('P+', 'P', 'n5', 'S')]
    ew = [t['ew' + b] for b in ('P+', 'P', 'n5', 'S')]
    print(f"| total | | {miles(t['vec'])} | {miles(t['res'])} | {miles(t['rew'])} | {miles(t['alg'])} | "
          f"{' / '.join(miles(v) for v in es)} | {' / '.join(miles(v) for v in ew)} | {t['f']} |")
    print()
    print('construcciones A con V3 >= 1: es', miles(sum(es)), ', ew', miles(sum(ew)), ', total', miles(sum(es) + sum(ew)))
    print('V3 = 0:', {k: miles(v) for k, v in tot0.items()}, ', total', miles(tot0['es'] + tot0['ew']))
    print('las versiones B repiten cada construcción: mismas cifras, sin fallas')
    print()


def tabla_residuo():
    print('## Tarea 3: residuo de R y R′ (modelo por punto, C >= 1, V3 >= 1)\n')
    print('| n | m | residuo (sat / Δ≤1 / otro) | R-es | R-ew | alguna | quedan (sat / Δ≤1 / otro) | (F, Z*) es / ew |')
    print('|---|---|---|---|---|---|---|---|')
    tot = Counter()
    disc = 0
    for n in (5, 7, 9, 11):
        for _, m, d in lineas(f'residuo_n{n}.log'):
            disc += d.get('DISCREPA R', 0) + d.get('DISCREPA R′', 0)
            res = d.get('residuo', 0)
            if res == 0:
                continue
            assert sum(v for k, v in d.items() if 'FALLA' in k) == 0, (n, m)
            f = {}
            for cl in ('saturado', 'holgura<=1', 'otro'):
                f['c' + cl] = d.get('cubre ' + cl, 0)
                f['q' + cl] = d.get('queda ' + cl, 0)
            f['res'] = res
            f['es'] = d.get('R-es', 0)
            f['ew'] = d.get('R-ew', 0)
            f['alg'] = sum(d.get('cubre ' + cl, 0) for cl in ('saturado', 'holgura<=1', 'otro'))
            f['fes'] = sum(v for k, v in d.items() if k.startswith('A es '))
            f['few'] = sum(v for k, v in d.items() if k.startswith('A ew '))
            assert f['res'] == f['alg'] + sum(f['q' + cl] for cl in ('saturado', 'holgura<=1', 'otro'))
            tot.update(f)
            rc = ' / '.join(str(f['c' + cl] + f['q' + cl]) for cl in ('saturado', 'holgura<=1', 'otro'))
            qc = ' / '.join(str(f['q' + cl]) for cl in ('saturado', 'holgura<=1', 'otro'))
            print(f"| {n} | {m} | {res} ({rc}) | {f['es']} | {f['ew']} | {f['alg']} | {qc} | {miles(f['fes'])} / {miles(f['few'])} |")
    t = tot
    rc = ' / '.join(str(t['c' + cl] + t['q' + cl]) for cl in ('saturado', 'holgura<=1', 'otro'))
    qc = ' / '.join(str(t['q' + cl]) for cl in ('saturado', 'holgura<=1', 'otro'))
    print(f"| total | | {t['res']} ({rc}) | {t['es']} | {t['ew']} | {t['alg']} | {qc} | {miles(t['fes'])} / {miles(t['few'])} |")
    print()
    print('cubiertos por clase: saturado', t['csaturado'], ', holgura <= 1', t['cholgura<=1'], ', otro', t['cotro'])
    print('discrepancias con las cajas negras de R y R′:', disc)
    print()


def tabla_cruce():
    print('## Cruce con construir2\n')
    ult = {}
    for li in open(AQUI + '/cruce_construir2.log', encoding='utf-8'):
        mo = re.match(r'^n (\d+) m (\d+) (\{.*\})', li)
        if mo:
            ult[int(mo.group(1))] = ast.literal_eval(mo.group(3))
    tot = Counter()
    for n, d in sorted(ult.items()):
        print('n', n, {k: miles(v) for k, v in d.items()})
        tot.update(d)
    print('total', {k: miles(v) for k, v in tot.items()})


def tabla_es_sin_orden():
    print('\n## DS′ con es = 1 cuando R-es pide h* >= 2\n')
    print('| n | m | R-es solo con h* >= 2 | DS′ con es, verificada | sin DS′ con es | en el modelo | fuera del modelo |')
    print('|---|---|---|---|---|---|---|')
    ult = {}
    for n, m, d in lineas('es_sin_orden.log'):
        ult[n] = (m, d)                     # el registro acumula por n: vale la última línea
    tot = Counter()
    for n, (m, d) in sorted(ult.items()):
        f = [d.get(k, 0) for k in ('R-es solo con h* >= 2', 'con solución de DS′ con es, verificada',
                                   'sin solución de DS′ con es', 'sin solución de DS′ con es, en el modelo',
                                   'sin solución de DS′ con es, fuera del modelo')]
        assert f[0] == f[1] + f[2] and f[2] == f[3] + f[4] and 'tope' not in d
        tot.update(dict(enumerate(f)))
        print(f'| {n} | <= {m} | ' + ' | '.join(miles(x) for x in f) + ' |')
    print('| total | | ' + ' | '.join(miles(tot[i]) for i in range(5)) + ' |')
    sin = [li for li in open(AQUI + '/es_sin_orden.log', encoding='utf-8') if li.startswith('SIN DS')]
    modelo = [li for li in sin if 'fuera' not in li]
    print('\nsin DS′ con es y en el modelo:', len(modelo), ', de ellos con R-ew:', sum('R-ew' in li and 'sin R-ew' not in li for li in modelo))
    print('sin DS′ con es y sin R-ew:', sum('sin R-ew' in li for li in sin),
          ', de ellos en el modelo:', sum('sin R-ew' in li for li in modelo))


if __name__ == '__main__':
    tabla_todos()
    tabla_residuo()
    tabla_cruce()
    tabla_es_sin_orden()
