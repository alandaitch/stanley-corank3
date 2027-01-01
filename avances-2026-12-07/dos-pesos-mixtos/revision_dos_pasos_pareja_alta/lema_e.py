#!/usr/bin/env python3
"""Lema E, control del revisor.

Recorre toda disposición B de W_{c-1}, con todo emparejamiento, y toda
cima W_c con exactamente dos parejas. No pide compatibilidad.

Parte A (cierre). Con (H) y (E0): aplica el cierre de la prueba. Pide que
haya construcción si y solo si falla (E1), (E2) o (E3). Arma cada E desde
la tabla, con todo orden dentro de las parejas de B. Comprueba: E es una
disposición de W_c; V es un prefijo; V es el de la columna «V en cada
tramo»; vale la regla (i) o (ii) dicha; y B -> E con la definición literal.

Parte B (filas). Aplica toda fila cuya columna «Orden en B y condición»
vale, con o sin (E0) y con o sin (H). Mismas comprobaciones.

Parte C (fuerza bruta). No usa las tablas. Decide si B es viva con una
búsqueda. Comprueba: muerta implica (E0); con (H), muerta implica (E1),
(E2) y (E3). Cuenta las B vivas con la estructura. Con parejas no
separadas pide que toda B sea viva (Lema P, punto 1).

Uso: python3 -B lema_e.py [c_max] [procesos]     (por defecto 7 y 1)
"""
import sys
import time
from collections import Counter
from multiprocessing import Pool

from nucleo import (Tablas, bloques, disposiciones, emparejamientos,
                    gale_lit, invertir, pref_masc, prefijos_lit, texto,
                    transicion_lit, viva_bruta, viva_dp)
from ventana import (Datos, _ordenes_internos, armar, cimas_dos_parejas,
                     es_disposicion_de_cima, tablas_aplicables, vale_H)


def verificar(B, d, uso, c):
    """Comprueba un uso de una tabla sobre B. Devuelve (error, lista de E)."""
    nombre, nombrados, poner, quitar, tramos = uso
    g = c - 1
    idx = [d.pos[z] for z in nombrados]
    if idx != sorted(idx) or len(set(idx)) != len(idx):
        return 'orden de los bloques nombrados', []
    if not set(poner) <= quitar:
        return 'lugar de una letra no quitada', []
    Es = []
    for Bord in _ordenes_internos(B, True):
        E, lugar = armar(Bord, poner, quitar)
        if not es_disposicion_de_cima(E, c, d.u, d.v, d.x, d.y):
            return 'E no es una disposición de W_c', []
        prefE = set(prefijos_lit(E))
        for j in range(len(B) + 1):
            P = frozenset(z for blo in B[:j] for z in blo)
            V = frozenset(z for blo, i in zip(E, lugar) if i < j
                          for z in blo)
            if V not in prefE:
                return 'V no es un prefijo de E', []
            t = sum(1 for i in idx if i < j)
            if t == 0:
                if V != P:
                    return 'V distinto de P antes del primer bloque', []
                continue
            sale, entra, regla = tramos[t - 1]
            if not sale <= P or (entra & (P - sale)):
                return 'tramo mal formado', []
            if V != (P - sale) | entra:
                return f'V del tramo {t}', []
            if regla == 'i':
                if not (len(V) == len(P) and gale_lit(P, V, c)):
                    return f'regla (i) del tramo {t}', []
            else:
                if not (len(V) == len(P) + 1 and gale_lit(V, P | {g}, c)):
                    return f'regla (ii) del tramo {t}', []
        if not transicion_lit(B, E, g):
            return 'B -> E', []
        Es.append(E)
    return None, Es


def trabajo(arg):
    c, nus, con_bruta = arg
    g = c - 1
    T = Tablas(c)
    cimas = cimas_dos_parejas(c)
    bloques_cima = {(p, q): bloques(c, (p, q)) for p, q, _ in cimas}
    cnt = Counter()
    usos_tabla = Counter()
    errores = []
    ejemplos = {}

    def error(txt):
        if len(errores) < 20:
            errores.append(txt)
        cnt['ERRORES'] += 1

    for nu in nus:
        for B in disposiciones(c - 1, nu):
            pb = pref_masc(B)
            Binv = invertir(B)
            for p, q, sep in cimas:
                viva = viva_dp(T, pb, bloques_cima[(p, q)], g)
                if con_bruta:
                    vb = viva_bruta(B, c, (p, q), g) is not None
                    cnt['C: dinámica contra recorrido'] += 1
                    if vb != viva:
                        error(f'dinámica distinta del recorrido: {texto(B)} '
                              f'{p} {q}')
                if not sep:
                    cnt['C no separadas: pares'] += 1
                    if not viva:
                        cnt['C no separadas: muertas'] += 1
                        error(f'Lema P.1: muerta con parejas no separadas: '
                              f'{texto(B)} {p} {q}')
                    continue
                (u, v), (x, y) = p, q
                caso = 'G' if y == g else 'L'
                H = vale_H(c, nu, x, y)
                tH = 'con (H)' if H else 'sin (H)'
                d = Datos(B, c, u, v, x, y)
                e0 = d.E0()
                est = e0 and d.E1() and d.E2() and d.E3()
                k = f'C {caso} {tH}: '
                cnt[k + 'pares'] += 1
                if not viva:
                    cnt[k + 'muertas'] += 1
                    if not e0:
                        cnt[k + 'muertas sin (E0)'] += 1
                        error(f'Lema P.2: muerta sin (E0): {texto(B)} '
                              f'{p} {q}')
                    elif not est:
                        cnt[k + 'muertas con (E0) y sin la estructura'] += 1
                        ejemplos.setdefault(
                            k + 'muerta sin la estructura',
                            f'c={c}, B = {texto(B)}, cima {p} {q}, '
                            f'E1={d.E1()} E2={d.E2()} E3={d.E3()}')
                        if H:
                            error(f'Lema E: muerta sin la estructura: '
                                  f'{texto(B)} {p} {q}')
                if e0:
                    cnt[k + 'con (E0)'] += 1
                if est:
                    cnt[k + 'con la estructura'] += 1
                    if viva:
                        cnt[k + 'con la estructura y vivas'] += 1
                        ejemplos.setdefault(
                            k + 'viva con la estructura',
                            f'c={c}, B = {texto(B)}, cima {p} {q}')
                dinv = Datos(Binv, c, u, v, x, y)
                # Parte A
                if H and e0:
                    usos = [('directa', B, d, uso)
                            for uso in tablas_aplicables(d, 'cierre')]
                    usos += [('invertida', Binv, dinv, uso)
                             for uso in tablas_aplicables(dinv, 'cierre')]
                    kA = f'A {caso}: '
                    cnt[kA + 'con (E0)'] += 1
                    if usos:
                        cnt[kA + 'con construcción'] += 1
                    else:
                        cnt[kA + 'sin construcción'] += 1
                    if bool(usos) == est:
                        error(f'cierre: construcción y estructura no son '
                              f'complementarias: {texto(B)} {p} {q}')
                    if usos and not viva:
                        error(f'cierre: construcción en una muerta: '
                              f'{texto(B)} {p} {q}')
                    for forma, Bx, dx, uso in usos:
                        err, Es = verificar(Bx, dx, uso, c)
                        usos_tabla[('A', uso[0], forma)] += 1
                        cnt['A: disposiciones E armadas'] += len(Es)
                        if err:
                            error(f'cierre {uso[0]} {forma}: {err}: '
                                  f'{texto(B)} {p} {q}')
                        elif forma == 'invertida':
                            for E in Es:
                                if not transicion_lit(B, invertir(E), g):
                                    error(f'cierre {uso[0]}: la inversa no '
                                          f'sirve: {texto(B)} {p} {q}')
                # Parte B
                for forma, Bx, dx in (('directa', B, d),
                                      ('invertida', Binv, dinv)):
                    for uso in tablas_aplicables(dx, 'fila'):
                        err, Es = verificar(Bx, dx, uso, c)
                        usos_tabla[('B', uso[0], tH)] += 1
                        cnt['B: disposiciones E armadas'] += len(Es)
                        if err:
                            cnt[f'B: filas con error, {tH}'] += 1
                            ejemplos.setdefault(
                                f'B: fila {uso[0]} con error, {tH}',
                                f'c={c}, {err}: B = {texto(Bx)}, '
                                f'cima {p} {q}')
                            if H:
                                error(f'fila {uso[0]} {forma}: {err}: '
                                      f'{texto(Bx)} {p} {q}')
                        elif not viva:
                            error(f'fila {uso[0]}: construcción en una '
                                  f'muerta: {texto(B)} {p} {q}')
    return cnt, usos_tabla, errores, ejemplos


def main():
    c_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    procesos = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    t0 = time.time()
    total_err = 0
    for c in range(4, c_max + 1):
        nus = emparejamientos(c - 1)
        con_bruta = c <= 6
        if procesos > 1 and c >= 7:
            partes = [(c, nus[i::procesos * 6], con_bruta)
                      for i in range(procesos * 6)]
            with Pool(procesos) as pool:
                res = pool.map(trabajo, partes, chunksize=1)
        else:
            res = [trabajo((c, nus, con_bruta))]
        cnt = Counter()
        usos_tabla = Counter()
        errores = []
        ejemplos = {}
        for a, b, e, ej in res:
            cnt.update(a)
            usos_tabla.update(b)
            errores += e
            for k, val in ej.items():
                ejemplos.setdefault(k, val)
        total_err += cnt['ERRORES']
        print(f'=== c = {c} ===')
        for k in sorted(cnt):
            print(f'   {k}: {cnt[k]}')
        for parte in ('A', 'B'):
            linea = ', '.join(f'{k[1]} {k[2]}: {usos_tabla[k]}'
                              for k in sorted(usos_tabla) if k[0] == parte)
            print(f'   usos de las tablas, parte {parte}: {linea}')
        for k in sorted(ejemplos):
            print(f'   ejemplo, {k}: {ejemplos[k]}')
        for e in errores[:20]:
            print('   ERROR', e)
        print(f'   tiempo acumulado: {time.time() - t0:.1f} s')
        sys.stdout.flush()
    print(f'Total de errores: {total_err}')


if __name__ == '__main__':
    main()
