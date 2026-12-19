"""Comprueba SEIS_RAYOS.md. Codex (OpenAI), IA.
Ningún humano revisó este texto.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations

datos = [
    "467 379 025 126 489 034 017 578 068 569 135 238",
    "568 167 014 028 469 139 347 235 789 057",
    "468 379 035 026 234 149 578 569 047 289 125 167",
    "126 567 789 068 259 358 037 015 139 234 147 469",
    "129 359 038 567 137 789 468 025 047 016 234",
    "124 579 169 046 489 358 028 137 256 678 239 015",
    "159 034 789 126 025 137 567 469 068 248 239 358",
]
rayos = ("09", "18", "27", "36", "45")
Q = (1 << 10) - 1
ordenes = list(permutations(rayos))
TODOS = (1 << len(ordenes)) - 1


def letras(s):
    return sum(1 << int(a) for a in s)


def puntos(m):
    while m:
        i = m & -m
        yield i
        m ^= i


@cache
def le(a, b):
    while a:
        if not b or a.bit_length() > b.bit_length():
            return False
        a ^= 1 << (a.bit_length() - 1)
        b ^= 1 << (b.bit_length() - 1)
    return True


def prefijos(orden):
    m = 0
    for s in orden[:-1]:
        m |= letras(s)
        yield m


# Para cada prefijo posible, una máscara con los órdenes que lo contienen.
patrones = defaultdict(int)
for j, orden in enumerate(ordenes):
    for s in prefijos(orden):
        patrones[s] |= 1 << j


@cache
def giro(t, a):
    if not a:
        return TODOS
    r = 0
    for s, ordenes_con_s in patrones.items():
        if le(a, s) and le(s, t):
            r |= ordenes_con_s
    return r


def verificar(caso):
    usados = set(map(letras, rayos))
    ternas = list(map(letras, caso.split()))
    if sum(usados) != Q or len(usados) != 5:
        raise ValueError("Rayos inválidos")
    for t in ternas:
        if t.bit_count() != 3:
            raise ValueError("Terna inválida")
        for a, b in combinations(puntos(t), 2):
            if a | b in usados:
                raise ValueError("Par repetido")
            usados.add(a | b)

    @cache
    def bloques(t, p):
        sueltas = t
        r = []
        for linea in ternas:
            if linea & p and linea & (t | p) == linea:
                r.append(linea ^ p)
                sueltas ^= linea ^ p
        return r + list(puntos(sueltas))

    # La clave conserva el conjunto aún no borrado y la fila de destino.
    nivel = {(Q, None): TODOS}
    for k in range(10, 2, -1):
        nuevo = defaultdict(int)
        for (m, destino), candidatos in nivel.items():
            for p in puntos(m):
                t = m ^ p
                partes = bloques(t, p)

                def extender(a, cortes):
                    for b in partes:
                        if a & b:
                            continue
                        c = a | b
                        if c == t:
                            validos = candidatos & giro(t, a)
                            if validos:
                                nuevo[t, cortes] |= validos
                        elif destino is None or any(le(c, d) and le(d, c | p)
                                                    for d in destino):
                            extender(c, cortes + (c,))

                extender(0, ())
        nivel = nuevo
        print(k-1, len(nivel), "estados")
    posibles = 0
    for mascara in nivel.values():
        posibles |= mascara
    return TODOS ^ posibles


if __name__ == "__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    prohibidos = []
    for i, caso in enumerate(datos, 1):
        print("Caso", i, caso)
        neg = verificar(caso)
        print("Descartados", neg.bit_count(), format(neg, "030x"))
        if neg == TODOS:
            raise ValueError("Un caso sin solución individual")
        prohibidos.append(neg)
    cuenta = [0] * 6
    for j, orden in enumerate(ordenes):
        indice = next(i for i, m in enumerate(prohibidos[:6]) if m >> j & 1)
        cuenta[indice] += 1
        print(" ".join(orden), "falla en", indice+1)
    print("Asignación al primer caso que falla", cuenta, sum(cuenta))

    print("Con intercambio opcional de los dos primeros")
    pares = [0] * len(datos)
    for j, orden in enumerate(ordenes):
        if orden[0] < orden[1]:
            k = ordenes.index((orden[1], orden[0]) + orden[2:])
            indice = next(i for i, m in enumerate(prohibidos)
                          if (m >> j) & (m >> k) & 1)
            pares[indice] += 1
            print(" ".join(orden), "ambos órdenes fallan en", indice+1)
    print("Asignación de pares al primer caso que falla", pares, sum(pares))
