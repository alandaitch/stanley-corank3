#!/usr/bin/env python3
# lmas.py -- revisor: dato del §7 sobre el tipo L. Esqueleto de tipo L con c=9 mas una letra z arriba de r'.
# Ventanas: c=10, W_8 sin parejas, W_9={a,4},{5,6}, W_10={0,1},{2,3}; z=7 es generica.
import itertools, subprocess
for a in range(4):
    p1 = '%d,4;5,6' % a
    s = subprocess.run(['./rev', 'dump', '10', '-', p1, '0,1;2,3'], capture_output=True, text=True).stdout.strip()
    perms = list(itertools.permutations(range(8)))
    assert len(s) == len(perms)
    tot = [0, 0, 0]; fuera = [0, 0, 0]; noL = 0
    ej = None
    for cl, perm in zip(s, perms):
        cl = int(cl); tot[cl] += 1
        if cl == 0: continue
        pos = {l: i for i, l in enumerate(perm)}
        lo, hi = sorted((pos[a], pos[4]))
        if not (lo < pos[5] < hi and lo < pos[6] < hi): noL += 1
        if not (lo < pos[7] < hi):
            fuera[cl] += 1
            if ej is None or cl == 1: ej = (perm, cl)
    print('W9={%d,4},{5,6}: cadena=%d falla=%d sincont=%d | cerradas sin (L)=%d | cerradas con z=7 fuera del tramo entre p y h: fallas=%d sin continuacion=%d | ejemplo %s' % (a, tot[0], tot[1], tot[2], noL, fuera[1], fuera[2], ej))
# el ejemplo de la nota
s = subprocess.run(['./rev', 'dump', '10', '-', '0,4;5,6', '0,1;2,3'], capture_output=True, text=True).stdout.strip()
perms = list(itertools.permutations(range(8)))
print('C = 0 2 5 6 3 4 1 7 -> clase', s[perms.index((0, 2, 5, 6, 3, 4, 1, 7))], '(1 = falla de dos pasos)')
