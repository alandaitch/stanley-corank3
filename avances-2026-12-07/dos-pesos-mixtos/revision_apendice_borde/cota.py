"""Compruebe el límite para extensiones genéricas de un hiperplano uniforme."""
from collections import Counter
from math import comb


def uniforme(c, m):
    # Obtenga la serie de los generadores del uniforme de rango c sobre m puntos.
    h = [0]*(m-c+1)
    for k in range(c, m+1):
        for j in range(k-c+1):
            h[m-k+j] += comb(m, k)*(-1)**j*comb(k-c, j)
    return h


def revisar(c, m, f):
    # Hiperplano uniforme sobre m puntos. Dos exteriores genéricos de pesos 1 y f.
    n = m+1+f
    R = uniforme(c-1, m+1)
    H = [0]*(n-c+1)
    for p in range(f+1):
        for h in (0, 1):
            for u in range(m+1):
                if min(c-1, u)+h+int(p>0) < c:
                    continue
                k = p+h+u
                for j in range(k-c+1):
                    H[n-k+j] += comb(f, p)*comb(m, u)*(-1)**j*comb(k-c, j)
    A = [(R[j] if j<len(R) else 0)-(H[j] if j<len(H) else 0)+(H[j-1] if j else 0)
         for j in range(len(H)+1)]
    assert min(A) >= 0
    primera = next(j for j, v in enumerate(A) if v)
    assert primera == n-m
    cota = primera-1
    corto = cota < (n-c+c-1)//c
    assert corto == (c*m > (c-1)*n)
    if c == 3 and f == 1:
        assert corto == (m>4)
    return corto


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    datos = Counter()
    for c in range(2, 7):
        for m in range(c, 26):
            for f in range(1, 7):
                datos['excluidos por la cota'] += int(revisar(c, m, f))
                datos['casos'] += 1
    print(dict(datos))
