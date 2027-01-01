# Punto 6 de la revisión: ideales 3D completos con cuadrículas de DS″.
#  1. (5,11,0,10,0,5) sobre el espacio de SEGMENTOS §10 (antes §9).
#  2. (9,11,0,22,0,1) sobre el espacio de SEGMENTOS §7.
#  3. Espacios mixtos al azar con Q no uniforme y con un punto bueno: DS″ con al menos
#     una banda fuera del par p-1; G_Q^0 armado con el Lema F (F ∪ (G' + e_z)).
#  4. Control negativo: un G_Q^0 con la serie de Q sin una unidad pedida. Se espera falla.
# G_T^0 sale de una búsqueda propia y evita (0, m-3-3b, 3b) para b < c' (Lema 3).
# Control: multiconjunto, cierre por divisores, pureza en grado M - 3, serie por incidencias.
# Uso: python3 ideales3d.py SEG NAZAR SEMILLA
import sys, signal, time, random, json
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
NAZAR = int(sys.argv[2]) if len(sys.argv) > 2 else 8
SEM = int(sys.argv[3]) if len(sys.argv) > 3 else 3
signal.alarm(SEG + 120)
t0 = time.time()
PESOS = [(1, 1), (2, 1), (3, 2), (3, 1), (4, 1), (7, 2), (5, 1), (9, 2), (10, 3)]
tot = Counter()


def G_T_para(m, rectas, Tp, d, n):
    hT = h_formula(m, tamanos_largos(Tp, rectas))
    filas2a = [i for i in range(m) if d[n - 1][i] == A2]
    cprima = len(filas2a)
    assert filas2a == [3 * b for b in range(cprima)]
    fuera = [(0, m - 3 - 3 * b, 3 * b) for b in range(cprima)]
    # cambio de coordenadas: el ideal de T se apoya en x = 0
    GT = busca_ideal(m - 3, hT, must_out=fuera, tiempo=300)
    assert isinstance(GT, set), ('G_T^0', GT)
    ok, info = verifica_ideal_unitario(GT, m - 3, hT)
    assert ok, info
    return GT, cprima


def G_Q_lema_F(n, rectas, Qp):
    """G_Q^0 = F ∪ (G' + e_z) con un punto bueno e (Lema F)."""
    buenos = puntos_buenos(Qp, rectas)
    assert buenos, 'sin punto bueno'
    e = buenos[0]
    resto = [x for x in Qp if x != e]
    hQ = h_formula(n, tamanos_largos(Qp, rectas))
    if rango(resto, recta_de(restringe(rectas, resto))) < 3:
        GQ = set(cara(n))
    else:
        hR = h_formula(n - 1, tamanos_largos(resto, rectas))
        Gp = busca_ideal(n - 4, hR, tiempo=300)
        assert isinstance(Gp, set)
        GQ = set(cara(n)) | {(x, y, z + 1) for (x, y, z) in Gp}
    ok, info = verifica_ideal_unitario(GQ, n - 3, hQ)
    assert ok, info
    return GQ, e


def prueba(nombre, n, m, rectas, d, U, GQ, GT, vector, pesos=PESOS, espera_ok=True):
    H, C, V, V3 = vector
    assert multiconjunto(d) == multiconjunto_M(H, C, V, V3)
    f, us = verifica(n, m, d, U)
    assert not f, f
    assert all(unidad(n, j) in GQ for j in U) or not espera_ok
    res = []
    for (w, a) in pesos:
        pesos_pt = [w] * n + [a] * m
        M = n * w + m * a
        hesp = h_expansion(pesos_pt, rectas)
        S = arma_ideal(n, m, w, a, d, GQ, GT)
        ok, info = verifica_ideal_3d(S, M, hesp)
        res.append((w, a, ok, info if not ok else len(S)))
        if ok and espera_ok:
            tot['ideales'] += 1
            tot['monomios'] += len(S)
        elif espera_ok:
            tot['fallas'] += 1
        else:
            tot['control_ideales'] += 1
        print('   %s (w,a)=(%d,%d): %s %s' % (nombre, w, a, 'ok' if ok else 'FALLA', info))
        sys.stdout.flush()
    return res


def chequea_espacio(n, m, rectas, vector):
    assert es_espacio_lineal(n + m, rectas)
    tm = tipos_mixtos(n, rectas)
    H, C, V, V3 = vector
    esperado = Counter({k: v for k, v in {(2, 1): H, (2, 2): C, (1, 2): V, (1, 3): V3}.items() if v})
    assert tm == esperado, (tm, esperado)
    Qp, Tp = list(range(n)), list(range(n, n + m))
    return Qp, Tp


# ---------------------------------------------------------------------------
print('1. (5,11,0,10,0,5): espacio de SEGMENTOS §10')
n, m, rectas = espacio_5_11()
vec = (0, 10, 0, 5)
Qp, Tp = chequea_espacio(n, m, rectas, vec)
print('   espacio lineal: sí; tipos mixtos:', dict(tipos_mixtos(n, rectas)))
print('   rectas largas de Q:', tamanos_largos(Qp, rectas), ' de T:', tamanos_largos(Tp, rectas),
      ' puntos buenos de Q:', len(puntos_buenos(Qp, rectas)))
r = resuelve(n, m, *vec)
sol, val, U = r
d, f, U, us = comprueba(sol, val, U, vec)
print('   cuadrícula de DS″ (U = %s):' % sorted(U))
print('   ' + dibuja(d).replace('\n', '\n   '))
GQ, e = G_Q_lema_F(n, rectas, Qp)
print('   G_Q^0 por el Lema F con e =', e, '; es el símplice completo:', GQ == set(monomios(n - 3)))
GT, cp = G_T_para(m, rectas, Tp, d, n)
print('   G_T^0: c\' =', cp, '; evita', [(0, m - 3 - 3 * b, 3 * b) for b in range(cp)])
prueba('5_11', n, m, rectas, d, U, GQ, GT, vec)
# también el patrón de la nota
d_nota = lee("""
2A 2A 2A 2A 2A
 A  A  A  A  A
 0  0  0  0  0
WA  A WA  A  A
 W  0  W  0  0
WA  A WA  A  A
 W  0  W  0  0
WA  A WA  A  A
 W  0  W  0  0
WA WA WA WA  A
 W  W  W  W  0
""")
if d_nota != d:
    GTn, cpn = G_T_para(m, rectas, Tp, d_nota, n)
    prueba('5_11 nota', n, m, rectas, d_nota, {0, 1, 2}, GQ, GTn, vec)
else:
    print('   el patrón de la nota coincide con la cuadrícula hallada')

# ---------------------------------------------------------------------------
print('2. (9,11,0,22,0,1): espacio de SEGMENTOS §7')
n, m, rectas = espacio_9_11()
vec = (0, 22, 0, 1)
Qp, Tp = chequea_espacio(n, m, rectas, vec)
print('   espacio lineal: sí; tipos mixtos:', dict(tipos_mixtos(n, rectas)))
print('   rectas largas de Q:', tamanos_largos(Qp, rectas), ' de T:', tamanos_largos(Tp, rectas))
r = resuelve(n, m, *vec, tiempo_ms=600000)
sol, val, U = r
d, f, U, us = comprueba(sol, val, U, vec)
print('   cuadrícula de DS″ (U = %s, bandas %s):' % (sorted(U), {k: modo(sol, k) for k in range(n // 2) if sol['b'][k]}))
print('   ' + dibuja(d).replace('\n', '\n   '))
GQ, e = G_Q_lema_F(n, rectas, Qp)
print('   G_Q^0 por el Lema F; es el símplice completo:', GQ == set(monomios(n - 3)))
GT, cp = G_T_para(m, rectas, Tp, d, n)
print('   G_T^0: c\' =', cp)
prueba('9_11', n, m, rectas, d, U, GQ, GT, vec)

# ---------------------------------------------------------------------------
print('3. Espacios mixtos al azar con Q no uniforme y un punto bueno; DS″ con banda')
rng = random.Random(SEM)


def espacio_mixto(n, m, rng):
    Q = list(range(n))
    T = list(range(n, n + m))
    usados = set()
    grandes = []

    def intenta(L):
        L = sorted(L)
        prs = list(itertools.combinations(L, 2))
        if any(p in usados for p in prs):
            return False
        usados.update(prs)
        grandes.append(L)
        return True
    # una o dos rectas largas de Q (deja puntos buenos)
    for _ in range(rng.randint(1, 2)):
        intenta(rng.sample(Q, rng.choice([3, 3, 4])))
    for _ in range(rng.randint(3, 4 * n)):
        tipo = rng.choice(['C', 'C', 'C', 'X', 'X', 'H', 'V', 'T'])
        if tipo == 'C':
            intenta(rng.sample(Q, 2) + rng.sample(T, 2))
        elif tipo == 'X':
            intenta(rng.sample(Q, 1) + rng.sample(T, 3))
        elif tipo == 'H':
            intenta(rng.sample(Q, 2) + rng.sample(T, 1))
        elif tipo == 'V':
            intenta(rng.sample(Q, 1) + rng.sample(T, 2))
        else:
            intenta(rng.sample(T, 3))
    return grandes


import itertools
hechos = 0
intentos = 0
while hechos < NAZAR and intentos < 3000 and time.time() - t0 < SEG * 0.6:
    intentos += 1
    n = rng.choice([5, 5, 7, 7, 6, 8])
    m = rng.choice([5, 6, 7, 8])
    grandes = espacio_mixto(n, m, rng)
    rectas = completa(n + m, grandes)
    tm = tipos_mixtos(n, rectas)
    if not set(tm) <= {(2, 2), (1, 3), (2, 1), (1, 2)}:
        continue
    H, C, V, V3 = tm[(2, 1)], tm[(2, 2)], tm[(1, 2)], tm[(1, 3)]
    if C < 1 or V3 < 1:
        continue
    Qp, Tp = list(range(n)), list(range(n, n + m))
    if not tamanos_largos(Qp, rectas) or not puntos_buenos(Qp, rectas):
        continue
    p = n // 2
    if p < 2:
        continue

    def ex(var, p=p):
        return [z3.Sum([var['b'][k] for k in range(p - 1)]) >= 1]
    r = resuelve(n, m, H, C, V, V3, tiempo_ms=20000, extra=ex, semilla=rng.randint(0, 999))
    if isinstance(r, str):
        continue
    sol, val, U = r
    d, f, U, us = comprueba(sol, val, U, (H, C, V, V3))
    assert not f
    GQ, e = G_Q_lema_F(n, rectas, Qp)
    GT, cp = G_T_para(m, rectas, Tp, d, n)
    hechos += 1
    print('  espacio %d: (n,m,H,C,V,V3) = %s; rectas largas de Q %s; e = %d; U = %s; bandas %s'
          % (hechos, (n, m, H, C, V, V3), tamanos_largos(Qp, rectas), e, sorted(U),
             {k: modo(sol, k) for k in range(p) if sol['b'][k]}))
    print('   ' + dibuja(d).replace('\n', '\n   '))
    prueba('azar%d' % hechos, n, m, rectas, d, U, GQ, GT, (H, C, V, V3),
           pesos=[(1, 1), (2, 1), (3, 2), (4, 1), (7, 2)])
    # 4. control negativo: G_Q^0 con la serie de Q y sin una unidad pedida
    hQ = h_formula(n, tamanos_largos(Qp, rectas))
    for j in sorted(U):
        GQm = busca_ideal(n - 3, hQ, must_out=[unidad(n, j)], tiempo=120)
        if isinstance(GQm, set):
            res = prueba('azar%d sin la unidad %d' % (hechos, j), n, m, rectas, d, U, GQm, GT, (H, C, V, V3),
                         pesos=[(2, 1), (7, 2)], espera_ok=False)
            tot['control_negativo'] += 1
            tot['control_negativo_falla_detectada'] += int(all(not x[2] for x in res))
            break
print('intentos', intentos, 'espacios al azar probados', hechos)
print('TOTAL', dict(tot), '%.0fs' % (time.time() - t0))
