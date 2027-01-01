"""Control aritmético de MIXTAS_CONSTANTES y FRONTERA_TRIPLES. Ningún humano revisó este archivo.
Se examinan inventarios abstractos y palabras, no sistemas de ternas.
Ejecutar con python3 -B control_mixtas_constantes.py.
"""
from collections import Counter
from itertools import accumulate

casos = Counter()


def tabla():
    filas = [('CBL', 'XB'), ('SBL', 'XX'), ('SBL', 'CXB'),
             ('LCSL', 'XCXB'), ('LCS', 'XCC'), ('LCSL', 'XXX'),
             ('SCBL', 'XCX'), ('SCBL', 'XCCB'), ('LSCBL', 'XXXB')]

    def cortes(s, beta, gamma):
        pesos = dict(X=beta+gamma, S=2*gamma, L=2*beta, B=beta, C=gamma)
        return list(accumulate((pesos[i] for i in s), initial=0))

    # Los dos conos beta >= 2 gamma y gamma <= beta <= 2 gamma.
    for p, r in filas:
        for rayos in [((1, 0), (2, 1)), ((2, 1), (1, 1))]:
            vectores = lambda s: list(zip(*(cortes(s, *v) for v in rayos)))
            for u in vectores(r):
                assert any(all(0 <= y-x <= b for x, y, (b, g) in zip(u, v, rayos))
                           for v in vectores(p))
        assert cortes(p, 1, 0)[-1] - cortes(r, 1, 0)[-1] == 1
        assert cortes(p, 0, 1)[-1] == cortes(r, 0, 1)[-1]
    print('Filas de frontera con testigos en los dos conos:', len(filas))


def examinar(a, D, m, n):
    E = m+n
    S = a*D//2-E
    f = S//3
    t = m-n
    h = a//2
    r = D//2
    def marcar(nombre, W):
        casos[nombre] += 1
        w = set(W)
        assert len(W) == len(w) == D
        assert w == {a-u for u in w}
        assert all(1 <= u < a for u in w)
        return sorted(w, reverse=True)

    if D == 0:
        marcar('D=0', [])
        assert m == n == f == 0
        return
    if D == 1:
        marcar('D=1', [h])
        if f:
            casos['préstamo'] += 1
            assert D+2 <= a-1 and E <= h-2*f and h+2*f < a
            assert (h+2*f-f) + (h-f) == a
            assert h-2*f > 0
        else:
            assert E <= h
        return
    if D == 3 and E == 3*h:
        marcar('D=3 sin holgura', [n, h, 2*h-n])
        assert m == 3*h-n and m > h and f == 0
        return
    if D == 3 and t-h > S-2*f:
        marcar('D=3 auxiliar', [h+f, h, h-f])
        assert h-f >= f+n and 0 < m-h <= h
        return
    if D == 5 and (n == a-1 or E-3*h+2 > S-2*f):
        v = max(2, f)
        marcar('D=5 auxiliar', [a-1, a-v, h, v, 1])
        assert f <= v and a-v-f >= h and n-(a-v-f) <= h
        return
    if n == a-1:
        k = D-4
        w = [(a+k-1)//2-i for i in range(k)]
        marcar('ambos máximos', [a-1, a-2, 2, 1]+w)
        assert a-2 >= (a+1)//2 and sum(w[1::2]) >= f
        return

    x = t
    if D == 2:
        w = min(range(max(m, h+1), min(a-1, a-n)+1),
                key=lambda u: abs(2*u-a-t))
        W = [w, a-w]
    elif D == 4:
        w = min(range(max(n, h+1), a-1), key=lambda u: abs(2*(a-1-u)-t))
        W = [a-1, w, a-w, 1]
    elif D == 6:
        w = min(range(h+1, a-2), key=lambda u: abs(2+2*u-a-t))
        W = [a-1, a-2, w, a-w, 2, 1]
    else:
        W = [i for i in range(1, a) if i <= r or a-i <= r or 2*i == a]
        if D % 2:
            w2 = sorted(W, reverse=True)[1]
            x = min(range(max(t, E-2*w2), min(E, 2*a-2-E)+1, 2),
                    key=lambda u: abs(h-u))
    W = marcar('intervalo', W)
    assert (E-x) % 2 == 0
    y = (E-x)//2
    assert 0 <= y <= n and m-y+n-y == x

    # Se efectúa el reparto y se cuentan los pagos fila a fila.
    k = [sum(j <= w for w in W) for j in range(1, a+1)]
    filas = sorted((j for j in range(a) if k[j]),
                   key=lambda j: (k[j] != 1, k[j] % 2 == 0))
    cobros = [0]*a
    for j in filas[:x]:
        cobros[j] = 1
    dobles = [j for j in filas[x:] if k[j] >= 2]
    assert len(dobles) >= y
    for j in dobles[:y]:
        cobros[j] = 2
    assert sum(cobros) == E
    libres = [i-p for i, p in zip(k, cobros)]
    assert min(libres) >= 0 and sum(libres) == S
    assert sum(i % 2 for i in libres) == abs(sum(i % 2 for i in k)-x)
    assert sum(i//2 for i in libres) >= f


if __name__ == '__main__':
    print('Control aritmético. Ningún humano revisó este archivo.')
    tabla()
    total = 0
    for a in range(1, 41):
        for D in range(a-1, -1, -2):
            for m in range(a):
                for n in range(m+1):
                    if m+n <= a*D//2:
                        examinar(a, D, m, n)
                        total += 1
    print('Cuádruplas abstractas (a,D,m,n) con a hasta 40:', total)
    print('Cuenta por ramas. El préstamo está incluido en D=1.')
    for nombre in sorted(casos):
        print(nombre, casos[nombre])
    print('Sin fallas. Este control no prueba el caso general.')
