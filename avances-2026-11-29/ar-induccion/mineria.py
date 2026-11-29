# Tarea 1: mineria de arreglos hallados (4 a 7 puntos).
import os, json, re, ast, itertools, collections
from base import *

FANO = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
K4 = [(0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5)]
ESP = {"Fano w=1": (7, FANO), "no-Fano w=1": (7, FANO[:6]), "cuadrilatero w=1": (6, K4)}

casos = []
for fn in ['catalogo.jsonl', 'especiales.jsonl', 'fijo.jsonl', 'fano.jsonl']:
    for ln in open(os.path.join(REAL, fn)):
        d = json.loads(ln)
        if d.get('arreglo') is None: continue
        nom = d['nombre']
        if nom.startswith('cat'):
            m = int(re.match(r'cat(\d+)_', nom).group(1))
            lines = ast.literal_eval(nom[nom.index('['):])
        elif nom in ESP:
            m, lines = ESP[nom]
        else:
            continue
        if m > 7: continue
        apex = [(x, y, 0) for x, y, _ in d['arreglo']]
        wA = [a for _, _, a in d['arreglo']]
        casos.append((fn + ':' + nom, m, lines, [1] * m, apex, wA, d['h']))

freq_dir = collections.Counter(); freq_nsup = collections.Counter()
tab = collections.Counter()
detalle = []
for nom, m, lines, w, apex, wA, h in casos:
    assert H_A(apex, wA) == h == H_N(m, lines, w), nom
    k = len(apex)
    # (b) correspondencia
    fiel = (k == m and sorted(wA) == sorted(w))
    # (c) pares superpuestos
    sup = []
    for i, j in itertools.combinations(range(k), 2):
        if not gp(apex[i], apex[j]):
            d = [apex[j][t] - apex[i][t] for t in range(3)]
            if apex[i] == apex[j]: lab = 'igual'
            else:
                # dos componentes iguales; la distinta da la direccion e_k
                kk = [t for t in range(3) if d.count(d[t]) == 1][0]
                lab = 'e%d' % (kk + 1)
            sup.append(lab); freq_dir[lab] += 1
    freq_nsup[len(sup)] += 1
    # (a) desarme
    des = []
    for i in range(k):
        rest = [apex[j] for j in range(k) if j != i]; wr = [wA[j] for j in range(k) if j != i]
        if not all(gp(apex[i], c) for c in rest): continue
        H0 = H_A(rest, wr)
        if H0 is None: continue
        ms = crossing_masses(rest, wr, apex[i])
        for e in range(m):
            if w[e] != wA[i]: continue
            m2, l2, w2 = delete(m, lines, w, e)
            if H_N(m2, l2, w2) == H0 and classes(m, lines, w, e) == ms:
                des.append((i, e)); break
    tab[(fiel, bool(des))] += 1
    detalle.append((nom, k, fiel, len(sup), sup, des))

print("casos:", len(casos))
print("(fiel, se desarma por una recta) ->", dict(tab))
print("cantidad de pares superpuestos ->", dict(sorted(freq_nsup.items())))
print("direcciones de superposicion ->", dict(freq_dir))
for x in detalle:
    if any(s in x[0] for s in ['Fano', 'cuadri']) or not x[5]:
        print(x)
