"""Sigue la base por bloques después de un corte de bloques.py (INDUCCION.md, §5).

Con m = 13, bloques.py se cortó en (12, 13, 10, 31, 1, 0): sin cuadrícula y sin lema.
Este programa parte de los testigos que bloques.py alcanzó a escribir.
1. Marca los vectores de los testigos.
2. Recorre R_m(n) para 4 <= n <= 2m + 3 y junta los vectores sin marca.
3. Con cada uno hace lo mismo que bloques.py: z3 en la clase relajada, después los lemas,
   después el eje partido. Un vector sin nada queda anotado como hueco. No corta.
Escribe los testigos nuevos en otro archivo.
Uso: python3 base_resto.py m testigos_mM.gz testigos_mM_resto.gz
"""
import gzip
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
SEG = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SEG)
sys.path.insert(0, os.path.join(os.path.dirname(SEG), 'paquete'))

import verifica as vf          # noqa: E402
import cuadricula_pb as cpb    # noqa: E402
import induccion as ind        # noqa: E402
import no_realizables as nr    # noqa: E402

TOPE = 3600  # segundos por búsqueda de z3, como en bloques.py
M = ENTRADA = SALIDA = None


def marca_testigos():
    marcas = {n: vf.Marcas(n, M) for n in range(4, 2 * M + 4)}
    p1 = subprocess.Popen(['gzip', '-cd', ENTRADA], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    p2 = subprocess.Popen(['cut', '-d;', '-f1'], stdin=p1.stdout, stdout=subprocess.PIPE)
    p1.stdout.close()
    leidas, repetidas, raras = 0, 0, []
    for linea in p2.stdout:
        leidas += 1
        try:
            v = tuple(int(x) for x in linea.split(b','))
            assert len(v) == 6 and v[1] == M
            if not marcas[v[0]].marca(v):
                repetidas += 1
        except (ValueError, AssertionError, KeyError):
            raras.append(linea[:60])
    p2.wait()
    err = p1.stderr.read().decode('utf-8', 'replace').strip()
    cod = p1.wait()
    print(f'{os.path.basename(ENTRADA)}: {leidas} líneas, {repetidas} repetidas, {len(raras)} raras; '
          f'gzip código {cod} {err!r}', flush=True)
    for r in raras[:10]:
        print('  rara', r, flush=True)
    return marcas


def sin_marca(marcas):
    faltan = []
    for n in range(4, 2 * M + 4):
        t = vf.tabla_h3max(n, M)
        mk = marcas[n]
        bm, bn = M * (M - 1) // 2, n * (n - 1) // 2
        region, f0 = 0, len(faltan)
        for C in range(1, bm + 1):
            for V in range(0, bm - C + 1):
                if 2 * C + V > n * (M // 2):
                    break
                for H3 in range(1, t[2 * C][2 * V] + 1):
                    hd = bn - 3 * H3 - C
                    he = n * M - 3 * H3 - 4 * C - 2 * V
                    if hd < 0 or he < 0:
                        break
                    base = ((C * (mk.bm + 1) + V) * (mk.h3 + 1) + H3) * (mk.bn + 1)
                    for H in range(min(hd, he // 2) + 1):
                        k = base + H
                        region += 1
                        if not mk.b[k >> 3] & (1 << (k & 7)):
                            faltan.append((n, M, H3, C, H, V))
        print(f'n={n}: región {region}, sin testigo {len(faltan) - f0}', flush=True)
    return faltan


def main():
    t0 = time.time()
    faltan = sin_marca(marca_testigos())
    print(f'{len(faltan)} vectores sin testigo ({time.time() - t0:.0f} s)', flush=True)
    out = gzip.open(SALIDA, 'wt')
    con_z3, con_eje, fuera, huecos, fallas = 0, 0, [], [], []
    for v in faltan:
        r, f = cpb.relajado_q(*v, tope_s=TOPE)
        if r == 'sat':
            try:
                ind.controla(v, f)
            except Exception as e:  # una cuadrícula rechazada es una falla grave
                fallas.append((v, 'relajada', repr(e)))
                print(f'FALLA DE CONTROL {v}: {e!r}', flush=True)
                continue
            out.write(','.join(map(str, v)) + ';' + ';'.join(''.join(map(str, x)) for x in f) + '\n')
            out.flush()
            con_z3 += 1
            print(f'z3 {v}: cuadrícula controlada ({time.time() - t0:.0f} s)', flush=True)
            continue
        mot = nr.motivo(v)
        if v[0] > 2 * M and mot != 'Lema 6':
            print(f'AVISO {v}: n > 2m, {r} en la clase relajada y motivo {mot}', flush=True)
        if mot:
            fuera.append((v, mot))
            print(f'z3 {v}: {r} en la clase relajada; {mot} ({time.time() - t0:.0f} s)', flush=True)
            continue
        r_eje, dat = cpb.partido(*v, tope_s=TOPE)
        if r_eje == 'sat':
            try:
                cpb.controla_partido(v, dat)
            except Exception as e:
                fallas.append((v, 'eje', repr(e)))
                print(f'FALLA DE CONTROL {v}: {e!r}', flush=True)
                continue
            m1, q1, q2, f1, f2 = dat
            out.write(','.join(map(str, v)) + f';eje:{m1},{q1},{q2};'
                      + ';'.join(''.join(map(str, x)) for x in f1 + f2) + '\n')
            out.flush()
            con_eje += 1
            print(f'z3 {v}: {r} en la clase relajada; eje partido controlado, m1 = {m1}, '
                  f'q1 = {q1}, q2 = {q2} ({time.time() - t0:.0f} s)', flush=True)
            continue
        huecos.append((v, r, r_eje))
        print(f'HUECO {v}: {r} en la clase relajada, {r_eje} con eje partido, sin lema '
              f'({time.time() - t0:.0f} s)', flush=True)
    out.close()
    print(f'resto m={M}: {len(faltan)} vectores; {con_z3} con cuadrícula relajada; {con_eje} con eje '
          f'partido; {len(fuera)} con lema; {len(huecos)} huecos; {len(fallas)} fallas de control '
          f'({time.time() - t0:.0f} s)', flush=True)
    for v, mot in fuera:
        print('  lema', v, mot, flush=True)
    for x in huecos:
        print('  hueco', *x, flush=True)


if __name__ == '__main__':
    M, ENTRADA, SALIDA = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    main()
