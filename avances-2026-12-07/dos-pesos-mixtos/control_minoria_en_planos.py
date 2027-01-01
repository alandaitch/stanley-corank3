"""Control suplementario del §8. El color mayor se verifica por sus cotas."""
from math import isqrt


def tr(k):
    return k*(k-1)//2


def prueba(q, B):
    n = q*q + q + 1
    h = 2*q
    W = 0
    if B >= 100*q:
        valores = [B, n-B]
    else:
        valores = [n-B]
        maximo = n-1
        reservas = set()
        resto = [B*j for j in range(q-1, 0, -1)] if B else []
        rondas = 0
        omitidas = 0
        while resto:
            p = len(resto)
            f = []
            ultimo = maximo
            while len(f) < p+1:
                if ultimo not in reservas:
                    f.append(ultimo)
                ultimo -= 1
            u = [f[-1]+p-i for i in range(p+1)]
            assert all(x-y == B-rondas for x, y in zip(resto, resto[1:]))
            k = 0
            while k < p and resto[k] >= u[k+1]:
                k += 1
            if k:
                assert k+1 <= q and all(x >= y for x, y in zip(f,u))
                gastado = sum(f[:k+1]) - sum(u[1:k+1]) - u[1]
                if B >= q:
                    assert gastado <= 1+q*rondas*(4 if B < 10*q else 1)
                W += gastado
                maximo = f[k]-1
            pagos = u[1:k+1] + resto[k:]
            assert all(x > y for x, y in zip(pagos, pagos[1:])) and pagos[-1] > 0
            for i in range(p-1, k-1, -1):
                for _ in range(2 if i == 0 else 1):
                    d = pagos[i]
                    while d in reservas:
                        d += 1
                    assert d <= maximo and d-pagos[i] <= 103
                    W += d-pagos[i]
                    omitidas += d != pagos[i]
                    reservas.add(d)
            resto = [x-y for x,y in zip(resto[:k], pagos)]
            if resto and resto[-1] == 0:
                resto.pop()
            assert all(x > 0 for x in resto)
            rondas += 1
        assert len(reservas) <= q and W <= 5255*q
        saldo = tr(maximo+1) - sum(d for d in reservas if d <= maximo)
        assert tr(n) - saldo == (tr(q+1)-1)*B + W
        assert rondas <= (11 if B < 10*q else 102)
        print('B', B, 'rondas', rondas, 'reservas desplazadas', omitidas, 'W', W)
    r = [isqrt(2*x*(q-1)) for x in valores]
    D = min(x-y for x,y in zip(valores,r)) - 2*h
    assert D >= 40*h
    P = 1 + isqrt(1 + 2304*h*h//D)
    assert n-W >= sum(r)+14*h+4*h*P+tr(P+1)
    if B >= 100*q:
        print('B', B, 'dos colores por (1)', 'D', D, 'P', P)


if __name__ == '__main__':
    q = 8192
    for B in (0, 1, q-1, q, q+1, 10*q-1, 10*q, 10*q+1, 100*q-1,
              100*q, (q*q+q)//2):
        prueba(q, B)
    print('OK')
