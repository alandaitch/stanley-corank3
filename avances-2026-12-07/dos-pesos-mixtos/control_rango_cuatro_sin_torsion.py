"""Anulación en el anillo de grupo. Python 3 sin opciones."""
from collections import Counter
from itertools import product


def binaria(vectores):
    def rango(mask):
        base = {}
        for i, x in enumerate(vectores):
            if mask >> i & 1:
                while x:
                    b = x.bit_length()
                    if b not in base:
                        base[b] = x
                        break
                    x ^= base[b]
        return len(base)
    return rango


def polinomio(m, rango):
    completo = (1 << m)-1
    genera = [rango(d) == rango(completo) for d in range(1 << m)]
    p = Counter()
    for d in range(1 << m):
        if genera[d]:
            t = d
            while True:
                p[t] += (-1)**((d^t).bit_count())
                if not t:
                    break
                t = (t-1) & d
    return genera, [(d, n) for d, n in p.items() if n]


def control(nombre, m, rango, orden):
    genera, p = polinomio(m, rango)
    q = rango((1 << m)-1)
    klein = orden == 4
    cuenta = anulaciones = 0
    for g in product(range(orden+1), repeat=m):
        f = sum(1 << i for i, a in enumerate(g) if a == orden)
        libres = f.bit_count()
        if q >= 3 and libres < q-3+klein:
            continue
        soporte = sum(1 << i for i, a in enumerate(g) if a)
        # Los monomios se distinguen por los bits libres y la suma restante.
        clases = [0] * (1 << m)
        for i, a in enumerate(g):
            if 0 < a < orden:
                for k in range(1 << i):
                    clases[k | (1 << i)] = (clases[k]^a if klein
                                             else (clases[k]+a) % orden)
            else:
                clases[1 << i:2 << i] = clases[:1 << i]
        suma = Counter()
        for d, c in p:
            suma[d & f, clases[d]] += c
        cero = not any(suma.values())
        assert cero == (not genera[soporte])
        cuenta += 1
        anulaciones += cero
    print(nombre, orden, cuenta, anulaciones)
    return cuenta, anulaciones


def ejemplo():
    # e1,e1+f,e2,e2+f,e3,e3+f,f. Las dependencias son las mismas
    # sobre los racionales y en característica dos por la forma de los pares.
    rango = binaria([1, 9, 2, 10, 4, 12, 8])
    genera, p = polinomio(7, rango)
    g = [1, 1, 2, 2, 3, 3]
    suma = Counter()
    for d, c in p:
        a = 0
        for i, x in enumerate(g):
            if d >> i & 1:
                a ^= x
        suma[d >> 6, a] += c
    assert genera[63] and not any(suma.values())
    print("Klein con un punto libre: se anula y genera")


if __name__ == "__main__":
    cuenta = ceros = 0
    for nombre, m, rango in [
        ("U25", 5, lambda x: min(x.bit_count(), 2)),
        ("U36", 6, lambda x: min(x.bit_count(), 3)),
        ("Fano", 7, binaria(range(1, 8))),
        ("U46", 6, lambda x: min(x.bit_count(), 4)),
        ("pares", 7, binaria([1, 9, 2, 10, 4, 12, 8])),
        ("Fano+colazo", 8, binaria(range(1, 9))),
    ]:
        for orden in (2, 3, 4, 5):
            if m == 8 and orden >= 4 or m == 7 and orden == 5:
                continue
            x, y = control(nombre, m, rango, orden)
            cuenta += x
            ceros += y
    print("Total", cuenta, ceros)
    ejemplo()
