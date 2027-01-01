#!/usr/bin/env python3
# Exploración de la nota «Forma normal de una continuación». Ningún humano revisó este programa.
#
# Lee casos mínimos de un registro (líneas «minima k=...»). Toma los que tienen parejas en el origen.
# Recorre cada continuación y cada asignación de modos a los lugares pedidos.
# Arma el esquema de la asignación: la sucesión de juntas entre tramos de modo constante.
# Informa qué juntas tocan a las parejas del origen y qué esquemas tienen menos juntas.
# Es exploración: no prueba nada.
#
# Juntas (entre dos lugares pedidos seguidos, m < m'):
#   I>II:P    cambia de modo I a II y cruza una pareja del destino (el hueco de la nota).
#   I>II      cambia de I a II con dos letras sueltas del destino.
#   II>I      cambia de II a I; el destino no pone letras.
#   AI, AII   no cambia de modo; una pareja del origen queda alineada con una pareja del destino.
#   XI, XII   no cambia de modo; una pareja del origen queda frente a letras sueltas del destino.
#   Con «:p» la junta cruza una pareja del origen y cambia de modo.
#
# Uso: python3 explora_juntas_pareja.py [paso_por_clases.log]
import collections
import itertools
import sys

import control_forma_normal as c


def esquemas(bloques):
    S, rango = c.con_pesos(bloques)
    Sl = c.lineal(S)
    N = len(Sl)
    g = N
    rg = dict(rango)
    rg[g] = 9
    esp = {r: z for z, r in rango.items() if r in (1, 3, 5, 7)}
    parejas = [(esp[1], esp[3]), (esp[5], esp[7])]
    pedidos = [0]
    pos = 0
    for blk in S[:-1]:
        pos += len(blk)
        pedidos.append(pos)
    pedidos.append(N)
    en_pareja = collections.Counter()
    mejores = None
    conts = c.continuaciones(S, parejas, g)
    for Y in conts:
        Yl = c.lineal(Y)
        bY = set(c.bordes(Y)) | {0, N + 1}
        mI, mII = c.modos(Sl, Yl, g, rg)
        huecos = [h for h in range(1, N + 1) if h not in bY]
        opciones = []
        for m in pedidos:
            if m == 0:
                opciones.append(['I'])
            elif m == N:
                opciones.append(['II'])
            else:
                op = []
                if mI[m] and m in bY:
                    op.append('I')
                if mII[m] and (m + 1) in bY:
                    op.append('II')
                opciones.append(op)
        for modos in itertools.product(*opciones):
            juntas = []
            for i in range(len(pedidos) - 1):
                m, m2 = pedidos[i], pedidos[i + 1]
                a, b = modos[i], modos[i + 1]
                lo = m + (1 if a == 'II' else 0)
                hi = m2 + (1 if b == 'II' else 0)
                cruza = any(lo < h and h + 1 <= hi for h in huecos)
                d = m2 - m
                if a == b:
                    if d == 1:
                        continue
                    nombre = ('A' if cruza else 'X') + a
                else:
                    nombre = a + '>' + b + (':p' if d == 2 else '') + (':P' if cruza else '')
                juntas.append(nombre)
                if d == 2:
                    en_pareja[nombre] += 1
            clave = ' . '.join(juntas)
            if mejores is None or len(juntas) < mejores[0]:
                mejores = (len(juntas), {clave})
            elif len(juntas) == mejores[0]:
                mejores[1].add(clave)
    return len(conts), en_pareja, mejores


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else 'paso_por_clases.log'
    minimos = c.lee_minimos(ruta)
    con = [b for b in minimos if any(len(x) == 2 for x in b)]
    print('casos minimos leidos', len(minimos), '; con parejas en el origen', len(con))
    toca = collections.Counter()
    firma = collections.Counter()
    por_esquema = collections.Counter()
    juntas_minimas = collections.Counter()
    for b in con:
        n, en_pareja, mejores = esquemas(b)
        for t in en_pareja:
            toca[t] += 1
        firma[tuple(sorted(en_pareja))] += 1
        juntas_minimas[mejores[0]] += 1
        for e in mejores[1]:
            por_esquema[e] += 1
    print('juntas que tocan a la pareja del origen (casos con alguna asignacion de ese tipo):')
    for t, n in sorted(toca.items()):
        print('  %-10s %d' % (t, n))
    print('conjunto de tipos por caso:')
    for f, n in sorted(firma.items(), key=lambda x: -x[1]):
        print('  %4d  %s' % (n, ', '.join(f)))
    print('cantidad minima de juntas por caso:', dict(sorted(juntas_minimas.items())))
    print('esquemas con la cantidad minima de juntas (casos que lo admiten):')
    for e, n in sorted(por_esquema.items(), key=lambda x: -x[1]):
        print('  %4d  %s' % (n, e))


if __name__ == '__main__':
    main()
