#!/usr/bin/env python3
# unapareja.py -- revisor: esqueletos con dos parejas separadas en W_c y a lo sumo una pareja en W_{c-1}.
# W_{c-2} sin parejas; toda letra de 0 a c-3 esta en una pareja de W_{c-1} o de W_c.
# Usa ./rev dump (programa rapido del revisor) y, con el argumento "bruto", tambien bruto.py.
import itertools, subprocess, sys
bruto = len(sys.argv) > 1 and sys.argv[1] == 'bruto'
def run(c, p2, p1, p0):
    f = lambda P: '-' if not P else ';'.join('%d,%d' % p for p in P)
    s = subprocess.run(['./rev', 'dump', str(c), f(p2), f(p1), f(p0)], capture_output=True, text=True).stdout.strip()
    if bruto:
        t = subprocess.run(['python3', '-B', 'bruto.py', str(c), f(p2), f(p1), f(p0)], capture_output=True, text=True).stdout.strip()
        assert s == t, (c, p1, p0)
    return s.count('0'), s.count('1'), s.count('2')
tot = 0; malas = 0
for c in (6, 7, 8):
    n = c - 2
    low = list(range(c - 2))           # letras de W_{c-2}
    for four in itertools.combinations(low, 4):
        u, v, x, y = four
        p0 = [(u, v), (x, y)]
        cands = [[]] + [[(a, b)] for a in range(c - 1) for b in range(a + 1, c - 1)]
        for p1 in cands:
            sp = set(four)
            for (a, b) in p1:
                sp |= {a, b}
            sp.discard(n)
            if sp != set(low):
                continue
            r = run(c, [], p1, p0)
            tot += 1
            pesada = any(max(p) > y for p in p1)
            if r[1] or r[2]:
                malas += 1
            print('c=%d W%d=%s W%d=%s cadena=%d falla=%d sincont=%d%s' % (c, c - 1, p1 or '-', c, p0, r[0], r[1], r[2], '' if not p1 else (' [pareja con letra > y]' if pesada else ' [pareja sin letra > y]')))
print('ventanas=%d con alguna cerrada=%d%s' % (tot, malas, ' (cruzado con bruto.py)' if bruto else ''))
