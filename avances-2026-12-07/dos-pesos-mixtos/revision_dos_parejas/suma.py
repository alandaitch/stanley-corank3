# Suma los registros de las partes de una corrida de teorema.cpp. Uso: suma.py REGISTRO...
import sys, re
from collections import Counter, OrderedDict
c = Counter(); partes = 0; ej = {}
for a in sys.argv[1:]:
    for r in open(a, encoding='utf8'):
        r = r.strip()
        if r.startswith('=='): partes += 1; continue
        if r.startswith('ejemplo'): k, v = r.split(': ', 1); ej.setdefault(k, v); continue
        m = re.match(r'(.*): (\d+)$', r)
        if m: c[m[1]] += int(m[2])
print('partes: %d' % partes)
for k in sorted(c): print('%s: %d' % (k, c[k]))
for k in sorted(ej): print('%s: %s' % (k, ej[k]))
