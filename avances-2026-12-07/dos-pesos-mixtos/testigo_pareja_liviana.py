# Testigo: el Lema L no vale con la pareja {e,f} en el segundo hueco.
# Ningún humano revisó este programa. El testigo es del revisor de PAREJA_LIVIANA.md.
# Uso: python3 testigo_pareja_liviana.py
# Trabaja por rangos, con las definiciones literales: no usa el programa de control.
from itertools import permutations
def L(letras): return [sum(1 for r in letras if r < t) for t in range(1, 10)]
def frontera(bloques):
    fr, pos = {0}, 0
    for b in bloques:
        pos += len(b); fr.add(pos)
    return fr
def plano(bloques): return [r for b in bloques for r in b]
def continua(S, Y):
    s, y = plano(S), plano(Y); N = len(s)
    dS, dY = frontera(S), frontera(Y)
    for m in range(1, N):
        if m not in dS: continue
        ls = L(s[:m])
        I = m in dY and all(a <= b for a, b in zip(L(y[:m]), ls))
        II = (m + 1) in dY and all(a >= b for a, b in zip(L(y[:m + 1]), ls))
        if not (I or II): return False
    return True
S = [(1,), (2,), (5,), (7, 8), (3,)]
Y = [(1, 3), (2,), (8,), (5, 7), (9,)]
print('Y continua a S:', continua(S, Y))
s, y = plano(S), plano(Y)
print('I(2):', all(a <= b for a, b in zip(L(y[:2]), L(s[:2]))))
bloquesY = [(1, 3), (5, 7), (2,), (8,), (9,)]
for orden in ((7, 8), (8, 7)):
    Sp = [(1,), (2,), (5,), (orden[0],), (orden[1],), (3,)]
    n = sum(1 for p in permutations(bloquesY) if continua(Sp, list(p)))
    print('S con la pareja partida en el orden', orden, ': destinos que continuan', n, 'de 120')
