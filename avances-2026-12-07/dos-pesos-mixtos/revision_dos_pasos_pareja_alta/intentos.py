#!/usr/bin/env python3
"""Dos intentos descartados del §6, por búsqueda directa.

«La letra nueva en una punta». Enunciado: si n es suelta en W_{c-1} y C
tiene continuación, alguna continuación tiene a n primera o última.

«Sacar a n de la zona». Enunciado: si n, u y v son sueltas en W_{c-1} y C
tiene continuación, hay una continuación con n fuera de la zona. Lectura
del revisor: u < v < n son dos letras cualesquiera. La zona son los
bloques estrictamente entre el de u y el de v.

Recorre toda C de W_{c-2} y toda palabra W_{c-1}, con todo emparejamiento.

Uso: python3 -B intentos.py [c_max]      (por defecto 7)
"""
import sys
import time
from collections import Counter
from itertools import combinations

from nucleo import (Tablas, disposiciones, emparejamientos, pref_masc,
                    texto, transicion_rap)
from ventana import posiciones

c_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
t0 = time.time()

for c in range(3, c_max + 1):
    n = c - 2
    T = Tablas(c - 1)
    mus = emparejamientos(c - 2)
    nus = emparejamientos(c - 1)
    Cs = [(C, pref_masc(C)) for mu in mus for C in disposiciones(c - 2, mu)]
    Bs = []
    masc_nu = []
    punta = 0
    fuera = Counter()
    for inu, nu in enumerate(nus):
        m = 0
        en_pareja = {z for p in nu for z in p}
        for B in disposiciones(c - 1, nu):
            i = len(Bs)
            m |= 1 << i
            Bs.append((B, pref_masc(B)))
            if n in en_pareja:
                continue
            if B[0] == (n,) or B[-1] == (n,):
                punta |= 1 << i
            pos = posiciones(B)
            for u, v in combinations(range(n), 2):
                if u in en_pareja or v in en_pareja:
                    continue
                lo, hi = sorted((pos[u], pos[v]))
                if not (lo < pos[n] < hi):
                    fuera[(u, v)] |= 1 << i
        masc_nu.append(m)
    cnt = Counter()
    ejemplos = {}
    for C, pc_ in Cs:
        cont = 0
        for i, (B, pb) in enumerate(Bs):
            if transicion_rap(T, pc_, pb, n):
                cont |= 1 << i
        for inu, nu in enumerate(nus):
            en_pareja = {z for p in nu for z in p}
            if n in en_pareja:
                continue
            conts = cont & masc_nu[inu]
            if not conts:
                continue
            cnt['punta: casos'] += 1
            if not (conts & punta):
                cnt['punta: fallas'] += 1
                cnt[f'punta: fallas con {len(nu)} parejas en W_(c-1)'] += 1
                ejemplos.setdefault(
                    'punta', f'C = {texto(C)}, W_{c-1} con {nu}')
            for u, v in combinations(range(n), 2):
                if u in en_pareja or v in en_pareja:
                    continue
                cnt['zona: casos'] += 1
                if not (conts & fuera[(u, v)]):
                    cnt['zona: fallas'] += 1
                    ejemplos.setdefault(
                        'zona', f'C = {texto(C)}, W_{c-1} con {nu}, '
                        f'u = {u}, v = {v}')
    print(f'=== c = {c} ===')
    for k in ('punta: casos', 'punta: fallas', 'zona: casos', 'zona: fallas'):
        print(f'   {k}: {cnt[k]}')
    for k in sorted(cnt):
        if 'parejas' in k:
            print(f'   {k}: {cnt[k]}')
    for k in sorted(ejemplos):
        print(f'   ejemplo de falla, {k}: {ejemplos[k]}')
    print(f'   tiempo acumulado: {time.time() - t0:.1f} s')
    sys.stdout.flush()
