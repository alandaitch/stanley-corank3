# Punto 1 de la revisión (BANDAS §1).
#  a) Fórmula h_i = C(i+2,2) - sum_l C(i + s_l - n + 2, 2) contra el conteo directo
#     (todos los subconjuntos, vector f del dual, paso a vector h) en espacios al azar.
#  b) Mecanismo de unidades en 3D: con una cuadrícula fija y un G_Q^0 cualquiera,
#     la esquina de una w en (j, m-1) es maximal de grado bajo si y solo si
#     d_{j+1,m-1} != 0 y (j, n-3-j, 0) no está en G_Q^0.
# Uso: python3 unidades_formula.py NESPACIOS NMAX SEMILLA
import sys, time, random
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *

NESP = int(sys.argv[1]) if len(sys.argv) > 1 else 600
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
SEM = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = random.Random(SEM)
t0 = time.time()

print('a) Fórmula de h contra conteo directo')
cnt = Counter()
por_n = Counter()
for it in range(NESP):
    n = rng.randint(4, NMAX)
    grandes = espacio_azar(n, rng)
    rectas = completa(n, grandes)
    assert es_espacio_lineal(n, rectas)
    pr = recta_de(rectas)
    if rango(range(n), pr) < 3:
        cnt['colineal'] += 1
        continue
    hd = h_dual_directo(range(n), rectas)
    hf = h_formula(n, tamanos_largos(range(n), rectas))
    por_n[n] += 1
    if hd == hf:
        cnt['coincide'] += 1
    else:
        cnt['difiere'] += 1
        print('  DIFIERE', n, grandes, hd, hf)
print('  espacios de rango 3:', sum(por_n.values()), 'por n:', dict(sorted(por_n.items())), dict(cnt))
sys.stdout.flush()

print('b) Mecanismo de unidades en el ideal 3D')


def ideal_azar(D, rng):
    """Ideal de orden puro de grado D al azar: unión de los divisores de monomios de grado D."""
    tops = [m for m in monomios(D) if sum(m) == D]
    k = rng.randint(1, len(tops))
    elegidos = rng.sample(tops, k)
    G = set()
    for (x, y, z) in elegidos:
        for a in range(x + 1):
            for b in range(y + 1):
                for c in range(z + 1):
                    G.add((a, b, c))
    return G


casos = Counter()
for it in range(400):
    n = rng.choice([4, 5, 6, 7])
    m = rng.choice([3, 4, 5, 6, 7])
    w, a = rng.choice([(1, 1), (2, 1), (3, 2), (4, 1), (7, 2)])
    # fila m-1 al azar con valores en {0, w}; el resto de la cuadrícula en 0
    d = [[Z] * m for _ in range(n)]
    for j in range(n - 1):
        if rng.random() < 0.5:
            d[j][m - 1] = W
    GQ = ideal_azar(n - 3, rng)
    S = arma_ideal(n, m, w, a, d, GQ, set())
    Wt, At = n * w, m * a
    for j in range(n - 2):
        if d[j][m - 1] != W:
            continue
        esq = ((j + 1) * w - 1, (n - 2 - j) * w - 1, At - 1)
        assert esq in S
        maximal = not ((esq[0] + 1, esq[1], esq[2]) in S or (esq[0], esq[1] + 1, esq[2]) in S
                       or (esq[0], esq[1], esq[2] + 1) in S)
        predicho = (d[j + 1][m - 1] != Z) and ((j, n - 3 - j, 0) not in GQ)
        casos[(maximal == predicho, 'derecha_w' if d[j + 1][m - 1] == W else 'derecha_0',
               'con_unidad' if (j, n - 3 - j, 0) in GQ else 'sin_unidad')] += 1
        # el sucesor en y nunca está
        assert (esq[0], esq[1] + 1, esq[2]) not in S
for k_, v_ in sorted(casos.items(), key=str):
    print('  ', k_, v_)
print('  todos coinciden:', all(k_[0] for k_ in casos))
print('FIN %.0fs' % (time.time() - t0))
