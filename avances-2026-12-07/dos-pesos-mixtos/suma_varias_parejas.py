# Suma los registros de las partes de control_varias_parejas. Ningún humano revisó este programa.
# Uso: python3 suma_varias_parejas.py ARCHIVO...
import collections
import re
import sys

tot = collections.OrderedDict()
esq = collections.defaultdict(collections.Counter)
tabla = collections.defaultdict(collections.Counter)
orig = 0
n = None
for ruta in sys.argv[1:]:
    for l in open(ruta):
        m = re.match(r'origenes mirados: (\d+)', l)
        if m:
            orig += int(m.group(1))
        m = re.match(r'parejas (\d+): (.*)', l)
        if m:
            n = int(m.group(1))
            d = tot.setdefault(n, collections.OrderedDict())
            for campo in m.group(2).split(';'):
                k, v = campo.strip().rsplit(' ', 1)
                d[k] = d.get(k, 0) + int(v)
        m = re.match(r'\s+sin pareja partible, esquema (\S+): (\d+)', l)
        if m:
            esq[n][m.group(1)] += int(m.group(2))
        m = re.match(r'tabla (\S+)\s+(.*)', l)
        if m:
            for mm in re.finditer(r'mascara (\d+): (\d+)', m.group(2)):
                tabla[m.group(1)][int(mm.group(1))] += int(mm.group(2))
        if l.startswith('FALLA'):
            print(l.strip())
print('origenes mirados:', orig)
for n in sorted(tot):
    print('parejas %d:' % n, '; '.join('%s %d' % kv for kv in tot[n].items()))
    for e in sorted(esq[n]):
        print('    sin pareja partible, esquema %s: %d' % (e, esq[n][e]))
for e in sorted(tabla):
    print('tabla %-12s' % e, '  '.join('mascara %d: %d' % kv for kv in sorted(tabla[e].items())))
