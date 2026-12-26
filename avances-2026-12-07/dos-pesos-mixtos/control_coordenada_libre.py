"""Control de COORDENADA_LIBRE.md. Ejecutar con Python 3.10 o posterior."""

from collections import Counter
from itertools import combinations, product

EJES = range(3)
PUNTOS = range(6)
TERNAS = {(0, 4, 5), (1, 3, 5), (2, 3, 4)}


def subconjuntos(s):
    for d in range(len(s) + 1):
        yield from combinations(s, d)


def coeficientes():
    # Agrupar por subconjunto el numerador de la serie h del dual.
    # Cada soporte generador S da t^(n-peso(S)) prod_{p en S} (1-t^a_p).
    coef = Counter()
    for soporte in subconjuntos(PUNTOS):
        if len(soporte) >= 3 and soporte not in TERNAS:
            for resto in subconjuntos(soporte):
                coef[resto] += (-1) ** (len(soporte) - len(resto))
    return {s: c for s, c in coef.items() if c}


COEF = coeficientes()


def matroide(a):
    n = sum(a)
    num = Counter()
    for s, c in COEF.items():
        num[n - sum(a[p] for p in s)] += c
    return num


def caja(num, lados, signo):
    p, q, r = lados
    for exponente in (0, p + q, p + r, q + r):
        num[exponente] += signo
    for exponente in (p, q, r, p + q + r):
        num[exponente] -= signo


def inclusion(sitios):
    num = Counter()
    for grupo in subconjuntos(sitios):
        if grupo:
            caja(num, map(min, zip(*grupo)), (-1) ** (len(grupo) - 1))
    return num


def directa(sitios):
    union = set()
    for p in sitios:
        union.update(product(*map(range, p)))
    num = Counter()
    for d, veces in Counter(map(sum, union)).items():
        for i, factor in enumerate((1, -3, 3, -1)):
            num[d + i] += veces * factor
    return num


def parametros(a):
    n = sum(a)
    v, w = a[:3], a[3:]
    z = tuple(v[(i+1) % 3] + w[i] for i in EJES)
    A = tuple(z[i] + v[(i+2) % 3] for i in EJES)
    L, U = sum(w), n
    for i in EJES:
        j, k = (i+1) % 3, (i+2) % 3
        L = max(L, A[i], z[i] + w[j], z[i] + w[k])
        U = min(U, z[i] + z[j], n - v[i] - v[k], A[k] + w[j])

    def sitios(c):
        q, p = [], []
        for i in EJES:
            j, k = (i+1) % 3, (i+2) % 3
            qi = A[i], c - z[i], n - c - v[k]
            pi = v[j], n - c - v[j] + w[j], c - w[j]
            q.append(qi[-i:] + qi[:-i])
            p.append(pi[-i:] + pi[:-i])
        return q + p + [z]

    return L, U, sitios


def orden(s):
    q, p, z = s[:3], s[3:6], s[6]
    return all(p[j][j] <= q[i][j] <= z[j] <= p[i][j] <= q[j][j]
               for i in EJES for j in EJES if i != j)


def ciclo(s):
    # Buscar tres lados con victorias estrictas. Exigir ausencia y masa positiva.
    n = sum(s[0])
    for b in product(*map(set, zip(*s))):
        if sum(b) >= n:
            continue
        if any(x > b[0] and y > b[1] and z > b[2] for x, y, z in s):
            continue
        lados = []
        for i in EJES:
            j, k = (i+1) % 3, (i+2) % 3
            lado = [p for p in s if p[i] == b[i] and p[j] > b[j] and p[k] > b[k]]
            if not lado:
                break
            lados.append(tuple(map(max, zip(*lado))))
        if len(lados) == 3:
            a, b1, c = lados
            dif = a[2] - b1[2], b1[0] - c[0], c[1] - a[1]
            if max(dif) < 0 or min(dif) > 0:
                return True
    return False


def verifica(a, s, pequeno=False):
    assert orden(s) and len(set(s)) == 7
    assert all(min(p) > 0 and sum(p) == sum(a) for p in s)
    assert inclusion(s) == matroide(a)
    if pequeno:
        assert directa(s) == matroide(a)
    else:
        masas = {sum(a[i] for i in I) for I in subconjuntos(PUNTOS)}
        assert any(x not in masas for p in s for x in p)
        assert ciclo(s)


def pisos(s, d):
    return [tuple(x // d for x in p) for p in s]


def pruebas():
    con_intervalo = unitarios = certificados = extremos = 0
    for a in product(range(1, 5), repeat=6):
        L, U, sitios = parametros(a)
        for c in range(sum(a) + 1):
            s = sitios(c)
            assert orden(s) == (L <= c <= U)
            if L <= c <= U:
                verifica(a, s, True)
                certificados += 1
        d = 8 * sum(a) * 64
        b = tuple(d * x + 64 - 2**i for i, x in enumerate(a))
        l, u, altos = parametros(b)
        assert (L, U) == (l // d, u // d)
        assert (L <= U) == (l < u)
        if l < u:
            con_intervalo += 1
            unitarios += L == U
            for c in (l, u):
                s = altos(c)
                verifica(b, s)
                assert pisos(s, d) == sitios(c // d)
                extremos += 1
    print("Pesos originales en 1..4. Sextuplas", 4**6)
    print("Intervalos no vacíos", con_intervalo, "de longitud cero", unitarios)
    print("Certificados originales", certificados, "extremos levantados", extremos)

    a = tuple(256 - 2**i for i in PUNTOS)
    L, U, sitios = parametros(a)
    assert (L, U) == (754, 964)
    assert sitios(886) == [(754, 384, 335), (332, 747, 394), (407, 333, 733),
                           (254, 573, 646), (662, 252, 559), (580, 638, 255),
                           (502, 492, 479)]
    for c in range(L, U + 1):
        verifica(a, sitios(c))
    print("K=256. Certificados con ciclo y entrada sin subconjunto", U - L + 1)

    K = 3136
    b = tuple(K - 2**i for i in PUNTOS)
    l, u, altos = parametros(b)
    c = 7 * K // 2 - 10
    s = altos(c)
    verifica(b, s)
    assert l < c < u
    assert pisos(s, K - 64)[0] == (3, 1, 1)
    print("K=3136. Interior c =", c, "primer sitio descendido", pisos(s, K - 64)[0])


if __name__ == "__main__":
    pruebas()
