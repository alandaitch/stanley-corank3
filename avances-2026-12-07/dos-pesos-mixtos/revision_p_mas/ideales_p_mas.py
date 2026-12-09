# Control de punta a punta del corolario del Teorema P+.
# Arma espacios lineales al azar con |Q| par. Sus rectas mixtas de tres o más
# puntos son cuadrados y rectas (1,3), (2,1) y (1,2), con H + V >= 1. Puede haber
# rectas puras en Q o en T. Lee (k, h, v, x) de cada punto de Q, aplica la
# construcción propia y arma el ideal 3D completo con el verificador de
# revision_cuadrados/lib.py (otra revisión). Mira grado, cierre por divisores,
# pureza y serie exacta por incidencias.
# Control negativo: con una celda no nula pasada a cero, el control 3D debe fallar.
# Uso: python3 ideales_p_mas.py SEG NESP SEMILLA
import os
import random
import signal
import sys
import time
from collections import Counter
from itertools import combinations

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.join(AQUI, '..', 'revision_cuadrados'))
from lib_pmas import construir_y_verificar, Z, A, A2, W, WA, dibuja  # noqa: E402
import lib as libc  # noqa: E402

A_TUPLA = {Z: (0, 0), A: (0, 1), A2: (0, 2), W: (1, 0), WA: (1, 1)}
PESOS = [(1, 1), (2, 1), (3, 2), (7, 2)]
tot = Counter()


def espacio_al_azar(n, m, rng, puros):
    Q, T = list(range(n)), list(range(n, n + m))
    cand = [frozenset(a + b) for a in combinations(Q, 2) for b in combinations(T, 2)]
    cand += [frozenset((q,) + b) for q in Q for b in combinations(T, 3)]
    cand += [frozenset(a + (t,)) for a in combinations(Q, 2) for t in T]
    cand += [frozenset((q,) + b) for q in Q for b in combinations(T, 2)]
    if puros:
        cand += [frozenset(b) for b in combinations(T, 3)]
        cand += [frozenset(b) for b in combinations(Q, 3)]
    pesos = {(2, 2): rng.random(), (1, 3): rng.random(), (2, 1): rng.random() * 3,
             (1, 2): rng.random() * 3}

    def tipo(L):
        r = sum(1 for x in L if x < n)
        return (r, len(L) - r)

    clave = {L: rng.random() * pesos.get(tipo(L), 1.0) for L in cand}
    cand.sort(key=lambda L: clave[L])
    cand = cand[:rng.randint(4, len(cand))]
    usados, big = set(), []
    for L in cand:
        prs = set(combinations(sorted(L), 2))
        if prs & usados:
            continue
        usados |= prs
        big.append(L)
    return big


def prueba_3d(n, m, rectas, d, cuenta=True):
    Qp, Tp = list(range(n)), list(range(n, n + m))
    hQ = libc.unit_hvector(Qp, rectas)
    hT = libc.unit_hvector(Tp, rectas)
    cT = sum(1 for i in range(m) if d[n - 1][i] == A2)
    GQ = libc.unit_ideal(n - 3, hQ) if hQ else set()
    GT = libc.unit_ideal(m - 3, hT, must_out=[(0, m - 3 - 3 * b, 3 * b) for b in range(cT)]) if hT else set()
    if GQ in (None, 'unknown') or GT in (None, 'unknown'):
        return 'sin ideal unitario', None
    assert libc.check_unit(GQ, n - 3, hQ) and libc.check_unit(GT, m - 3, hT)
    dt = [[A_TUPLA[x] for x in col] for col in d]
    for (w, a) in PESOS:
        wts = [w] * n + [a] * m
        M = sum(wts)
        exp = libc.expected_third_diff(wts, rectas)
        try:
            S = libc.build_ideal(n, m, w, a, dt, GQ, GT)
        except ValueError as e:
            return 'FALLA', ((w, a), str(e))
        ok, info = libc.verify_ideal(S, M, exp)
        if not ok:
            return 'FALLA', ((w, a), info)
        if cuenta:
            tot['ideales'] += 1
            tot['monomios'] += len(S)
    return 'ok', None


def main():
    SEG, NESP, SEMILLA = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    signal.alarm(SEG)
    t0 = time.time()
    rng = random.Random(SEMILLA)
    hechos = intentos = 0
    vistos = set()
    while hechos < NESP and intentos < 50000 and time.time() - t0 < SEG - 120:
        intentos += 1
        n = (2, 4, 6, 8)[hechos % 4]
        m = rng.randint(4, 10 if n <= 6 else 9)
        puros = rng.random() < 0.5
        big = espacio_al_azar(n, m, rng, puros)
        try:
            rectas = libc.all_lines(n + m, big)
            cnt, mono = libc.classify(n, m, big)
        except ValueError:
            continue
        H, C, V, V3 = cnt['H'], cnt['C'], cnt['V'], cnt['V3']
        if C < 1 or V3 < 1 or H + V < 1:
            continue
        pq = {q: [0, 0, 0, 0] for q in range(n)}
        for L in big:
            r = [x for x in L if x < n]
            s = len(L) - len(r)
            idx = {(2, 2): 0, (2, 1): 1, (1, 2): 2, (1, 3): 3}.get((len(r), s))
            if idx is None:
                continue
            for q in r:
                pq[q][idx] += 1
        pts = [tuple(pq[q]) for q in range(n)]
        assert sum(q[0] for q in pts) == 2 * C and sum(q[1] for q in pts) == 2 * H
        assert sum(q[2] for q in pts) == V and sum(q[3] for q in pts) == V3
        assert all(q[1] + 2 * q[0] + 2 * q[2] + 3 * q[3] <= m for q in pts)
        clave = (n, m, tuple(sorted(pts)))
        if clave in vistos:
            continue
        vistos.add(clave)
        hechos += 1
        for modo in ('orden', 'azar'):
            kw = dict(parejas=modo, eleccion='primero' if modo == 'orden' else 'azar',
                      empates='estable' if modo == 'orden' else 'azar', rng=random.Random(rng.random()))
            sol, d, ev = construir_y_verificar(n, m, pts, **kw)
            estado, info = prueba_3d(n, m, rectas, d)
            tot['grillas_' + estado] += 1
            tipos = sorted(k[5:] for k, v in ev.items() if k.startswith('tipo_') for _ in range(v))
            mov = {k: v for k, v in ev.items() if k in ('M1', 'G_T1', 'G_T2', 'G_T3', 'G_T4', 'G_TC', 'doble_falla',
                                                          'colgante_soltado') or k.startswith('F_')}
            print('espacio %d n=%d m=%d modo %s H=%d C=%d V=%d V3=%d puras=%d tipos %s %s: %s' % (
                hechos, n, m, modo, H, C, V, V3, sum(mono.values()), tipos, mov, estado),
                info if estado != 'ok' else '')
            if estado != 'ok':
                print(dibuja(d))
            if modo == 'orden':
                celdas = [(j, i) for j in range(n) for i in range(m) if d[j][i] != Z]
                j, i = rng.choice(celdas)
                d2 = [list(col) for col in d]
                d2[j][i] = Z
                est2, info2 = prueba_3d(n, m, rectas, d2, cuenta=False)
                tot['control_negativo_' + ('rechazado' if est2 == 'FALLA' else 'aceptado_' + est2)] += 1
            sys.stdout.flush()
    print('intentos', intentos, 'espacios', hechos)
    print('TOTAL', dict(tot), '%.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
