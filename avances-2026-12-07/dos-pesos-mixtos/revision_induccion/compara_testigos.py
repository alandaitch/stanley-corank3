"""Compara dos archivos gzip de testigos de segmentos/bloques.py.
Cuenta las líneas iguales y en el mismo orden al principio de los dos archivos.
Compara el resto por vector. Se detiene si el resto pasa de 1000 líneas en un archivo.
Uso: python3 compara_testigos.py primero.gz segundo.gz
"""
import gzip
import itertools
import sys
import time

t0 = time.time()
a, b = sys.argv[1], sys.argv[2]
iguales = 0
resto_a, resto_b = [], []
with gzip.open(a, 'rt') as fa, gzip.open(b, 'rt') as fb:
    for la, lb in itertools.zip_longest(fa, fb):
        if la is not None and la == lb and not resto_a and not resto_b:
            iguales += 1
            continue
        if la is not None:
            resto_a.append(la)
        if lb is not None:
            resto_b.append(lb)
        if len(resto_a) > 1000 or len(resto_b) > 1000:
            sys.exit(f'difieren desde la línea {iguales + 1}: más de 1000 líneas distintas')
va = {l.split(';', 1)[0]: l for l in resto_a}
vb = {l.split(';', 1)[0]: l for l in resto_b}
print(f'{iguales} líneas iguales y en el mismo orden al principio de los dos archivos')
print(f'después: {len(resto_a)} líneas en el primero y {len(resto_b)} en el segundo')
comunes = set(va) & set(vb)
print(f'{len(comunes)} vectores en los dos; {sum(va[k] == vb[k] for k in comunes)} con la misma línea')
print('solo en el primero:', sorted(set(va) - set(vb)))
print('solo en el segundo:', sorted(set(vb) - set(va)))
print(f'({time.time() - t0:.0f} s)')
