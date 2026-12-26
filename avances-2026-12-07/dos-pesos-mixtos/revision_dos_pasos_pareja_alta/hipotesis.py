#!/usr/bin/env python3
"""Intentos de romper las hipótesis. Datos del revisor.

Recorre toda disposición B de W_{c-1}, con todo emparejamiento, y toda
cima W_c con dos parejas separadas. No pide compatibilidad.

1. Lema E sin (H). Cuenta las B muertas sin la estructura y dice cuál de
   (E0) a (E3) falla.
2. Caso L sin (H): {x,y} es una pareja de W_{c-1}. Arma una E simple y
   comprueba B -> E con la definición literal. La E: [u v] en el lugar de
   la primera de u y v, g en el lugar de la otra y [x y] en su lugar.
3. Todo cambio del Lema I lleva una B rodeada a una B rodeada.
4. La condición 3 del Lema I sale de la condición 1.
5. Sea B muerta y rodeada, con (H). Aplica todas las cadenas de cambios
   del Lema I. Cuenta los pares (B, cima) que llegan a una disposición
   viva.

Uso: python3 -B hipotesis.py [c_max]      (por defecto 7)
"""
import sys
import time
from collections import Counter

from nucleo import (Tablas, bloques, disposiciones, emparejamientos,
                    pref_masc, texto, transicion_lit, viva_dp)
from ventana import (Datos, armar, cambiar, cambios_lema_I, cimas_separadas,
                     es_disposicion_de_cima, posiciones, vale_H)

c_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
t0 = time.time()
malas = 0


def vecinas(B, n):
    """Disposiciones a un cambio del Lema I de B, en las dos formas."""
    return [cambiar(B, a, b)
            for forma in ('directa', 'invertida')
            for a, b in cambios_lema_I(B, n, forma)]


for c in range(4, c_max + 1):
    n = c - 2
    g = c - 1
    T = Tablas(c)
    cnt = Counter()
    ejemplos = {}
    cimas = cimas_separadas(c)
    bl = {k: bloques(c, ((k[0], k[1]), (k[2], k[3]))) for k in cimas}
    cache = {}

    def viva(B, k):
        r = cache.get((B, k))
        if r is None:
            r = viva_dp(T, pref_masc(B), bl[k], g)
            cache[(B, k)] = r
        return r

    for nu in emparejamientos(c - 1):
        cache.clear()
        for B in disposiciones(c - 1, nu):
            pos = posiciones(B)
            # 4. condición 3 frente a condición 1
            for b in range(n + 1):
                if len(B[pos[b]]) != 1:
                    continue
                antes = [z for z in pos if pos[z] < pos[b]]
                if antes and all(z < b for z in antes):
                    cnt['4: letras sueltas b con la condición 1'] += 1
                    if not (b == n or pos[n] > pos[b]):
                        cnt['4: con la condición 1 y sin la 3'] += 1
                        malas += 1
            camb = vecinas(B, n)
            for k in cimas:
                u, v, x, y = k
                H = vale_H(c, nu, x, y)
                d = Datos(B, c, u, v, x, y)
                caso = 'G' if y == g else 'L'
                if d.rodeada():
                    # 3. rodeada se conserva
                    for B2 in camb:
                        cnt['3: cambios del Lema I en una B rodeada'] += 1
                        if not Datos(B2, c, u, v, x, y).rodeada():
                            cnt['3: cambios que rompen «rodeada»'] += 1
                            malas += 1
                    # 5. cadenas de cambios desde una B muerta y rodeada
                    if H and not viva(B, k):
                        cnt['5: pares (B muerta y rodeada, cima) con (H)'] += 1
                        vistos = {B}
                        cola = [B]
                        llega = False
                        while cola:
                            X = cola.pop()
                            for Y in vecinas(X, n):
                                if Y not in vistos:
                                    vistos.add(Y)
                                    cola.append(Y)
                                    if viva(Y, k):
                                        llega = True
                        if len(vistos) > 1:
                            cnt['5: pares con algún cambio del Lema I'] += 1
                        if llega:
                            cnt['5: pares que llegan a una viva'] += 1
                            ejemplos.setdefault(
                                '5', f'B = {texto(B)}, cima {{{u},{v}}} '
                                     f'{{{x},{y}}}')
                if H:
                    continue
                cnt[f'1: caso {caso} sin (H): pares'] += 1
                if not viva(B, k):
                    cnt[f'1: caso {caso} sin (H): muertas'] += 1
                    fallan = [nom for nom, val in
                              (('E0', d.E0()), ('E1', d.E1()), ('E2', d.E2()),
                               ('E3', d.E3())) if not val]
                    cnt[f'1: caso {caso} sin (H): muertas, falla '
                        + '+'.join(fallan)] += 1
                    ejemplos.setdefault(
                        f'1: caso {caso}',
                        f'B = {texto(B)}, cima {{{u},{v}}} {{{x},{y}}}')
                if caso == 'L':
                    # 2. E simple
                    cnt['2: caso L sin (H): pares'] += 1
                    if pos[u] == pos[v]:
                        E, _ = armar(B, {u: (u, v), x: (x, y)}, {u, v, x, y})
                        E = E + ((g,),)
                    else:
                        l1, l2 = (u, v) if pos[u] < pos[v] else (v, u)
                        E, _ = armar(B, {l1: (u, v), l2: (g,), x: (x, y)},
                                     {u, v, x, y})
                    ok = es_disposicion_de_cima(E, c, u, v, x, y) and \
                        transicion_lit(B, E, g)
                    if not ok:
                        cnt['2: caso L sin (H): la E simple falla'] += 1
                        malas += 1
    print(f'=== c = {c} ===')
    for k in sorted(cnt):
        print(f'   {k}: {cnt[k]}')
    for k in sorted(ejemplos):
        print(f'   ejemplo, {k}: {ejemplos[k]}')
    print(f'   tiempo acumulado: {time.time() - t0:.1f} s')
    sys.stdout.flush()

print(f'Total de comprobaciones malas: {malas}')
