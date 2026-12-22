#!/usr/bin/env python3
"""Las listas publicadas de fallas de dos pasos frente a la Consecuencia 12.

Lee ../dos_pasos_fallas.txt (c = 7, 8, 9) y, con el argumento c10,
también ../dos_pasos_fallas_c10.txt. Para cada falla (C, W_{c-1}, W_c):

- comprueba que W_c tiene dos parejas separadas, que vale (H) y que
  y <= c-4;
- recalcula las continuaciones de C con funciones propias;
- comprueba que C tiene continuación y que toda continuación es muerta;
- comprueba que toda continuación cumple (E0) a (E3) y está rodeada;
- cuenta los cambios que el Lema I permite en cada continuación;
- dice si la falla está en la familia F de Once puntos, §7: mira las
  tres palabras y la forma de C.

Uso: python3 -B fallas_publicadas.py [c10]
"""
import os
import sys
import time
from collections import Counter, defaultdict

from nucleo import (Tablas, bloques, disposiciones, pref_masc, texto,
                    transicion_rap, viva_dp)
from ventana import Datos, cambios_lema_I, vale_H

aqui = os.path.dirname(os.path.abspath(__file__))
archivos = [os.path.join(aqui, os.pardir, 'dos_pasos_fallas.txt')]
if len(sys.argv) > 1 and sys.argv[1] == 'c10':
    archivos.append(os.path.join(aqui, os.pardir, 'dos_pasos_fallas_c10.txt'))
t0 = time.time()


def parejas(txt):
    return tuple(sorted((int(t[0]), int(t[1])) for t in txt.split()))


def leer_linea(linea):
    linea = linea.strip()
    if linea.startswith('FALLA '):
        linea = linea[6:]
    partes = [p.strip() for p in linea.split('|')]
    c = int(partes[0].split()[0][2:])
    m1 = parejas(partes[0].split('m1:')[1])
    m2 = parejas(partes[1].split('m2:')[1])
    m3 = parejas(partes[2].split('m3:')[1])
    pref = [int(t, 16) for t in partes[3].split(':')[1].split()]
    C = []
    ant = 0
    for P in pref:
        nuevo = P & ~ant
        C.append(tuple(z for z in range(c) if nuevo >> z & 1))
        ant = P
    return c, m1, m2, m3, tuple(C)


def en_F(c, m1, m2, m3, C):
    """La falla está en la familia F. Fuente: Once puntos, §7."""
    if m1 or len(m3) != 2 or m3[0] != (0, 1):
        return False
    x, y = m3[1]
    if not (2 <= x < y <= c - 4):
        return False
    if m2 not in (((0, c - 3), (1, c - 2)), ((0, c - 2), (1, c - 3))):
        return False
    lista = [b[0] for b in C]
    medio = set(range(2, c - 3))
    for L in (lista, lista[::-1]):
        if set(L[:2]) == {0, 1} and set(L[2:-1]) == medio and L[-1] == c - 3:
            return True
    return False


casos = defaultdict(list)
for arch in archivos:
    with open(arch) as f:
        for linea in f:
            if linea.strip():
                c, m1, m2, m3, C = leer_linea(linea)
                casos[(c, m2, m3)].append((m1, C))

cnt = defaultdict(Counter)
malas = 0
tablas = {}
for (c, m2, m3), lista in sorted(casos.items()):
    n = c - 2
    g = c - 1
    if c not in tablas:
        tablas[c] = (Tablas(c - 1), Tablas(c))
    Tn, Tg = tablas[c]
    K = cnt[c]
    K['ternas de palabras (W_{c-1}, W_c)'] += 1
    ok_cima = len(m3) == 2 and m3[0][1] < m3[1][0]
    if not ok_cima:
        K['MAL: cima sin dos parejas separadas'] += len(lista)
        malas += 1
        continue
    (u, v), (x, y) = m3
    if not vale_H(c, m2, x, y):
        K['MAL: sin (H)'] += len(lista)
        malas += 1
    if y > c - 4:
        K['MAL: y > c-4'] += len(lista)
        malas += 1
    K[f'fallas con y = c-{c - y}'] += len(lista)
    Bs = [(B, pref_masc(B)) for B in disposiciones(c - 1, m2)]
    be = bloques(c, m3)
    info = {}
    for m1, C in lista:
        es_F = en_F(c, m1, m2, m3, C)
        donde = ' (familia F)' if es_F else ' (fuera de F)'
        K['fallas'] += 1
        K['fallas' + donde] += 1
        K['continuaciones con algún cambio del Lema I' + donde] += 0
        if m1:
            K['fallas con parejas en W_{c-2}'] += 1
        pc_ = pref_masc(C)
        conts = [i for i, (B, pb) in enumerate(Bs)
                 if transicion_rap(Tn, pc_, pb, n)]
        if not conts:
            K['MAL: C sin continuación'] += 1
            malas += 1
        K['continuaciones'] += len(conts)
        K['continuaciones' + donde] += len(conts)
        for i in conts:
            if i not in info:
                B, pb = Bs[i]
                d = Datos(B, c, u, v, x, y)
                nI = len(cambios_lema_I(B, n, 'directa')) + \
                    len(cambios_lema_I(B, n, 'invertida'))
                info[i] = (viva_dp(Tg, pb, be, g), d.estructura(),
                           d.rodeada(), nI)
            viva, est, rod, nI = info[i]
            if viva:
                K['MAL: continuación viva'] += 1
                malas += 1
            if not est:
                K['MAL: continuación sin (E0) a (E3)'] += 1
                malas += 1
            if not rod:
                K['MAL: continuación no rodeada'] += 1
                malas += 1
            if nI:
                K['continuaciones con algún cambio del Lema I' + donde] += 1
                K['cambios del Lema I' + donde] += nI
                if 'ejemplo' not in K:
                    K['ejemplo'] = 1
                    print(f'   ejemplo de continuación con cambio del Lema I: '
                          f'c={c}, W_{c-1} con {m2}, W_{c} con {m3}, '
                          f'C = {texto(C)}, B = {texto(Bs[i][0])}')
    K['disposiciones B distintas'] += len(info)

for c in sorted(cnt):
    print(f'=== c = {c} ===')
    for k in sorted(cnt[c]):
        if k != 'ejemplo':
            print(f'   {k}: {cnt[c][k]}')
print(f'Total de comprobaciones malas: {malas}')
print(f'Tiempo: {time.time() - t0:.1f} s')
