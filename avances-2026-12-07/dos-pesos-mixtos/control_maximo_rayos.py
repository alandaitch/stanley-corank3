"""Control por niveles de MAXIMO_RAYOS. IA, Codex (OpenAI).
Ningún humano revisó este texto.
"""
from functools import cache
from itertools import permutations

ternas = '235 567 145 079 478 289 026 349 368 018 169 127'.split()
Q, f = range(9), 9
total = (1 << f) - 1
pareja = [{} for _ in range(f + 1)]
for terna in ternas:
    if len(set(terna)) != 3:
        raise ValueError(terna)
    for i, j, k in permutations(map(int, terna)):
        if j in pareja[i]:
            raise ValueError(f'Par repetido {i}{j}')
        pareja[i][j] = k


def mascara(s):
    return sum(1 << int(a) for a in s)


def texto(a):
    return ''.join(str(i) for i in Q if a >> i & 1)


def bloques(m, p):
    b = set()
    for i in Q:
        if m >> i & 1:
            otro = m & (1 << pareja[p][i]) if i in pareja[p] else 0
            b.add((1 << i) | otro)
    return tuple(sorted(b))


@cache
def le(a, b):
    return all((a >> i).bit_count() <= (b >> i).bit_count() for i in Q)


def cortes(w):
    c = 0
    for b in w[:-1]:
        c |= b
        yield c


def giro(ultimo_corte, m, rayos):
    return next((j for j, s in enumerate(rayos, 1)
                 if le(ultimo_corte, s) and le(s, m)), None)


def paso(a, p, siguiente):
    return next((j for j, b in enumerate(siguiente, 1)
                 if le(a, b) and le(b, a | (1 << p))), None)


def barrido(orden):
    rayos = tuple(cortes(orden))

    @cache
    def candidatos(t, p):
        filas = []
        bloques_p = bloques(t, p)
        for fin in bloques_p:
            if len(bloques_p) > 1 and giro(t ^ fin, t, rayos) is None:
                continue
            for ini in permutations(b for b in bloques_p if b != fin):
                filas.append(tuple(cortes(ini + (fin,))))
        return filas

    estados = {(total, None)}
    print('Rayos', *(texto(b) for b in orden))
    for k in range(9, 3, -1):
        print('Puntos restantes', k, 'estados', len(estados),
              'soportes', len({t for t, _ in estados}))
        if k == 4:
            if estados:
                raise ValueError('Se esperaba el nivel vacío')
            return
        nivel = set()
        for m, sig in estados:
            for p in Q:
                if m >> p & 1:
                    t = m ^ (1 << p)
                    for fila in candidatos(t, p):
                        if sig is None or all(paso(a, p, sig) for a in fila):
                            nivel.add((t, fila))
        estados = nivel


def testigo(orden):
    print('Rayos', *(texto(b) for b in orden))
    rayos = tuple(cortes(orden))
    filas = ['', '1', '14', '1 4 5', '1 6 4 5', '0 1 6 4 5',
             '01 36 4 5', '3 0 56 1 48', '35 4 06 17 8']
    anterior = ()
    t = 0
    for p, s in zip(map(int, '145603872'), filas):
        w = tuple(map(mascara, s.split()))
        if tuple(sorted(w)) != bloques(t, p) or t >> p & 1:
            raise ValueError('Palabra inválida')
        propia = tuple(cortes(w))
        j = giro(propia[-1], t, rayos) if propia else '-'
        testigos = [paso(a, centro, propia) for a in anterior]
        if j is None or None in testigos:
            raise ValueError('Falta un testigo')
        print(p, s, '| giro', j, '| paso entrante', *testigos)
        t |= 1 << p
        centro, anterior = p, propia
    if t != total:
        raise ValueError('Faltan puntos')


if __name__ == '__main__':
    print('Codex (OpenAI), IA. Ningún humano revisó este texto.')
    a, b, c, d, e = sorted(bloques(total, f), key=int.bit_length)
    barrido((a, b, c, d, e))
    barrido((b, a, c, d, e))
    testigo((a, c, b, d, e))
