# Recorridos de la construcción propia del Teorema P+.
#
# Uso:
#   python3 recorrido.py todo N MMIN MMAX [opciones]
#   python3 recorrido.py azar CANT NMIN NMAX MMIN MMAX SEMILLA [opciones]
#   python3 recorrido.py sesgado CANT NMIN NMAX MMIN MMAX SEMILLA [opciones]
# Opciones:
#   --sin-cota        no exige k + h <= n - 1 en los puntos
#   --xmax            cada punto lleva el mayor x posible (como la §10 de la nota)
#   --variantes K     además de la corrida canónica, K corridas con elecciones al azar
#   --todas           toda forma de armar las parejas (n <= 8)
#   --parte I/K       procesa solo los perfiles de índice I módulo K
#   --cruce K         cada K perfiles cruza con lib_seg (revisión de SEGMENTOS)
#   --tope S          segundos máximos (signal.alarm)
#   --log ARCHIVO     prefijo de los registros
import json
import os
import random
import signal
import sys
import time
from collections import Counter
from itertools import combinations_with_replacement

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from lib_pmas import (Falla, construir, construir_y_verificar, rejilla, conteos, verifica,  # noqa
                      todas_las_parejas, multiconjunto, multiconjunto_M)

sys.path.insert(0, os.path.join(AQUI, '..', 'revision_segmentos'))
import lib_seg  # noqa: E402  (constructor y verificador de la revisión de SEGMENTOS)


def tipos_punto(n, m, cota=True, xmax=False):
    out = []
    for k in range(m // 2 + 1):
        for h in range(m + 1):
            if cota and k + h > n - 1:
                continue
            for v in range(m // 2 + 1):
                r = m - h - 2 * k - 2 * v
                if r < 0:
                    continue
                for x in ([r // 3] if xmax else range(r // 3 + 1)):
                    out.append((k, h, v, x))
    return out


def perfiles(n, m, cota=True, xmax=False):
    T = tipos_punto(n, m, cota, xmax)
    for comb in combinations_with_replacement(T, n):
        if sum(q[0] for q in comb) % 2 or sum(q[1] for q in comb) % 2:
            continue
        if sum(q[1] for q in comb) + sum(q[2] for q in comb) == 0:
            continue
        yield list(comb)


def cruce_lib_seg(sol, d):
    """Cruza con el constructor y el verificador de revision_segmentos/lib_seg.py."""
    d2 = lib_seg.construye(sol)
    if d2 != d:
        raise Falla('lib_seg.construye difiere')
    f, usa = lib_seg.verifica(sol['n'], sol['m'], d2, unidades_q=set())
    if f or usa:
        raise Falla('lib_seg.verifica', f[:3])
    H, C, V, V3 = lib_seg.conteos(sol)
    if lib_seg.multiconjunto(d2) != lib_seg.multiconjunto_M(H, C, V, V3):
        raise Falla('lib_seg multiconjunto')


def una(n, m, pts, kw, cruce):
    sol, d, ev = construir_y_verificar(n, m, pts, **kw)
    if cruce:
        cruce_lib_seg(sol, d)
    return sol, d, ev


def main():
    args = sys.argv[1:]
    modo = args[0]
    opts = {'--sin-cota': False, '--xmax': False, '--todas': False}
    val = {'--variantes': '0', '--parte': '0/1', '--cruce': '0', '--tope': '0', '--log': None}
    pos = []
    i = 1
    while i < len(args):
        a = args[i]
        if a in opts:
            opts[a] = True
        elif a in val:
            val[a] = args[i + 1]
            i += 1
        else:
            pos.append(a)
        i += 1
    if int(val['--tope']):
        signal.alarm(int(val['--tope']))
    variantes = int(val['--variantes'])
    parte, partes = map(int, val['--parte'].split('/'))
    cruce_cada = int(val['--cruce'])
    log = val['--log'] or os.path.join(AQUI, 'recorrido_%s' % modo)
    ffallas = open(log + '_fallas.jsonl', 'w')
    ev_tot = Counter()
    casos = Counter()
    corridas = 0
    fallas = 0
    t0 = time.time()
    rng = random.Random(12345 + parte)

    def corre(n, m, pts, idx):
        nonlocal corridas, fallas
        cr = cruce_cada > 0 and idx % cruce_cada == 0
        configs = [dict()]
        for r in range(variantes):
            configs.append(dict(rng=random.Random(rng.random()), parejas='azar', eleccion='azar',
                                empates='azar', opcion_primero=rng.choice((0, 1))))
        if opts['--todas']:
            for pd in todas_las_parejas(pts):
                configs.append(dict(parejas_dadas=pd))
                configs.append(dict(parejas_dadas=pd, rng=random.Random(rng.random()),
                                    eleccion='azar', empates='azar', opcion_primero=1))
        for kw in configs:
            corridas += 1
            try:
                sol, d, ev = una(n, m, pts, kw, cr)
                ev_tot.update(ev)
            except Exception as e:  # una afirmación falsa o un error cuenta como falla
                fallas += 1
                rec = dict(n=n, m=m, puntos=pts, error=repr(e)[:400],
                           kw={k: v for k, v in kw.items() if k in ('parejas', 'eleccion', 'empates',
                                                                      'opcion_primero', 'parejas_dadas')})
                ffallas.write(json.dumps(rec) + '\n')
                ffallas.flush()

    if modo == 'todo':
        n, mmin, mmax = int(pos[0]), int(pos[1]), int(pos[2])
        for m in range(mmin, mmax + 1):
            c0 = 0
            for idx, pts in enumerate(perfiles(n, m, cota=not opts['--sin-cota'], xmax=opts['--xmax'])):
                if idx % partes != parte:
                    continue
                c0 += 1
                corre(n, m, pts, idx)
            casos[(n, m)] = c0
            print('n %d m %d perfiles %d corridas %d fallas %d t %.0f s' % (n, m, c0, corridas, fallas,
                                                                             time.time() - t0), flush=True)
    elif modo in ('azar', 'sesgado'):
        # sesgado: el 85 % de los puntos tiene h = v = 0; así hay pocos pares
        # flexibles y aparecen pares G sin aceptante.
        cant, nmin, nmax, mmin, mmax, sem = map(int, pos[:6])
        r2 = random.Random(sem * 1000 + parte)
        for idx in range(cant):
            while True:
                n = r2.choice([x for x in range(nmin, nmax + 1) if x % 2 == 0])
                m = r2.randint(mmin, mmax)
                pts = []
                for _ in range(n):
                    while True:
                        k = r2.randint(0, m // 2)
                        if modo == 'sesgado' and r2.random() < 0.85:
                            h = v = 0
                        else:
                            h = r2.randint(0, m)
                            v = r2.randint(0, m // 2)
                        if not opts['--sin-cota'] and k + h > n - 1:
                            continue
                        rr = m - h - 2 * k - 2 * v
                        if rr < 0:
                            continue
                        x = rr // 3
                        if r2.random() < 0.4:
                            x = r2.randint(0, rr // 3)
                        pts.append((k, h, v, x))
                        break
                if sum(q[0] for q in pts) % 2:
                    continue
                if sum(q[1] for q in pts) % 2:
                    continue
                if sum(q[1] + q[2] for q in pts) == 0:
                    continue
                break
            casos[(n, m)] += 1
            corre(n, m, pts, idx)
            if (idx + 1) % 2000 == 0:
                print('azar %d corridas %d fallas %d t %.0f s' % (idx + 1, corridas, fallas, time.time() - t0),
                      flush=True)
    print('TOTAL perfiles %d corridas %d fallas %d t %.0f s' % (sum(casos.values()), corridas, fallas,
                                                               time.time() - t0))
    print('EVENTOS', json.dumps(dict(sorted(ev_tot.items()))))
    if modo in ('azar', 'sesgado'):
        ns = Counter()
        for (n, m), c in casos.items():
            ns[n] += c
        print('POR_N', json.dumps(dict(sorted(ns.items()))))
        print('M_RANGO', min(m for _, m in casos), max(m for _, m in casos))


if __name__ == '__main__':
    main()
