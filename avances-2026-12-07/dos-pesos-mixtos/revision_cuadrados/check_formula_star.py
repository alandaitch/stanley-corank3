# Fórmula por incidencias contra fuerza bruta en la estrella (w,a)=(1,1) y (2,1).
import signal; signal.alarm(110)
from check_formula import h_bruteforce, h_formula
from lib import all_lines
n, m = 5, 8
t = lambda i: n + (i % 8)
def star(variant):
    big = []
    for h in range(1, 5):
        b = h - 1
        big.append(frozenset({0, h, t(b), t(b + 4)}))
        for i in (b + 2, b + 6):
            big.append(frozenset({h, t(i), t(i + 1), t(i + 3)}))
    if variant:
        big.append(frozenset({1, 2, 3, 4}))
    return big
for variant in (False, True):
    lines = all_lines(n + m, star(variant))
    for (w, a) in [(1, 1), (2, 1)]:
        wts = [w] * n + [a] * m
        hb = h_bruteforce(n + m, wts, lines); hf = h_formula(n + m, wts, lines)
        print('variante' if variant else 'estrella', (w, a), hb == hf, hb, flush=True)
