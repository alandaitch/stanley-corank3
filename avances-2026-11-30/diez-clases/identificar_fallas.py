# Identifica en el catálogo algunas geometrías construidas desde AG(2,3) y PG(2,3).
# Usa la forma canónica de NC/generar.cpp (modo "canon"); el catálogo es la salida de ese programa.
# Construcciones:
#  - AG(2,3) más un punto impropio (el punto 9 extiende las tres rectas de una clase paralela);
#  - esa geometría menos una o dos rectas de 3 puntos;
#  - AG(2,3) más un punto que extiende dos rectas paralelas;
#  - PG(2,3) menos tres puntos colineales y menos un triángulo.
# Uso (en un directorio con generar y catalogo_10.txt): python3 identificar_fallas.py
import itertools, subprocess

cat = {}
idx = -1
for l in open('catalogo_10.txt'):
    t = list(map(int, l.split()))
    if t[1] == 1 and t[2] == 1023:
        continue
    idx += 1
    cat[tuple(t[2:])] = idx


def canon(lines):
    masks = [sum(1 << p for p in L) for L in lines if len(L) >= 3]
    inp = '10 %d %s\n' % (len(masks), ' '.join(map(str, masks)))
    out = subprocess.run(['./generar', 'canon'], input=inp, capture_output=True, text=True).stdout.split()
    k = int(out[2])
    return tuple(map(int, out[3:3 + k]))


pts = [(x, y) for x in range(3) for y in range(3)]
lab = {p: 3 * p[0] + p[1] for p in pts}
clases = []
for dx, dy in [(0, 1), (1, 0), (1, 1), (1, 2)]:
    cl = set()
    for p in pts:
        cl.add(frozenset(lab[((p[0] + k * dx) % 3, (p[1] + k * dy) % 3)] for k in range(3)))
    clases.append(sorted(cl, key=sorted))
base4 = [set(L) | {9} for L in clases[0]]
otras = [set(L) for cl in clases[1:] for L in cl]
print('AG(2,3) más un punto impropio -> geometría', cat.get(canon(base4 + otras)))
for r in (1, 2):
    res = {}
    for quitar in itertools.combinations(range(len(otras)), r):
        g = base4 + [otras[i] for i in range(len(otras)) if i not in quitar]
        clave = cat.get(canon(g))
        par = ''
        if r == 2:
            a, b = (otras[i] for i in quitar)
            par = 'paralelas' if not (a & b) else 'secantes'
        res.setdefault((clave, par), 0)
        res[(clave, par)] += 1
    for (clave, par), n in sorted(res.items(), key=lambda x: str(x)):
        print('  menos %d recta(s) de 3 %s -> geometría %s (%d maneras)' % (r, par, clave, n))
g = [set(clases[0][0]) | {9}, set(clases[0][1]) | {9}, set(clases[0][2])] + otras
print('AG(2,3) más un punto en dos rectas paralelas -> geometría', cat.get(canon(g)))
P = []
for i in range(3):
    for j in range(3):
        for k in range(3):
            v = (i, j, k)
            if v != (0, 0, 0) and next(x for x in v if x) == 1:
                P.append(v)
L13 = [frozenset(t for t, p in enumerate(P) if sum(a * b for a, b in zip(u, p)) % 3 == 0) for u in P]


def restr(quitar):
    keep = [t for t in range(13) if t not in quitar]
    m = {t: i for i, t in enumerate(keep)}
    return [set(m[t] for t in L if t in m) for L in L13]


col = sorted(L13[0])[:3]
tri = next(c for c in itertools.combinations(range(13), 3) if not any(set(c) <= L for L in L13))
print('PG(2,3) menos tres puntos colineales -> geometría', cat.get(canon(restr(col))))
print('PG(2,3) menos un triángulo -> geometría', cat.get(canon(restr(tri))))
