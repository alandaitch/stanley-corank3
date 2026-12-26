# Control de punta a punta del corolario del Teorema P.
# Arma espacios lineales al azar con |Q| par. Sus rectas mixtas de tres o más puntos
# son solo cuadrados y rectas (1,3). Puede haber rectas puras en Q o en T.
# Lee k_q y x_q del espacio, aplica la construcción y arma el ideal 3D completo.
# Verifica grado, cierre, pureza y serie con el verificador de revision_cuadrados/.
# Control negativo: con una celda alterada, el control 3D debe fallar.
# Uso: python3 ideales_p.py SEG NESP SEMILLA
import sys, os, signal, time, random
from collections import Counter
from itertools import combinations
AQUI = os.path.dirname(os.path.abspath(__file__))
SEGM = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(1, SEGM)
sys.path.insert(2, os.path.join(os.path.dirname(SEGM), 'revision_cuadrados'))
from lib_seg import Z, A, A2, W, WA, completa, tipos_mixtos, dibuja
from construccion import construye_caso, verifica_sol
import lib as libc

SEG, NESP, SEMILLA = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
signal.alarm(SEG)
t0 = time.time()
A_TUPLA = {Z: (0, 0), A: (0, 1), A2: (0, 2), W: (1, 0), WA: (1, 1)}
PESOS = [(1, 1), (2, 1), (3, 2), (7, 2)]
tot = Counter()


def espacio_al_azar(n, m, rng, puros):
    Q, T = list(range(n)), list(range(n, n + m))
    cand = [frozenset(a + b) for a in combinations(Q, 2) for b in combinations(T, 2)]
    cand += [frozenset((q,) + b) for q in Q for b in combinations(T, 3)]
    if puros:
        cand += [frozenset(b) for b in combinations(T, 3)]
        cand += [frozenset(b) for b in combinations(Q, 3)]
    # Sesgo al azar: en algunos espacios las rectas (1,3) van primero.
    b = rng.random()
    clave = {L: rng.random() * (b if sum(1 for x in L if x < n) == 1 and len(L) == 4 else 1.0)
             for L in cand}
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
    infos = []
    for (w, a) in PESOS:
        wts = [w] * n + [a] * m
        M = sum(wts)
        exp = libc.expected_third_diff(wts, rectas)
        S = libc.build_ideal(n, m, w, a, dt, GQ, GT)
        ok, info = libc.verify_ideal(S, M, exp)
        if not ok:
            return 'FALLA', ((w, a), info)
        if cuenta:
            tot['ideales'] += 1
            tot['monomios'] += len(S)
        infos.append(info)
    return 'ok', infos


rng = random.Random(SEMILLA)
hechos = intentos = 0
vistos = set()
while hechos < NESP and intentos < 20000 and time.time() - t0 < SEG - 120:
    intentos += 1
    # Cada n par de 2 a 8 recibe la misma cantidad de espacios.
    n = (2, 4, 6, 8)[hechos % 4]
    m = rng.randint(5 if n == 2 else 4, 10 if n <= 6 else 9)
    puros = rng.random() < 0.5
    big = espacio_al_azar(n, m, rng, puros)
    try:
        rectas = completa(n + m, big)
    except ValueError:
        continue
    tm = tipos_mixtos(n, rectas)
    assert set(tm) <= {(2, 2), (1, 3)}
    C, V3 = tm[(2, 2)], tm[(1, 3)]
    if C < 1 or V3 < 1:
        continue
    ks = [0] * n
    xs = [0] * n
    for L in rectas:
        q = sorted(x for x in L if x < n)
        if len(L) == 4 and len(q) == 2:
            for x in q:
                ks[x] += 1
        if len(L) == 4 and len(q) == 1:
            xs[q[0]] += 1
    assert sum(ks) == 2 * C and sum(xs) == V3
    assert all(2 * ks[q] + 3 * xs[q] <= m and ks[q] <= n - 1 for q in range(n))
    clave = (n, m, tuple(sorted(ks)), V3)
    if clave in vistos:
        continue
    vistos.add(clave)
    hechos += 1
    npuros = sum(1 for L in big if all(x < n for x in L) or all(x >= n for x in L))
    for modo in ('orden', 'azar'):
        sol, disp, traza = construye_caso(n, m, ks, V3, modo, rng if modo == 'azar' else None)
        f, d = verifica_sol(sol, C, V3)
        assert not f, (clave, f)
        estado, info = prueba_3d(n, m, rectas, d)
        tot['grillas_' + estado] += 1
        print('espacio %d %s modo %s ks %s xs %s C=%d V3=%d puras=%d tipos %s traza %s: %s' % (
            hechos, (n, m), modo, ks, xs, C, V3, npuros, disp['tipos'], dict(traza), estado),
            info if estado != 'ok' else '')
        if estado != 'ok':
            print(dibuja(d))
        if modo == 'orden':
            # Control negativo: una celda no nula pasa a cero. El control 3D debe rechazarla.
            celdas = [(j, i) for j in range(n) for i in range(m) if d[j][i] != Z]
            j, i = rng.choice(celdas)
            d2 = [list(col) for col in d]
            d2[j][i] = Z
            try:
                est2, info2 = prueba_3d(n, m, rectas, d2, cuenta=False)
            except ValueError as ex:
                est2, info2 = 'FALLA', str(ex)
            tot['control_negativo_' + ('rechazado' if est2 == 'FALLA' else 'aceptado_' + est2)] += 1
        sys.stdout.flush()
print('intentos', intentos, 'espacios', hechos)
print('TOTAL', dict(tot), '%.0fs' % (time.time() - t0))
