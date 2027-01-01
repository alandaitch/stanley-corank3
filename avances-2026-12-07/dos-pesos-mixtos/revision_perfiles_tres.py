"""Revisión de perfiles. 19 de diciembre de 2026. Codex (OpenAI).
Ningún humano revisó este texto.
Control independiente en Python 3. Usar python3 -B revision_perfiles_tres.py.
"""
from functools import lru_cache
from itertools import product
from collections import Counter

ZERO = (0,) * 8
PRIORITY = (3, 4, 0, 5, 6, 7)


def inventories(row):
    x, l, s, p, q, o, u, v = row
    return p + q + o, x + 2*l + p + u, x + 2*s + q + v


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def cost(row):
    sq = tuple(v*v for v in row)
    return (sum(sq),) + tuple(sq[i] for i in PRIORITY)


# Se genera el núcleo por barrido del paralelepípedo completo.
D = range(-2, 3)
E = range(-1, 2)
kern = {v for v in product(D, E, E, D, D, D, D, D)
        if v != ZERO and inventories(v) == (0, 0, 0)}
print('Diferencias del núcleo en la caja', len(kern))


def overlap(v):
    # Una suma conforme con superposición daría una mejora estricta.
    for u in kern:
        if all(min(0, j) <= i <= max(0, j) for i, j in zip(u, v)):
            if any(i != 0 and i != j for i, j in zip(u, v)):
                return True
    return False


good = {v for v in kern if not overlap(v)}
print('Diferencias que sobreviven al primer filtro', len(good))
print('Dos hechos del apartado 3')
for selected in ((-2, 2, 0, 0), (-2, 0, 2, 0)):
    print(sorted(v for v in good if (v[0], v[3], v[6], v[1]) == selected))

# El representante es la traslación de la fila lexicográficamente menor
# al cero. Cada conjunto de filas distintas se considera una sola vez.
positive = sorted(v for v in good if v > ZERO)
edges = []
for i, x in enumerate(positive):
    edges.append(sum(1 << j for j, y in enumerate(positive)
                     if i < j and sub(y, x) in good))
print('Vértices positivos y aristas', len(positive),
      sum(bin(e).count('1') for e in edges))


def rows_with_bounds(rhs, bound):
    # Enumerar filas no negativas con inventarios exactos. Nunca
    # restringir la amplitud en los reemplazos de un par.
    a, b, c = rhs
    for x in range(min(b, c, bound[0])+1):
        for p in range(min(b-x, a, bound[3])+1):
            for q in range(min(c-x, a-p, bound[4])+1):
                o = a-p-q
                if o > bound[5]:
                    continue
                for l in range(min((b-x-p)//2, bound[1])+1):
                    u = b-x-p-2*l
                    if u > bound[6]:
                        continue
                    for s in range(min((c-x-q)//2, bound[2])+1):
                        v = c-x-q-2*s
                        if v <= bound[7]:
                            yield x, l, s, p, q, o, u, v


@lru_cache(None)
def optimum_pair(total):
    triple = inventories(total)
    assert all(h % 2 == 0 for h in triple)
    rhs = tuple(h//2 for h in triple)
    return min((add(cost(x), cost(sub(total, x)))
               for x in rows_with_bounds(rhs, total)), default=None)


@lru_cache(None)
def optimal(x, y):
    return add(cost(x), cost(y)) == optimum_pair(add(x, y))


counts = Counter()
marked = Counter()
maxima = {}
witness = {}
sizes = Counter()


def explore(family, mask):
    minimum = tuple(map(min, zip(*family)))
    norm = tuple(sub(v, minimum) for v in family)
    for i, x in enumerate(norm):
        for j in range(i):
            if not optimal(norm[j], x):
                return
    a, b, c = inventories(norm[0])
    assert all(inventories(v) == (a, b, c) for v in norm)
    counts[a] += 1
    marked[a] += len(family)
    sizes[len(family)] += 1
    values = (max(b, c), b+c, len(family))
    for column, value in enumerate(values):
        if value > maxima.get((a, column), -1):
            maxima[a, column] = value
            witness[a, column] = norm
    while mask:
        bit = mask & -mask
        mask ^= bit
        i = bit.bit_length()-1
        explore(family + (positive[i],), mask & edges[i])


explore((ZERO,), (1 << len(positive))-1)
print('Familias salvo traslación', sum(counts.values()))
print('Familias con origen marcado', sum(marked.values()))
print('Por tamaño sin marca', sorted(sizes.items()))
print('A*  máximo individual  suma B*+C*  perfiles  sin marca  con marca')
for a in sorted(counts):
    print(a, *(maxima[a, col] for col in range(3)), counts[a], marked[a])
print('Máximo de la suma triple', max(a+maxima[a, 1] for a in counts))
print('Testigos de los máximos por separado, sin exigir optimalidad global')
for (a, col), family in sorted(witness.items()):
    print(a, ('individual', 'suma', 'tamaño')[col],
          ' '.join(''.join(map(str, row)) for row in family))


def verify_example(family):
    # Optimización exacta por filas, con repeticiones y los totales dados.
    rhs = inventories(family[0])
    assert all(inventories(x) == rhs for x in family)
    n = len(family)
    total = tuple(map(sum, zip(*family)))
    expected = tuple(map(sum, zip(*(cost(x) for x in family))))
    possible = list(rows_with_bounds(rhs, total))

    @lru_cache(None)
    def best(left, remaining):
        if left == 1:
            if min(remaining) >= 0 and inventories(remaining) == rhs:
                return cost(remaining), 1
            return None, 0
        ans, count = None, 0
        for x in possible:
            if any(i > j for i, j in zip(x, remaining)):
                continue
            wo = sub(remaining, x)
            prior, how_many = best(left-1, wo)
            if prior is None:
                continue
            candidate = add(cost(x), prior)
            if ans is None or candidate < ans:
                ans, count = candidate, how_many
            elif candidate == ans:
                count += how_many
        return ans, count

    value, count = best(n, total)
    print('Ejemplo', rhs, 'totales', total,
          'óptimo', value, 'filas ordenadas óptimas', count)
    assert value == expected
    print('Residuos', inventories(sub(family[0], tuple(map(min, zip(*family))))))


verify_example([(0,0,1,2,0,2,0,0)]*2 + [(0,0,0,2,2,0,0,0)]*2
               + [(0,1,0,0,2,2,0,0)])
verify_example([(0,1,1,1,1,2,1,1)]*2 + [(1,0,1,1,0,3,2,1),
                (1,1,0,1,1,2,0,2), (1,1,1,0,1,3,1,0)])
print('Fin de la primera ronda')

# Se certifican por programación dinámica completa ejemplos para
# cada una de las tres columnas. Las claves son (A*, columna).
examples = {
    (0, 0): '01100202 20000202 20100200',
    (0, 1): '01100211 11100200 20000211',
    (0, 2): '00000422 00100420 01000402 01100400 10000411',
    (1, 0): '01101202 10110202 20001202 20101200',
    (1, 1): '01110312 10110321 11001312 11101310 11110301',
    (1, 2): '00000822 00001721 00010712 00100820 00110710 01000802 01001701 01100800 10000811',
    (2, 0): '01101302 10110302 10111201 20001302 20101300',
    (2, 1): '01111111 10011122 11101210 11110201',
    (2, 2): '00011622 00110721 00111620 01001712 01011602 01101710 01110701 01111600 10011611',
    (3, 0): '00120202 00121101 01101301 10011202 10111200',
    (3, 1): '01111201 10121100 11101300 20011201 20110300',
    (3, 2): '00011421 00012320 00120410 01002410 01011401 01012300 10011410',
    (4, 0): '00022000 00120200 01002200 00022000 00022000',
    (4, 1): '00022000 00120200 01002200 00022000 00022000',
    (4, 2): '00012210 00021201 00022100 00120300 01002300 10011300',
}

print('Segunda ronda. Máximos abstractos efectivos')
assert set(examples) == set(maxima)
for (residue, col), data in examples.items():
    family = tuple(tuple(map(int, s)) for s in data.split())
    assert all(len(x) == 8 and min(x) >= 0 for x in family)
    a, b, c = inventories(family[0])
    assert a == len(family)-1 and min(b, c) > 0
    floor = tuple(map(min, zip(*family)))
    x, y, z = inventories(sub(family[0], floor))
    assert x == residue and (max(y, z), y+z, len(set(family)))[col] == maxima[x, col]
    print('A*', residue, ('individual', 'suma', 'tamaño')[col], maxima[x, col], data)
    verify_example(family)
print('Verificados los quince máximos con el desempate')
