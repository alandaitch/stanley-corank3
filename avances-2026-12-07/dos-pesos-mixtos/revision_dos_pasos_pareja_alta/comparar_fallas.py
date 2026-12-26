#!/usr/bin/env python3
"""Compara las fallas de dos pasos del revisor con la lista publicada.

Lee fallas_c7.txt, fallas_c8.txt y fallas_c9.txt. Las escribe el motor
(modo dos) por búsqueda directa, con palabras abstractas. Lee la lista
publicada ../dos_pasos_fallas.txt, que tiene solo sistemas de ternas.

Compara línea por línea las fallas «de sistema» con la lista publicada.
Cuenta las fallas abstractas por terna de palabras.

Uso: python3 -B comparar_fallas.py
"""
import os
from collections import Counter

aqui = os.path.dirname(os.path.abspath(__file__))


def normal(linea):
    partes = [' '.join(p.split()) for p in linea.strip().split('|')]
    return ' | '.join(partes[:4]), (partes[4] if len(partes) > 4 else '')


publicadas = {}
with open(os.path.join(aqui, os.pardir, 'dos_pasos_fallas.txt')) as f:
    for linea in f:
        if linea.strip():
            clave, _ = normal(linea)
            c = int(clave.split()[0][2:])
            publicadas.setdefault(c, set()).add(clave)

malas = 0
for c in (7, 8, 9):
    arch = os.path.join(aqui, f'fallas_c{c}.txt')
    if not os.path.exists(arch):
        print(f'c = {c}: falta fallas_c{c}.txt')
        continue
    sistema = set()
    abstractas = Counter()
    sin_H = 0
    pares = set()
    medio = Counter()
    total = 0
    with open(arch) as f:
        for linea in f:
            if not linea.strip():
                continue
            total += 1
            clave, marca = normal(linea)
            partes = clave.split(' | ')
            pares.add((partes[2], partes[3]))
            medio[len(partes[1].split()) - 1] += 1
            if 'sinH' in marca:
                sin_H += 1
            if marca.startswith('sistema'):
                sistema.add(clave)
            else:
                abstractas[' | '.join(partes[:3])] += 1
    pub = publicadas.get(c, set())
    print(f'=== c = {c} ===')
    print(f'   fallas del revisor, por (C, W_{{c-1}}, cima): {total}')
    print(f'   pares (C, cima) distintos: {len(pares)}')
    print(f'   fallas sin (H): {sin_H}')
    print(f'   por cantidad de parejas de W_{{c-1}}: {dict(sorted(medio.items()))}')
    print(f'   publicadas: {len(pub)}; del revisor, de sistema: {len(sistema)}; '
          f'iguales: {len(pub & sistema)}; solo publicadas: {len(pub - sistema)}; '
          f'solo del revisor: {len(sistema - pub)}')
    if pub != sistema:
        malas += 1
    print(f'   fallas abstractas, no de sistema: {sum(abstractas.values())}')
    for k in sorted(abstractas):
        print(f'      {k}: {abstractas[k]}')
print(f'Total de diferencias con la lista publicada: {malas}')
