#!/usr/bin/env python3
"""Ejemplos de los §4 y §6 de la nota, con la definición literal.

1. Los dos ejemplos del §4.
2. El ejemplo de la familia F del §6.
3. Los tres ejemplos de las condiciones del Lema I.
4. Los dos ejemplos de disposiciones vivas con la estructura.
5. El intento «mover un solo bloque vecino»: cuentas del ejemplo de c = 8.
6. Una falla de cada uno de los otros dos intentos descartados.
7. Una B muerta y rodeada que un cambio del Lema I lleva a una viva.

Uso: python3 -B ejemplos.py
"""
import sys
from collections import Counter
from itertools import permutations

from nucleo import (disposiciones, invertir, leer, prefijos_lit, sirve_lit,
                    texto, transicion_lit, viva_bruta)
from ventana import (Datos, cambiar, cambios_lema_I, posiciones, vale_H)

malas = 0


def pide(cond, txt):
    global malas
    print(('   bien: ' if cond else '   MAL: ') + txt)
    if not cond:
        malas += 1


def sin_servidor(C, B, g):
    """Prefijos de C sin servidor en B."""
    pb = prefijos_lit(B)
    return [sorted(P) for P in prefijos_lit(C)
            if not any(sirve_lit(V, P, g) for V in pb)]


def condiciones(B, a, b, n):
    """Condiciones 1, 2 y 3 del Lema I para el par (a, b), forma directa."""
    pos = posiciones(B)
    antes = [z for z in pos if pos[z] < pos[b]]
    sueltas = len(B[pos[a]]) == 1 and len(B[pos[b]]) == 1
    c1 = all(z < b for z in antes)
    c2 = bool(antes) and a == max(antes)
    c3 = (b == n) or pos[n] > pos[b]
    return sueltas, pos[a] < pos[b], c1, c2, c3


# ----------------------------------------------------------------------
print('1. Ejemplos del §4')
print(' Caso G, c = 8: W_6 y W_7 sin parejas; W_8 con {1,3} y {6,7}')
c = 8
C = leer('1 2 0 5 3 4')
B = leer('0 4 1 6 3 5 2')
B2 = leer('0 6 1 4 3 5 2')
E = leer('0 [6 7] [1 3] 2 4 5')
cima = ((1, 3), (6, 7))
pide(transicion_lit(C, B, 6), 'C -> B')
pide(viva_bruta(B, 8, cima, 7) is None, 'B es muerta (recorrido de toda E)')
d = Datos(B, c, 1, 3, 6, 7)
pide(d.estructura(), 'B cumple (E0) a (E3)')
pide(vale_H(c, (), 6, 7), 'vale (H)')
pos = posiciones(B)
pide(pos[1] < pos[6] < pos[3], 'la letra 6 está entre 1 y 3')
antes = [z for z in pos if pos[z] < pos[6]]
pide(max(antes) == 4, 'la letra más pesada anterior a 6 es 4')
pide((4, 6) in cambios_lema_I(B, 6, 'directa'),
     'el cambio de 4 y 6 es un cambio del Lema I')
pide(cambiar(B, 4, 6) == B2, "el cambio da B' = 0 6 1 4 3 5 2")
pide(transicion_lit(C, B2, 6), "C -> B'")
pide(transicion_lit(B2, E, 7), "B' -> E = 0 [6 7] [1 3] 2 4 5")
pide(sorted(E) == sorted(leer('[1 3] [6 7] 0 2 4 5')),
     'E es una disposición de W_8')

print(' y = c-3 con n en una pareja, c = 7: W_5 sin parejas; W_6 con {2,5};'
      ' W_7 con {0,1} y {3,4}')
c = 7
C = leer('0 1 2 3 4')
B = leer('0 3 4 1 [2 5]')
cima = ((0, 1), (3, 4))
pide(transicion_lit(C, B, 5), 'C -> B')
pide(viva_bruta(B, 7, cima, 6) is None, 'B es muerta')
d = Datos(B, c, 0, 1, 3, 4)
pide(d.estructura(), 'B cumple (E0) a (E3)')
pide(vale_H(c, ((2, 5),), 3, 4), 'vale (H)')
pide(d.hip_K_antes() and not d.hip_K_despues(),
     'la letra 4 está antes del bloque de n = 5; vale solo la primera forma')
B1 = leer('0 4 3 1 [2 5]')
B2 = leer('4 0 3 1 [2 5]')
E = leer('[3 4] [0 1] 2 5 6')
pide((3, 4) in cambios_lema_I(B, 5, 'directa') and cambiar(B, 3, 4) == B1,
     'primer cambio: 0 4 3 1 [2 5]')
pide(transicion_lit(C, B1, 5), 'C -> 0 4 3 1 [2 5]')
pide(viva_bruta(B1, 7, cima, 6) is None, '0 4 3 1 [2 5] es muerta')
pide((0, 4) in cambios_lema_I(B1, 5, 'directa') and cambiar(B1, 0, 4) == B2,
     'segundo cambio: 4 0 3 1 [2 5]')
pide(transicion_lit(C, B2, 5), 'C -> 4 0 3 1 [2 5]')
pide(transicion_lit(B2, E, 6), '4 0 3 1 [2 5] -> E = [3 4] [0 1] 2 5 6')

# ----------------------------------------------------------------------
print('2. Familia F, c = 7: W_6 con {0,4},{1,5}; W_7 con {0,1},{2,3}')
c = 7
B = leer('[0 4] 2 3 [1 5]')
d = Datos(B, c, 0, 1, 2, 3)
pide(d.pesadas == [4, 5], 'las letras pesadas son 4 y 5')
pide(d.rodeada(), 'B está rodeada')
pide(d.estructura(), 'B cumple (E0) a (E3)')
pide(viva_bruta(B, 7, ((0, 1), (2, 3)), 6) is None, 'B es muerta')
pide(not cambios_lema_I(B, 5, 'directa') and
     not cambios_lema_I(B, 5, 'invertida'),
     'el Lema I no permite ningún cambio en B')

# ----------------------------------------------------------------------
print('3. Las tres condiciones del Lema I')
casos = [
    ('Condición 2', '0 1 2', '0 [1 2] 3', 3, 0, 3, '3 [1 2] 0', [0, 1]),
    ('Condición 1', '0 3 1 2', '1 3 2 0 4', 4, 3, 2, '1 2 3 0 4', [0, 3]),
    ('Condición 3', '0 2 1', '0 [2 3] 1', 3, 0, 1, '1 [2 3] 0', [0, 2]),
]
for nombre, sC, sB, n, a, b, sB2, pref in casos:
    C, B, B2 = leer(sC), leer(sB), leer(sB2)
    print(f' {nombre}: C = {sC}, B = {sB}, n = {n}, cambio de {a} y {b}')
    pide(transicion_lit(C, B, n), 'C -> B')
    pide(cambiar(B, a, b) == B2, f"el cambio da {sB2}")
    pide(not transicion_lit(C, B2, n), "C no llega a B'")
    ss = sin_servidor(C, B2, n)
    pide(pref in ss, f'el prefijo {pref} queda sin servidor; todos: {ss}')
    su, orden, c1, c2, c3 = condiciones(B, a, b, n)
    print(f'   forma directa, con a = {a} y b = {b}: sueltas = {su}, '
          f'a antes que b = {orden}, condición 1 = {c1}, condición 2 = {c2}, '
          f'condición 3 = {c3}')
    su, orden, c1, c2, c3 = condiciones(invertir(B), b, a, n)
    print(f'   forma invertida, con a = {b} y b = {a}: sueltas = {su}, '
          f'a después que b = {orden}, condición 1 = {c1}, '
          f'condición 2 = {c2}, condición 3 = {c3}')
print(' Lectura: en el ejemplo de la condición 3 fallan también la 1 y la 2.')

# ----------------------------------------------------------------------
print('4. Disposiciones vivas con la estructura, c = 7')
c = 7
for sB, cima, sE in (('1 5 [2 3] 0 4', ((1, 4), (5, 6)), '0 2 3 [5 6] [1 4]'),
                     ('0 1 3 4 2 5', ((0, 2), (3, 4)), '[0 2] 5 6 1 [3 4]')):
    B, E = leer(sB), leer(sE)
    (u, v), (x, y) = cima
    d = Datos(B, c, u, v, x, y)
    print(f' B = {sB}, cima {cima}, E = {sE}')
    pide(vale_H(c, tuple(b for b in B if len(b) == 2), x, y), 'vale (H)')
    pide(d.E0() and d.E1() and d.E2() and d.E3(), 'B cumple (E0) a (E3)')
    pide(transicion_lit(B, E, 6), 'B -> E')
    esperado = sorted([cima[0], cima[1]] +
                      [(z,) for z in range(7) if z not in (u, v, x, y)])
    pide(sorted(E) == esperado, 'E es una disposición de W_7')

# ----------------------------------------------------------------------
print('5. «Mover un solo bloque vecino»: ejemplo del caso G, c = 8')
C = leer('1 2 0 5 3 4')
B = leer('0 4 1 6 3 5 2')
B2 = leer('0 6 1 4 3 5 2')
cima = ((1, 3), (6, 7))
conts = [X for X in disposiciones(7, ()) if transicion_lit(C, X, 6)]
vivas = [X for X in conts if viva_bruta(X, 8, cima, 7) is not None]
pide(len(conts) == 4208, f'C tiene {len(conts)} continuaciones (nota: 4208)')
pide(len(vivas) == 2764, f'{len(vivas)} son vivas (nota: 2764)')


def distancia(X, Y):
    """Cantidad mínima de cambios de bloques vecinos entre dos listas."""
    lugar = {blo: i for i, blo in enumerate(Y)}
    perm = [lugar[blo] for blo in X]
    return sum(1 for i in range(len(perm)) for j in range(i + 1, len(perm))
               if perm[i] > perm[j])


por_dist = Counter(distancia(B, X) for X in vivas)
print('   vivas por distancia a B:', dict(sorted(por_dist.items())))
pide(por_dist[1] == 0 and por_dist[2] == 0,
     'ninguna viva a uno o dos cambios de bloques vecinos')
pide(por_dist[3] == 4, f'{por_dist[3]} vivas a tres cambios (nota: 4)')
a3 = [texto(X) for X in vivas if distancia(B, X) == 3]
print('   vivas a tres cambios:', a3)
pide(texto(B2) in a3, "B' es una de ellas")
# segunda lectura: caminos que pasan solo por continuaciones de C
conj = set(conts)
dist = {B: 0}
cola = [B]
while cola:
    X = cola.pop(0)
    for i in range(len(X) - 1):
        Y = list(X)
        Y[i], Y[i + 1] = Y[i + 1], Y[i]
        Y = tuple(Y)
        if Y in conj and Y not in dist:
            dist[Y] = dist[X] + 1
            cola.append(Y)
por_dist2 = Counter(dist[X] for X in vivas if X in dist)
print('   vivas por distancia, con caminos dentro de las continuaciones:',
      dict(sorted(por_dist2.items())), '; sin camino:',
      sum(1 for X in vivas if X not in dist))

# ----------------------------------------------------------------------
print('6. Fallas de dos intentos descartados, con la definición literal')
print(' «La letra nueva en una punta», c = 8: C = 0 1 3 4 2 5;'
      ' W_7 con {0,2} y {3,4}')
C = leer('0 1 3 4 2 5')
conts = [X for X in disposiciones(7, ((0, 2), (3, 4)))
         if transicion_lit(C, X, 6)]
pide(len(conts) > 0, f'C tiene {len(conts)} continuaciones')
pide(all(X[0] != (6,) and X[-1] != (6,) for X in conts),
     'ninguna continuación tiene a n = 6 primera o última')
print(' «Sacar a n de la zona», c = 9: C = 0 1 2 4 5 3 6;'
      ' W_8 con {1,3} y {4,5}; u = 0 y v = 2')
C = leer('0 1 2 4 5 3 6')
conts = [X for X in disposiciones(8, ((1, 3), (4, 5)))
         if transicion_lit(C, X, 7)]
pide(len(conts) > 0, f'C tiene {len(conts)} continuaciones')
dentro = 0
for X in conts:
    pos = posiciones(X)
    if min(pos[0], pos[2]) < pos[7] < max(pos[0], pos[2]):
        dentro += 1
pide(dentro == len(conts),
     'toda continuación tiene a n = 7 estrictamente entre 0 y 2')
# La nota dice: el Teorema A no lo contradice. Cima {0,2},{7,8}: caso G.
vivas = [X for X in conts if viva_bruta(X, 9, ((0, 2), (7, 8)), 8)]
pide(len(vivas) > 0,
     f'con la cima {{0,2}},{{7,8}}, {len(vivas)} de las continuaciones '
     f'son vivas')

# ----------------------------------------------------------------------
print('7. Una B muerta y rodeada que el Lema I lleva a una viva, c = 8')
print(' W_6 y W_7 sin parejas; W_8 con {1,2} y {3,4}')
c = 8
C = leer('0 1 5 3 4 2')
B = leer('0 1 5 3 4 2 6')
B2 = leer('1 0 5 3 4 2 6')
E = leer('[1 2] 5 6 7 0 [3 4]')
cima = ((1, 2), (3, 4))
d = Datos(B, c, 1, 2, 3, 4)
pide(transicion_lit(C, B, 6), 'C -> B')
pide(vale_H(c, (), 3, 4), 'vale (H)')
pide(viva_bruta(B, 8, cima, 7) is None, 'B es muerta (recorrido de toda E)')
pide(d.estructura(), 'B cumple (E0) a (E3)')
pide(d.pesadas == [5, 6] and d.rodeada(),
     'B está rodeada: la 5 antes de 3 y 4; la 6 después')
pide(not d.hip_K_antes() and not d.hip_K_despues(),
     'no vale la hipótesis de la Proposición K')
pide((0, 1) in cambios_lema_I(B, 6, 'directa') and cambiar(B, 0, 1) == B2,
     "el cambio de 0 y 1 es un cambio del Lema I; da B' = 1 0 5 3 4 2 6")
pide(transicion_lit(C, B2, 6), "C -> B'")
pide(Datos(B2, c, 1, 2, 3, 4).rodeada(), "B' está rodeada")
pide(transicion_lit(B2, E, 7), "B' -> E = [1 2] 5 6 7 0 [3 4]")
pide(sorted(E) == sorted(leer('[1 2] [3 4] 0 5 6 7')),
     'E es una disposición de W_8')

print(f'Total de comprobaciones malas: {malas}')
