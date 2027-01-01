# Corolario: si H >= 2p + 2(n mod 2) y C >= 1, entonces K >= C con los dos repartos.
import signal; signal.alarm(110)
from lib import *
from collections import Counter
cnt = Counter()
for n in range(2, 14):
    p = n // 2
    for m in range(4, 17):
        q = m // 3
        for V3 in range(1, n * q + 1):
            for Hp in range(2, m * p + 1):
                if 3 * V3 + 2 * Hp > n * m: break
                for C in range(1, Hp // 2 + 1):
                    H = Hp - 2 * C
                    if H < 2 * p + 2 * (n % 2): continue
                    for fill in ('greedy', 'balanced'):
                        s = theorem_B(n, m, Hp, V3, 0, fill=fill)
                        K = K_of(n, s['r'], s['ew'])
                        cnt['casos'] += 1
                        if K < C:
                            cnt['FALLA'] += 1
                            print('FALLA', n, m, H, C, V3, fill, s['r'], s['ew'], K)
print(dict(cnt))
