"""FPI1 y FPI2. Control auxiliar con Python 3.12, aserciones activas."""
from itertools import combinations


def comprobar_intervalos(a, b):
    intervalos = set()
    for p in range(a, b+1):
        for c in range(p, b+3-p):
            r = [0]*(b+2)
            for i in range(p):
                for j in range(c):
                    r[i+j] += 1
            positivo = set()
            for j in range(1, b+2):
                d = (j+1)*r[j-1]-j*r[j]
                assert d >= 0
                if d:
                    positivo.add(j)
            assert positivo == set(range(p, p+c))
            intervalos.add((p, p+c-1))
    n = 0
    # Cubrimientos mínimos. Sus extremos izquierdos son distintos
    # y, al ordenarlos, los derechos crecen estrictamente.
    for h in range(1, (b+2)//2-a+2):
        for lista in combinations(sorted(intervalos), h):
            if lista[0][0] != a or lista[-1][1] != b+1:
                continue
            if any(s >= x or t >= y or x > t+1
                   for (s, t), (x, y) in zip(lista, lista[1:])):
                continue
            if any(lista[i+2][0] <= lista[i][1]+1 for i in range(h-2)):
                continue
            ceros = set()
            for s, t in lista:
                ceros.update(range(s, t))
            for s, _ in lista:
                # Dos sumas prefijas iguales a cero aíslan un índice.
                libres = set(range(a, s))-ceros
                if len(libres) == 1:
                    ceros.update(libres)
            assert ceros == set(range(a, b+1))
            n += 1
    return n


def particiones(n, piso=1):
    if n == 0:
        yield ()
    for i in range(piso, n+1):
        for resto in particiones(n-i, i):
            yield (i,)+resto


def verificar(a, A, pesos):
    w = sum(pesos)
    grandes = [x for x in pesos if x >= A+1]
    if len(grandes) > 1 or (grandes and w-grandes[0] < a):
        return 0
    h = grandes[0] if grandes else 0
    rectangulos = []
    u = w
    while u > (h or A+1):
        parte = a
        if h and u-h < 2*a:
            parte = u-h
        u -= parte
        assert a <= parte <= A and u >= a
        rectangulos.append((parte, u))
    assert rectangulos and sum(rectangulos[0]) == w
    vector = [0]*w
    for p, q in rectangulos:
        for i in range(p):
            for j in range(q):
                vector[i+j] += 1
    for j in range(A, w):
        v = w-j-1-sum(max(x-j-1, 0) for x in pesos)
        assert v == vector[j]
    return 1


if __name__ == "__main__":
    casos = sum(comprobar_intervalos(a, b)
                for a in range(2, 7) for b in range(2*a-2, 12))
    lineas = sum(verificar(a, A, pesos)
                 for w in range(5, 20) for pesos in particiones(w)
                 if len(pesos) >= 2 for a in range(2, w//2+1)
                 for A in range(2*a-1, w-1))
    print("Cubrimientos mínimos", casos)
    print("Proyecciones de transversales", lineas)
