# Ambigüedad de K: el Teorema B no fija cómo repartir los bloques de 3 entre pares.
from lib import *
import signal; signal.alarm(900)
from collections import Counter
cnt = Counter(); ej = []
for n in range(3, 12):
    for m in range(4, 14):
        for V3 in range(1, n * (m // 3) + 1):
            for C in range(1, n * m // 4 + 1):
                for H in range(0, n * m // 2 + 1):
                    Hp = H + 2 * C
                    if Hp > m * (n // 2) or 3 * V3 + 2 * Hp > n * m: break
                    V = 0
                    try:
                        g = theorem_B(n, m, Hp, V3, V, fill='greedy')
                        b = theorem_B(n, m, Hp, V3, V, fill='balanced')
                    except AssertionError as ex:
                        cnt['error'] += 1; continue
                    if g['r'] != b['r']: cnt['r distinto'] += 1
                    kg, kb = K_of(n, g['r'], g['ew']), K_of(n, b['r'], b['ew'])
                    cnt['total'] += 1
                    if (kg >= C) != (kb >= C):
                        cnt['predicado K>=C distinto'] += 1
                        if len(ej) < 6: ej.append((n, m, H, C, V3, g['branch'], g['r'], kg, b['r'], kb))
print(dict(cnt))
for e in ej: print(e)
# ¿Cuál reparto da más K?
c2 = Counter(); ej2 = []
for n in range(3, 12):
    for m in range(4, 14):
        for V3 in range(1, n * (m // 3) + 1):
            for C in range(1, n * m // 4 + 1):
                for H in range(0, n * m // 2 + 1):
                    Hp = H + 2 * C
                    if Hp > m * (n // 2) or 3 * V3 + 2 * Hp > n * m: break
                    try:
                        g = theorem_B(n, m, Hp, V3, 0, fill='greedy'); b = theorem_B(n, m, Hp, V3, 0, fill='balanced')
                    except AssertionError: continue
                    kg, kb = K_of(n, g['r'], g['ew']), K_of(n, b['r'], b['ew'])
                    if kg >= C > kb: c2['solo voraz'] += 1
                    if kb >= C > kg:
                        c2['solo parejo'] += 1
                        if len(ej2) < 4: ej2.append((n, m, H, C, V3, g['branch'], g['r'], kg, b['r'], kb))
print(dict(c2)); print(ej2)
