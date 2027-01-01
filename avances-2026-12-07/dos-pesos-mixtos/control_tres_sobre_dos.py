"""Control de TRES_SOBRE_DOS.md. Codex (OpenAI), 19 de diciembre de 2026.
Ningún humano revisó este texto. Python 3.10 o posterior, sin dependencias.
"""
from collections import Counter
from functools import cache
from itertools import product

DIM = dict(B=(1, 1, 0), C=(1, 0, 0), X=(2, 1, 0),
           L=(2, 2, 0), S=(2, 0, 0), A=(1, 1, 1),
           Y=(2, 2, 1), Z=(2, 1, 1), E=(2, 2, 2))
CUBO = tuple(product(range(2), repeat=3))
ORDENES = [j for j in product(range(4), repeat=4)
           if set(j) == set(range(1 + max(j)))]


def exigir(condicion, *datos):
    if not condicion:
        raise ValueError(datos)


def minimos(x, q, r):
    def consumos(letra):
        return (int(letra == 'Y'), (q + r[:1]).count(letra),
                (q + r[1:]).count(letra), r.count(letra))
    return tuple(max(i + z for i, z in zip(x, consumos(letra)))
                 for letra in 'YZ')


def nucleos():
    for q, r in product('AYZ', ['E'] + [''.join(y) for y in product('AYZ', repeat=2)]):
        if r == 'E' and q != 'A':
            continue
        for x in product(range(5), repeat=4):
            if min(x):
                continue
            b0, c0 = minimos(x, q, r)
            y = tuple(i - 2 if i >= 2 else i for i in x)
            b1, c1 = minimos(y, q, r)
            for b, c in product((b0, b0 + 1), (c0, c0 + 1)):
                if x != y and b >= b1 + 2 and c >= c1 + 2:
                    continue
                yield b, c, x, q, r


@cache
def listas(x):
    salida = []
    for j in ORDENES:
        if not any(a == b == 0 for a, b in zip(x, j)):
            continue
        if any(a > 1 and b < max(j) for a, b in zip(x, j)):
            continue
        tiras = tuple(''.join('1' if i >= t else '0' for i in j)
                      for t in range(1, max(j) + 1))
        _, p, q, u = (a + 2*b for a, b in zip(x, j))
        salida.append((tiras, (u - p)*(u - q) >= 0))
    return salida


def inventarios(caso):
    b, c, x, q, r = caso

    def fila(i, arriba, reservas):
        libres = 'B'*reservas.count('Y') + 'C'*reservas.count('Z')
        m = b - int(i == 0) - x[i] - arriba.count('Y') - libres.count('B')
        n = c - x[i] - arriba.count('Z') - libres.count('C')
        exigir(min(m, n) >= 0, caso, i)
        return ('X'*x[i] + 'L'*(m//2) + 'S'*(n//2) +
                'B'*(m % 2) + 'C'*(n % 2) + libres + arriba)
    return (fila(0, '', ''), fila(1, '', q + r[:1]),
            fila(2, q, r[1:]), fila(3, r, ''))


def ampliar(caso, tira):
    b, c, x, q, r = caso
    return b + 2, c + 2, tuple(a + 2*int(z) for a, z in zip(x, tira)), q, r


@cache
def ordenar(s):
    if not s:
        return ('',)
    return tuple(ch + w for ch in sorted(set(s))
                 for w in ordenar(s.replace(ch, '', 1)))


@cache
def cortes(s):
    n = m = e = 0
    lista = [(n, m, e)]
    for ch in s:
        a, b, c = DIM[ch]
        n, m, e = n+a, m+b, e+c
        lista.append((n, m, e))
    return tuple(lista)


@cache
def exige(s):
    return frozenset(cortes(s.replace('L', 'BB').replace('S', 'CC')))


@cache
def cubre(s):
    return frozenset((n-i, m-j, e-k) for n, m, e in cortes(s)
                     for i, j, k in CUBO if n >= i and m >= j and e >= k)


def resta(a, b):
    return a[0]-b[0], a[1]-b[1], a[2]-b[2]


def peticiones(tiras):
    return ('1010' in tiras or '1011' in tiras,
            '0101' in tiras or '1101' in tiras, '1001' in tiras, '0101' in tiras)


def contacto(s, j, separar):
    if 'C' not in s:
        return True
    if 'X' not in s:
        return s.startswith('C') and j == 1
    if separar:
        s = s[:j] + '|' + s[j:]
    return 'XC' in s or 'CX' in s


def revisar(caso, peticion, testigo):
    b, c, x, _, _ = caso
    for i, ((s, j), inv) in enumerate(zip(testigo, inventarios(caso))):
        exigir(sorted(s) == sorted(inv) and s.count('X') == x[i], caso, s)
        m = b + i - 1
        exigir(cortes(s)[-1] == (m+c, m, max(0, i-1)), caso, s)
        exigir(0 <= j <= len(s), caso, s)
    exigir(contacto(*testigo[0], peticion[3]), caso)
    marcas = []
    for (s, i), (t, j) in zip(testigo, testigo[1:]):
        for u in exige(s):
            exigir(any(resta(v, u) in CUBO for v in cortes(t)), s, t, u)
        marcas.append(resta(cortes(t)[j], cortes(s)[i]))
    exigir(all(z in CUBO for z in marcas), caso, marcas)
    a, b, c = marcas
    izq, der, fuera, separar = peticion
    exigir(not izq or a[1] != b[1], caso)
    exigir(not der or b[1] != c[1], caso)
    exigir(not fuera or (a[1] != c[1] and b[0] == b[1]), caso)


@cache
def buscar(caso, peticion):
    izq, der, fuera, separar = peticion
    filas = [ordenar(s) for s in inventarios(caso)]
    for d in CUBO:
        if ((izq and d[0] == d[1]) or (der and d[1] == d[2])
                or (fuera and d[0] == d[2])):
            continue

        @cache
        def seguir(i, s, j):
            inicio = cortes(s)[j]
            for t in filas[i+1]:
                if not exige(s) <= cubre(t):
                    continue
                for k, fin in enumerate(cortes(t)):
                    z = resta(fin, inicio)
                    if z not in CUBO or z[1] != d[i]:
                        continue
                    if fuera and i == 1 and z[0] != z[1]:
                        continue
                    resto = () if i == 2 else seguir(i+1, t, k)
                    if resto is not None:
                        return ((t, k),) + resto
            return None

        for s in filas[0]:
            for j in range(len(s)+1):
                if not contacto(s, j, separar):
                    continue
                resto = seguir(0, s, j)
                if resto is not None:
                    revisar(caso, peticion, ((s, j),) + resto)
                    return True
        seguir.cache_clear()
    return False


def piezas():
    pruebas = 0
    for n, d, e in CUBO:
        for s, t, pedir in [('XX', 'XX', True), ('XX', 'LS', d == 0),
                            ('XX', 'SL', d == 1), ('LS', 'XX', d == 1),
                            ('SL', 'XX', d == 0), ('SL', 'SL', n == d),
                            ('LS', 'LS', n == d)]:
            if pedir:
                for u in exige(s):
                    exigir(any(resta((v[0]+n, v[1]+d, v[2]+e), u) in CUBO
                               for v in cortes(t)), (n, d, e), s, t, u)
                    pruebas += 1
    return pruebas


def principal():
    print('Cortes en las comparaciones locales', piezas())
    cifras = Counter()
    for caso in nucleos():
        cifras['núcleos'] += 1
        for tiras, extremo in listas(caso[2]):
            cifras['listas'] += 1
            if caso[-1] == 'E' and extremo:
                cifras['extremo'] += 1
                continue
            p = peticiones(tiras)
            if buscar(caso, p):
                cifras['directo'] += 1
                continue
            if any(buscar(ampliar(caso, t), p) for t in tiras):
                cifras['una copia'] += 1
                continue
            raise ValueError((caso, tiras, p))
    for clave in ('núcleos', 'listas', 'extremo', 'directo', 'una copia'):
        print(clave, cifras[clave])
    print('Sin fallos')


if __name__ == '__main__':
    principal()
