"""Control 1: el conteo de h coincide con la fuerza bruta; D' propio con pesos uno."""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *

rng = random.Random(20261128)
ok_h = 0
# fuerza bruta en geometrías pequeñas con pesos 1,2,3
for it in range(300):
    if it % 2:
        npts, L = pg2(rng.choice([2, 3]))
        S = rng.sample(range(npts), rng.randint(4, min(npts, 9)))
        lines = restringir(L, S)
        pts = S
    else:
        m = rng.randint(4, 9)
        lines = espacio_aleatorio(m, rng, 4, 3, 5)
        pts = list(range(m))
    if not rango3(pts, lines):
        continue
    w = {p: 1 for p in pts}
    for p in rng.sample(pts, rng.randint(0, 3)):
        w[p] = rng.choice([2, 3])
    if sum(w.values()) > 16:
        continue
    a = h_por_conteo(pts, lines, w)
    b = h_fuerza_bruta(pts, lines, w)
    assert a == b, (a, b)
    ok_h += 1
print('h por conteo = fuerza bruta en', ok_h, 'geometrías')

# D' con pesos uno (teorema A) como control de la implementación
okA = 0
for it in range(300):
    q = rng.choice([2, 3, 5, 7])
    npts, L = pg2(q)
    S = rng.sample(range(npts), rng.randint(5, npts))
    lines = restringir(L, S)
    if not rango3(S, lines):
        continue
    w = {p: 1 for p in S}
    P = parametros(S, lines, w)
    ok, cad, mot = dprima(P['K'], P['k'], P['R'])
    assert ok, ('falla D\' pesos uno', mot)
    assert chequear_cadenas(P['K'], P['k'], P['R'], cad) == 'ok'
    I = ideal_desde_cadenas(P['n'], P['k'], cad)
    r = verificar_ideal(I, h_por_conteo(S, lines, w))
    assert r == 'ok', r
    okA += 1
print('D\' propio con pesos uno: ideales verificados', okA)
