"""Barrido del §5 de Rayos de hasta cinco. Python 3."""
from math import comb


def perfiles(resto, prefijo):
    yield prefijo
    for u in range(min(resto, prefijo[-1]), 2, -1):
        yield from perfiles(resto-u, prefijo+(u,))


def ahorro(u, ell):
    return comb(u, 2)-comb(max(2, u-ell), 2)


def barrido(h):
    b = h-2
    tope = (8*b+1)*b*(b+1)+b+1
    ternas = detalladas = listas = 0
    for m in range(22 if h == 5 else 11, tope):
        for L in range(h, m):
            k = m-L
            if 4*k <= m:
                assert L > h
                continue
            N = k*L+comb(k, 2)
            for H in range(3, min(L, k+1)+1):
                ternas += 1
                T = k//2+comb(H-1, 2)

                def cota(i, P):
                    """Cota inferior de B a partir de R_i <= P."""
                    return -(((H+i)*P-2*N)//(i*(i+1)))

                B0 = max((L-1)*(H-1)+1, k*L-comb(k, 2), cota(b, k-1))
                final = T+b*m-comb(b+1, 2)-ahorro(h, b)
                if B0 >= final:
                    continue
                for ell in range(1, b):
                    if B0-ell*m+comb(ell+1, 2)+ahorro(h, ell) >= T:
                        B0 = max(B0, min(cota(i, k-1+ell*(m//(i+2)))
                                         for i in range(1, b-ell+1)))
                if B0 >= final:
                    continue

                detalladas += 1
                for V in perfiles(m-h, (h,)):
                    if len(V) >= 2 and V[1] > H:
                        continue
                    if sum(u-1 for u in V) > k+(h-1)*(h == L):
                        continue
                    listas += 1
                    B = max(B0, h*V[1]+1 if len(V) >= 2 else 0)
                    for ell in range(b+1):
                        if ell:
                            margen = B-ell*m+comb(ell+1, 2)
                            margen += sum(ahorro(u, ell) for u in V)
                            if margen < T:
                                continue
                        fallos = []
                        c = 0
                        for r in V:
                            i = r-ell-2
                            if i < 1 or c >= k:
                                break
                            P = c+ell+sum(min(ell, max(0, u-1-i)) for u in V)
                            if P >= H-1-i:
                                fallos.append(cota(i, P))
                            c += r
                        if not fallos:
                            break
                        B = max(B, min(fallos))
                    else:
                        raise AssertionError((m, L, H, V, B, T))
    print(h, tope-1, ternas, detalladas, listas)


if __name__ == '__main__':
    print("h, último m, ternas (m,L,H), ternas con detalle, listas comprobadas")
    for h in range(3, 6):
        barrido(h)
