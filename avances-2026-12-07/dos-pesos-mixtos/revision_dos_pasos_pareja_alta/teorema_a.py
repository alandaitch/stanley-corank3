#!/usr/bin/env python3
"""Proposición K y Teorema A, control del revisor.

Recorre toda C de W_{c-2} y toda B de W_{c-1}, con todo emparejamiento
en las dos palabras, y toda cima W_c con exactamente dos parejas.
No pide compatibilidad.

Parte D (búsqueda directa, sin el proceso). Para toda C, toda palabra
W_{c-1} y toda cima: si C tiene continuación, busca una continuación viva.
Una terna (C, W_{c-1}, cima) sin continuación viva es una falla de dos
pasos. El Teorema A dice: con (H) e y >= c-3 no hay fallas.

Parte K (proceso). Para toda terna (C, B, cima) con C -> B, B muerta,
cima separada y (H): comprueba (E0) a (E3). Si vale la hipótesis de la
Proposición K, corre el proceso de la prueba en cada forma que valga.
Cada paso debe ser un cambio del Lema I y dar una continuación de C.
El proceso debe terminar en una continuación viva.

Uso: python3 -B teorema_a.py [c_max]      (por defecto 7)
"""
import sys
import time
from collections import Counter

from nucleo import (Tablas, bloques, disposiciones, emparejamientos,
                    invertir, pref_masc, texto, transicion_lit,
                    transicion_rap, viva_dp)
from ventana import (Datos, cambiar, cambios_lema_I, cimas_dos_parejas,
                     paso_K, vale_H)

c_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
t0 = time.time()
total_err = 0


def ternas_de(m, parejas):
    return [frozenset((a, b, m)) for a, b in parejas]


def de_sistema(c, mu, nu, cima):
    """Las tres palabras vienen de un sistema de ternas."""
    ts = ternas_de(c - 2, mu) + ternas_de(c - 1, nu) + ternas_de(c, cima)
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            if len(ts[i] & ts[j]) > 1:
                return False
    return True


def cadena_K(B, c, u, v, x, y, forma, idx, viva_bits):
    """Proceso de la Proposición K desde B. Devuelve la lista de
    disposiciones B', B'', ... La última es viva. forma: 'antes' o
    'después'. La segunda forma invierte, aplica la primera e invierte.
    """
    n = c - 2
    res = []
    act = B
    while True:
        if forma == 'antes':
            a, b = paso_K(act, c, u, v, x, y)
            assert (a, b) in cambios_lema_I(act, n, 'directa'), \
                'el paso no es un cambio del Lema I'
        else:
            inv = invertir(act)
            a, b = paso_K(inv, c, u, v, x, y)
            assert (a, b) in cambios_lema_I(inv, n, 'directa'), \
                'el paso no es un cambio del Lema I'
            assert (a, b) in cambios_lema_I(act, n, 'invertida'), \
                'el paso no es un cambio de la forma invertida'
        sig = cambiar(act, a, b)
        # b baja de lugar (primera forma) o sube (segunda)
        pa = [i for i, blo in enumerate(act) if blo == (b,)][0]
        ps = [i for i, blo in enumerate(sig) if blo == (b,)][0]
        assert (ps < pa) if forma == 'antes' else (ps > pa), \
            'b no avanza'
        res.append(sig)
        if viva_bits >> idx[sig] & 1:
            return res
        # sig es muerta: debe cumplir (E0) a (E3) y la hipótesis
        d = Datos(sig, c, u, v, x, y)
        assert d.estructura(), 'muerta sin la estructura en el proceso'
        assert d.hip_K_antes() if forma == 'antes' else d.hip_K_despues(), \
            'la hipótesis se pierde en el proceso'
        act = sig
        assert len(res) <= 2 * len(B), 'el proceso no termina'


for c in range(4, c_max + 1):
    n = c - 2
    g = c - 1
    T = Tablas(c)
    mus = emparejamientos(c - 2)
    nus = emparejamientos(c - 1)
    Cs = []
    for imu, mu in enumerate(mus):
        for C in disposiciones(c - 2, mu):
            Cs.append((C, imu, pref_masc(C)))
    Bs = []
    idx = {}
    masc_nu = []
    for inu, nu in enumerate(nus):
        m = 0
        for B in disposiciones(c - 1, nu):
            idx[B] = len(Bs)
            m |= 1 << len(Bs)
            Bs.append((B, inu, pref_masc(B)))
        masc_nu.append(m)
    cimas = cimas_dos_parejas(c)
    viva_bits = []
    for p, q, sep in cimas:
        be = bloques(c, (p, q))
        m = 0
        for i, (B, inu, pb) in enumerate(Bs):
            if viva_dp(T, pb, be, g):
                m |= 1 << i
        viva_bits.append(m)
    # transiciones C -> B
    cont = []
    pred = [[] for _ in Bs]
    trans = 0
    for ic, (C, imu, pc_) in enumerate(Cs):
        m = 0
        for i, (B, inu, pb) in enumerate(Bs):
            if transicion_rap(T, pc_, pb, n):
                m |= 1 << i
                pred[i].append(ic)
                trans += 1
        cont.append(m)
    print(f'=== c = {c} ===')
    print(f'   {len(Cs)} disposiciones C, {len(Bs)} disposiciones B, '
          f'{len(cimas)} cimas, {trans} transiciones C -> B')

    # ------------------------------------------------------------------
    # Parte D: búsqueda directa
    # ------------------------------------------------------------------
    cnt = Counter()
    fallas_dos = []
    for ic, (C, imu, pc_) in enumerate(Cs):
        for inu, nu in enumerate(nus):
            conts = cont[ic] & masc_nu[inu]
            if not conts:
                cnt['D: pares (C, W_{c-1}) sin continuación'] += 1
                continue
            cnt['D: pares (C, W_{c-1}) con continuación'] += 1
            for it, (p, q, sep) in enumerate(cimas):
                # y: la más pesada de las cuatro letras. x: su compañera.
                if p[1] > q[1]:
                    x, y = p
                else:
                    x, y = q
                H = vale_H(c, nu, x, y)
                alta = y >= c - 3
                k = ('con (H)' if H else 'sin (H)') + ', ' + \
                    ('y >= c-3' if alta else 'y <= c-4')
                cnt[f'D: casos {k}'] += 1
                if sep and y == g and not H:
                    cnt['D: casos del caso G sin (H)'] += 1
                if conts & viva_bits[it]:
                    continue
                cnt[f'D: fallas de dos pasos {k}'] += 1
                if not sep:
                    cnt['D: fallas con parejas no separadas'] += 1
                fallas_dos.append((C, mus[imu], nu, (p, q), H, y, sep))
    for k in sorted(cnt):
        print(f'   {k}: {cnt[k]}')
    clases = Counter()
    for C, mu, nu, cima, H, y, sep in fallas_dos:
        clases[(('con (H)' if H else 'sin (H)'), f'y={y}',
                'W_{c-2} con %d parejas' % len(mu),
                'de un sistema de ternas' if de_sistema(c, mu, nu, cima)
                else 'no viene de un sistema')] += 1
    for k in sorted(clases):
        print(f'   D: fallas de dos pasos, {", ".join(k)}: {clases[k]}')
    if fallas_dos:
        pares_c = {(C, cima) for C, mu, nu, cima, H, y, sep in fallas_dos}
        medio = Counter(len(nu) for C, mu, nu, cima, H, y, sep in fallas_dos)
        print(f'   D: fallas de dos pasos, contadas por (C, W_{{c-1}}, cima): '
              f'{len(fallas_dos)}; pares (C, cima) distintos: {len(pares_c)}')
        print(f'   D: fallas de dos pasos, por cantidad de parejas de '
              f'W_{{c-1}}: {dict(sorted(medio.items()))}')
    vistos = set()
    for C, mu, nu, cima, H, y, sep in fallas_dos:
        clave = (H, len(mu) > 0, de_sistema(c, mu, nu, cima), y >= c - 3)
        if clave in vistos:
            continue
        vistos.add(clave)
        print(f'   D: ejemplo de falla: C = {texto(C)}; W_{c-2} con {mu}; '
              f'W_{c-1} con {nu}; W_{c} con {cima}; (H) = {H}; y = {y}')
    mala = cnt['D: fallas de dos pasos con (H), y >= c-3']
    if mala:
        total_err += mala
        print('   ERROR: el Teorema A falla por búsqueda directa')
    if cnt['D: fallas con parejas no separadas']:
        total_err += 1
        print('   ERROR: falla con parejas no separadas')

    # ------------------------------------------------------------------
    # Parte K: el proceso
    # ------------------------------------------------------------------
    cntK = Counter()
    repaso = 0
    largo_max = 0
    ej_largo = None
    errores = []
    y_rodeadas = Counter()
    for it, (p, q, sep) in enumerate(cimas):
        if not sep:
            continue
        (u, v), (x, y) = p, q
        vb = viva_bits[it]
        for i, (B, inu, pb) in enumerate(Bs):
            if vb >> i & 1:
                continue
            if not vale_H(c, nus[inu], x, y):
                continue
            np_ = len(pred[i])
            cntK['K: pares (B muerta, cima) con (H)'] += 1
            if np_ == 0:
                cntK['K: pares (B muerta, cima) sin ninguna C'] += 1
                continue
            cntK['K: ternas (C, B muerta, cima)'] += np_
            d = Datos(B, c, u, v, x, y)
            if not d.estructura():
                cntK['K: ternas sin la estructura'] += np_
                errores.append(f'muerta sin la estructura: {texto(B)} {p} {q}')
                continue
            formas = []
            if d.hip_K_antes():
                formas.append('antes')
            if d.hip_K_despues():
                formas.append('después')
            if d.rodeada():
                cntK['K: ternas con B rodeada'] += np_
                y_rodeadas[y] += np_
            if bool(formas) == d.rodeada():
                errores.append(f'rodeada y la hipótesis no son '
                               f'complementarias: {texto(B)} {p} {q}')
            if not formas:
                cntK['K: ternas sin la hipótesis'] += np_
                if y >= c - 3:
                    errores.append(f'y >= c-3 sin la hipótesis: '
                                   f'{texto(B)} {p} {q}')
                continue
            cntK[f'K: ternas con {len(formas)} formas de la hipótesis'] += np_
            for forma in formas:
                try:
                    cad = cadena_K(B, c, u, v, x, y, forma, idx, vb)
                except AssertionError as e:
                    errores.append(f'proceso ({forma}): {e}: {texto(B)} '
                                   f'{p} {q}')
                    continue
                if len(cad) > largo_max:
                    largo_max = len(cad)
                    ej_largo = (B, p, q, forma, cad)
                cntK[f'K: procesos de {len(cad)} cambios'] += np_
                cntK['K: procesos'] += np_
                bits = [idx[Bx] for Bx in cad]
                for ic in pred[i]:
                    m = cont[ic]
                    for jb, Bx in zip(bits, cad):
                        if not (m >> jb & 1):
                            errores.append(
                                f'el cambio no da una continuación: '
                                f'C = {texto(Cs[ic][0])}, B = {texto(B)}, '
                                f"B' = {texto(Bx)}, {p} {q}")
                        else:
                            # repaso literal: todos hasta c = 6; uno de
                            # cada 7 con c mayor
                            repaso += 1
                            if c <= 6 or repaso % 7 == 0:
                                cntK['K: repasos literales de C -> B\''] += 1
                                if not transicion_lit(Cs[ic][0], Bx, n):
                                    errores.append('repaso literal')
    for k in sorted(cntK):
        print(f'   {k}: {cntK[k]}')
    print(f'   K: y de las ternas rodeadas: {dict(sorted(y_rodeadas.items()))}')
    print(f'   K: proceso más largo: {largo_max} cambios')
    if ej_largo:
        B, p, q, forma, cad = ej_largo
        print(f'   K: ejemplo: B = {texto(B)}, cima {p} {q}, forma {forma}: '
              + ' ; '.join(texto(Bx) for Bx in cad))
    for e in errores[:20]:
        print('   ERROR', e)
    total_err += len(errores)
    print(f'   tiempo acumulado: {time.time() - t0:.1f} s')
    sys.stdout.flush()

print(f'Total de errores: {total_err}')
