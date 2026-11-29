# Caso n=21 de la sección 7: todos los sistemas bicolores y verificación de sus pilas.
import sys, os, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_P2 import familias
d = json.load(open('rv_pg7_perfiles.json'))
P, h = d['P2'], d['h2']
val = 0
for odd in familias(P['RO'], P['x'], 10**5):
    for even in familias(P['RE'], P['x'], 10**5):
        ok, m = chequear_B(P, odd, even)
        if not ok: continue
        pisos = construir(P, odd, even, rng=random.Random(1), orden='azar')
        r = verificar_pila(pisos, h) if ventanas_ok(pisos) else (False, 'v')
        val += 1
        print(odd, even, r)
print('validos', val)
