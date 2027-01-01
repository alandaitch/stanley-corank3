#!/usr/bin/env python3
"""Control de las definiciones del revisor.

1. Orden de Gale: juego literal contra juego rápido.
2. Hechos (O1), (O2) y (O3) de la nota, §1.
3. Transición: juego literal contra juego rápido.
4. Inversión: D -> E equivale a inv(D) -> inv(E).
5. Continuación: programación dinámica contra recorrido de toda E.
6. Ejemplos y cifras publicados en las notas citadas.

Uso: python3 -B definiciones.py
"""
import random
import sys
import time
from itertools import combinations, permutations

from nucleo import (Tablas, disposiciones, emparejamientos, gale_lit,
                    invertir, leer, mascara, pref_masc, prefijos_lit,
                    sirve_lit, texto, transicion_lit, transicion_rap,
                    viva_bruta, viva_dp, bloques)

t0 = time.time()
fallas = 0


def informe(nombre, casos, malas):
    global fallas
    fallas += malas
    print(f'{nombre}: {casos} casos, {malas} fallas')
    sys.stdout.flush()


# 1. Orden de Gale
for M in (5, 6, 7):
    T = Tablas(M)
    casos = malas = 0
    for X in range(1 << M):
        sx = [z for z in range(M) if X >> z & 1]
        for Y in range(1 << M):
            sy = [z for z in range(M) if Y >> z & 1]
            casos += 1
            if gale_lit(sx, sy, M) != T.gale(X, Y):
                malas += 1
    informe(f'1. Gale literal contra rápido, {M} letras', casos, malas)

# 2. (O1), (O2), (O3)
M = 7
T = Tablas(M)


def hay_inyeccion(sx, sy):
    """Hay una función inyectiva de X en Y que no baja el peso."""
    # voraz: la letra más pesada de X toma la más pesada de Y que queda
    sx = sorted(sx, reverse=True)
    sy = sorted(sy, reverse=True)
    if len(sx) > len(sy):
        return False
    return all(a <= b for a, b in zip(sx, sy))


casos = malas = 0
for X in range(1 << M):
    for Y in range(1 << M):
        for z in range(M):
            if (X | Y) >> z & 1:
                continue
            casos += 1
            if T.gale(X, Y) != T.gale(X | 1 << z, Y | 1 << z):
                malas += 1
informe('2. (O1), 7 letras', casos, malas)

casos = malas = 0
for X in range(1 << M):
    sx = [z for z in range(M) if X >> z & 1]
    for Y in range(1 << M):
        sy = [z for z in range(M) if Y >> z & 1]
        casos += 1
        if hay_inyeccion(sx, sy) != T.gale(X, Y):
            malas += 1
informe('2. (O2) y su recíproca, 7 letras', casos, malas)

# (O2) con inyecciones recorridas una por una, 5 letras
M5 = 5
T5 = Tablas(M5)
casos = malas = 0
for X in range(1 << M5):
    sx = [z for z in range(M5) if X >> z & 1]
    for Y in range(1 << M5):
        sy = [z for z in range(M5) if Y >> z & 1]
        hay = False
        if len(sx) <= len(sy):
            for im in permutations(sy, len(sx)):
                if all(a <= b for a, b in zip(sx, im)):
                    hay = True
                    break
        casos += 1
        if hay != T5.gale(X, Y):
            malas += 1
informe('2. (O2), toda inyección, 5 letras', casos, malas)

casos = malas = 0
for V in range(1, 1 << M):
    for P in range(1 << M):
        if T.pc[V] != T.pc[P] + 1:
            continue
        tope = (V | P).bit_length()      # primera letra sobre V y P
        for m in range(tope, M):
            casos += 1
            maxV = V.bit_length() - 1
            izq = T.gale(V, P | 1 << m)
            der = T.gale(V & ~(1 << maxV), P)
            if izq != der:
                malas += 1
informe('2. (O3), 7 letras', casos, malas)

# 3 y 4. Transición literal contra rápida, e inversión
for m in (1, 2, 3, 4):
    T = Tablas(m + 1)
    casos = malas = malas_inv = trans = 0
    viejas = [D for mu in emparejamientos(m) for D in disposiciones(m, mu)]
    nuevas = [E for mu in emparejamientos(m + 1)
              for E in disposiciones(m + 1, mu)]
    for D in viejas:
        pd = pref_masc(D)
        for E in nuevas:
            casos += 1
            a = transicion_lit(D, E, m)
            b = transicion_rap(T, pd, pref_masc(E), m)
            if a != b:
                malas += 1
            if a:
                trans += 1
            if a != transicion_lit(invertir(D), invertir(E), m):
                malas_inv += 1
    informe(f'3. Transición literal contra rápida, {m} letras viejas '
            f'({trans} transiciones)', casos, malas)
    informe(f'4. Inversión, {m} letras viejas', casos, malas_inv)

random.seed(20261221)
for m in (5, 6):
    T = Tablas(m + 1)
    viejas = [D for mu in emparejamientos(m) for D in disposiciones(m, mu)]
    nuevas = [E for mu in emparejamientos(m + 1)
              for E in disposiciones(m + 1, mu)]
    casos = malas = malas_inv = 0
    for _ in range(40000):
        D = random.choice(viejas)
        E = random.choice(nuevas)
        casos += 1
        a = transicion_lit(D, E, m)
        if a != transicion_rap(T, pref_masc(D), pref_masc(E), m):
            malas += 1
        if a != transicion_lit(invertir(D), invertir(E), m):
            malas_inv += 1
    informe(f'3. Transición literal contra rápida, {m} letras viejas, '
            f'muestra', casos, malas)
    informe(f'4. Inversión, {m} letras viejas, muestra', casos, malas_inv)

# 5. Continuación: programación dinámica contra recorrido
for m in (1, 2, 3, 4, 5):
    T = Tablas(m + 1)
    casos = malas = vivas = 0
    arriba = emparejamientos(m + 1)
    for mu in emparejamientos(m):
        for B in disposiciones(m, mu):
            pb = pref_masc(B)
            for nu in arriba:
                casos += 1
                a = viva_bruta(B, m + 1, nu, m) is not None
                b = viva_dp(T, pb, bloques(m + 1, nu), m)
                if a != b:
                    malas += 1
                if a:
                    vivas += 1
    informe(f'5. Continuación, dinámica contra recorrido, {m} letras viejas '
            f'({vivas} vivas)', casos, malas)

for m in (6,):
    T = Tablas(m + 1)
    viejas = [D for mu in emparejamientos(m) for D in disposiciones(m, mu)]
    arriba = emparejamientos(m + 1)
    casos = malas = 0
    for _ in range(3000):
        B = random.choice(viejas)
        nu = random.choice(arriba)
        casos += 1
        a = viva_bruta(B, m + 1, nu, m) is not None
        if a != viva_dp(T, pref_masc(B), bloques(m + 1, nu), m):
            malas += 1
    informe(f'5. Continuación, dinámica contra recorrido, {m} letras viejas, '
            f'muestra', casos, malas)

# 6. Ejemplos y cifras publicados
print('6. Ejemplos publicados')
# Once puntos, §7: 0 1 3 2 no continúa en W_5 con {1,2} y {3,4}
B = leer('0 1 3 2')
r = viva_bruta(B, 5, ((1, 2), (3, 4)), 4)
print('   Once puntos §7: 0 1 3 2 con {1,2},{3,4}: continuación =', r)
if r is not None:
    fallas += 1

# Once puntos, §7: C = 0 1 2 3 4 con W_6 = {0,4},{1,5}
C = leer('0 1 2 3 4')
conts = [B for B in disposiciones(6, ((0, 4), (1, 5)))
         if transicion_lit(C, B, 5)]
print('   Once puntos §7: continuaciones de 0 1 2 3 4 en {0,4},{1,5}:',
      [texto(B) for B in conts])
esperadas = {leer('[0 4] 2 3 [1 5]'), leer('[0 4] 3 2 [1 5]')}
if set(conts) != esperadas:
    fallas += 1
vivas = [B for B in conts if viva_bruta(B, 7, ((0, 1), (2, 3)), 6)]
print('   de ellas, vivas con {0,1},{2,3}:', len(vivas))
if vivas:
    fallas += 1

# Tres pasos, §6: W_5 con {3,4}, W_6 con {0,3},{1,4},{2,5}
for U, espera in (('3 0 1 2', False), ('0 3 1 2', True)):
    C = leer(U)
    hay = False
    for B in disposiciones(5, ((3, 4),)):
        if transicion_lit(C, B, 4) and \
                viva_bruta(B, 6, ((0, 3), (1, 4), (2, 5)), 5):
            hay = True
    print(f'   Tres pasos §6: cadena desde {U}: {hay} (esperado {espera})')
    if hay != espera:
        fallas += 1
ok = transicion_lit(leer('0 3 1 2'), leer('0 [3 4] 1 2'), 4) and \
    transicion_lit(leer('0 [3 4] 1 2'), leer('[0 3] [1 4] [2 5]'), 5)
print('   Tres pasos §6: 0 3 1 2 -> 0 [3 4] 1 2 -> [0 3] [1 4] [2 5]:', ok)
if not ok:
    fallas += 1

# Once puntos, §7, tabla del primer intento: casos sin continuación.
# Caso: emparejamiento viejo, emparejamiento nuevo compatible, disposición.
# Compatible: una pareja nueva no es una pareja vieja, ni es {x, c-1}
# con x en una pareja vieja.


def compatible(viejo, nuevo, c):
    en_vieja = {z for p in viejo for z in p}
    for p in nuevo:
        if p in viejo:
            return False
        if p[1] == c - 1 and p[0] in en_vieja:
            return False
    return True


publicado = {(5, 1): (588, 32), (6, 2): (13140, 420),
             (7, 1): (216720, 54024), (7, 3): (267300, 5244)}
for c in (5, 6, 7):
    T = Tablas(c)
    cuenta = {}
    viejos = emparejamientos(c - 1)
    nuevos = emparejamientos(c)
    for mu in viejos:
        disps = [pref_masc(B) for B in disposiciones(c - 1, mu)]
        for nu in nuevos:
            sueltas = c - 2 * len(nu)
            if (c, sueltas) not in publicado:
                continue
            if not compatible(mu, nu, c):
                continue
            be = bloques(c, nu)
            tot, sin = cuenta.get(sueltas, (0, 0))
            for pb in disps:
                tot += 1
                if not viva_dp(T, pb, be, c - 1):
                    sin += 1
            cuenta[sueltas] = (tot, sin)
    for sueltas, par in sorted(cuenta.items()):
        esp = publicado[(c, sueltas)]
        print(f'   Once puntos §7, c={c}, {sueltas} sueltas arriba: '
              f'{par[0]} casos, {par[1]} sin continuación; publicado {esp}')
        if par != esp:
            fallas += 1
    sys.stdout.flush()

print(f'Total de fallas: {fallas}')
print(f'Tiempo: {time.time() - t0:.1f} s')
