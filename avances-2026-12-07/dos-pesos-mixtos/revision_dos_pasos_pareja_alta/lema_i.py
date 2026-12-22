#!/usr/bin/env python3
"""Lema I, control exhaustivo del revisor.

Recorre toda transición C -> B. C es una disposición de W_{c-2} y B una
de W_{c-1}, con todo emparejamiento parcial en las dos palabras. No pide
compatibilidad. Aplica todo cambio que el lema permite, en las dos formas.
Comprueba C -> B' con la definición literal (conjuntos) y con máscaras.

Además cuenta, para cada variante del enunciado, los cambios que rompen
la transición. Las variantes están en el diccionario VARIANTES.

Uso: python3 -B lema_i.py [c_max]      (por defecto 7)
"""
import sys
import time

from nucleo import (Tablas, disposiciones, emparejamientos, pref_masc,
                    texto, transicion_lit, transicion_rap)
from ventana import cambiar, cambiar_bloques, cambios_lema_I, posiciones

c_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
t0 = time.time()


# ----------------------------------------------------------------------
# Variantes. Cada una devuelve la lista de disposiciones B' que propone.
# Trabajan en la forma directa. La forma invertida se obtiene al invertir.
# ----------------------------------------------------------------------

def var_sin_cond2(B, n):
    """b cumple 1 y 3. a es suelta, anterior a b, y no es la más pesada."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not antes or not all(z < b for z in antes):
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        for a in antes:
            if a != max(antes) and len(B[pos[a]]) == 1:
                res.append(cambiar(B, a, b))
    return res


def var_sin_cond1(B, n):
    """a es la más pesada anterior a b, suelta. Vale 3. b pesa menos que a."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not antes:
            continue
        a = max(antes)
        if len(B[pos[a]]) != 1 or a < b:
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        res.append(cambiar(B, a, b))
    return res


def var_sin_cond3(B, n):
    """Valen 1 y 2 y falla 3. Debe ser vacía: 1 implica 3."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not antes or not all(z < b for z in antes):
            continue
        a = max(antes)
        if len(B[pos[a]]) != 1:
            continue
        if b == n or pos[n] > pos[b]:
            continue
        res.append(cambiar(B, a, b))
    return res


def var_a_en_pareja(B, n):
    """Como el lema, pero a está en una pareja. Cambia el bloque entero."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not antes or not all(z < b for z in antes):
            continue
        a = max(antes)
        if len(B[pos[a]]) != 2:
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        res.append(cambiar_bloques(B, pos[a], pos[b]))
    return res


def var_b_en_pareja(B, n):
    """El bloque de b es una pareja [p q], con p y q más pesadas que toda
    letra anterior. a es la más pesada anterior, suelta. n no está antes.
    Cambia el bloque de la pareja con a."""
    pos = posiciones(B)
    res = []
    for i, blo in enumerate(B):
        if len(blo) != 2:
            continue
        antes = [z for z in pos if pos[z] < i]
        if not antes or not all(z < min(blo) for z in antes):
            continue
        a = max(antes)
        if len(B[pos[a]]) != 1:
            continue
        if not (n in blo or pos[n] > i):
            continue
        res.append(cambiar_bloques(B, pos[a], i))
    return res


def var_b_en_pareja_una(B, n):
    """El bloque de b es una pareja [p q]. Solo la letra q pesa más que
    toda letra anterior. a es la más pesada anterior, suelta. n no está
    antes. Cambia el bloque de la pareja con a."""
    pos = posiciones(B)
    res = []
    for i, blo in enumerate(B):
        if len(blo) != 2:
            continue
        antes = [z for z in pos if pos[z] < i]
        if not antes or not all(z < max(blo) for z in antes):
            continue
        if all(z < min(blo) for z in antes):
            continue                      # ese caso es la variante anterior
        a = max(antes)
        if len(B[pos[a]]) != 1:
            continue
        if not (n in blo or pos[n] > i):
            continue
        res.append(cambiar_bloques(B, pos[a], i))
    return res


def var_a_local(B, n):
    """b cumple 1 y 3. a es suelta, anterior a b, más pesada que toda letra
    entre a y b, y no es la más pesada anterior."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not antes or not all(z < b for z in antes):
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        for a in antes:
            if a == max(antes) or len(B[pos[a]]) != 1:
                continue
            entre = [z for z in antes if pos[z] > pos[a]]
            if all(z < a for z in entre):
                res.append(cambiar(B, a, b))
    return res


def var_mover_adelante(B, n):
    """b cumple 1 y 3. b pasa al primer lugar. Las demás no cambian de orden."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1 or pos[b] == 0:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not all(z < b for z in antes):
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        L = list(B)
        blo = L.pop(pos[b])
        res.append(tuple([blo] + L))
    return res


def var_bajar_un_lugar(B, n):
    """b cumple 1 y 3. b cambia de lugar con el bloque justo anterior."""
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1 or pos[b] == 0:
            continue
        antes = [z for z in pos if pos[z] < pos[b]]
        if not all(z < b for z in antes):
            continue
        if not (b == n or pos[n] > pos[b]):
            continue
        res.append(cambiar_bloques(B, pos[b] - 1, pos[b]))
    return res


VARIANTES = [
    ('sin la condición 2 (a suelta anterior, no la más pesada)',
     var_sin_cond2),
    ('sin la condición 1 (b más liviana que a)', var_sin_cond1),
    ('con 1 y 2 y sin 3', var_sin_cond3),
    ('a en una pareja, cambio del bloque entero', var_a_en_pareja),
    ('b en una pareja, las dos letras sobre todo lo anterior',
     var_b_en_pareja),
    ('b en una pareja, solo b sobre todo lo anterior', var_b_en_pareja_una),
    ('a más pesada solo que las letras entre a y b', var_a_local),
    ('b pasa al primer lugar', var_mover_adelante),
    ('b cambia con el bloque justo anterior', var_bajar_un_lugar),
]

total_fallas = 0
for c in range(3, c_max + 1):
    n = c - 2
    T = Tablas(c - 1)
    viejas = []
    for mu in emparejamientos(c - 2):
        for C in disposiciones(c - 2, mu):
            viejas.append((C, pref_masc(C)))
    nuevas = []
    for nu in emparejamientos(c - 1):
        for B in disposiciones(c - 1, nu):
            camb = []
            for forma in ('directa', 'invertida'):
                for a, b in cambios_lema_I(B, n, forma):
                    B2 = cambiar(B, a, b)
                    camb.append((forma, a, b, B2, pref_masc(B2)))
            vars_ = []
            Binv = tuple(reversed(B))
            for k, (_, f) in enumerate(VARIANTES):
                for B2 in f(B, n):
                    vars_.append((k, 'directa', B2, pref_masc(B2)))
                for B2inv in f(Binv, n):
                    B2 = tuple(reversed(B2inv))
                    vars_.append((k, 'invertida', B2, pref_masc(B2)))
            nuevas.append((B, pref_masc(B), camb, vars_))
    trans = cambios = fallas = 0
    por_forma = {'directa': 0, 'invertida': 0}
    con_b_n = 0
    cuenta_var = [[0, 0] for _ in VARIANTES]
    ejemplo_var = [None] * len(VARIANTES)
    for C, pc_ in viejas:
        for B, pb, camb, vars_ in nuevas:
            if not transicion_rap(T, pc_, pb, n):
                continue
            trans += 1
            for forma, a, b, B2, pb2 in camb:
                cambios += 1
                por_forma[forma] += 1
                if b == n:
                    con_b_n += 1
                r1 = transicion_rap(T, pc_, pb2, n)
                r2 = transicion_lit(C, B2, n)
                if not (r1 and r2):
                    fallas += 1
                    if fallas <= 5:
                        print('   FALLA', texto(C), '->', texto(B), forma,
                              a, b, texto(B2))
            for k, forma, B2, pb2 in vars_:
                cuenta_var[k][0] += 1
                if not transicion_rap(T, pc_, pb2, n):
                    cuenta_var[k][1] += 1
                    if ejemplo_var[k] is None:
                        ejemplo_var[k] = (texto(C), texto(B), forma,
                                          texto(B2))
    total_fallas += fallas
    print(f'c={c}: {len(viejas)} disposiciones C, {len(nuevas)} disposiciones '
          f'B, {trans} transiciones, {cambios} cambios '
          f'(directa {por_forma["directa"]}, invertida '
          f'{por_forma["invertida"]}; con b=n: {con_b_n}), {fallas} fallas')
    for k, (nombre, _) in enumerate(VARIANTES):
        tot, rot = cuenta_var[k]
        linea = f'   variante «{nombre}»: {tot} cambios, {rot} rompen'
        if ejemplo_var[k] is not None:
            e = ejemplo_var[k]
            linea += f'; ejemplo: C = {e[0]}, B = {e[1]}, {e[2]}, B\' = {e[3]}'
        print(linea)
    sys.stdout.flush()

print(f'Total de fallas del Lema I: {total_fallas}')
print(f'Tiempo: {time.time() - t0:.1f} s')
