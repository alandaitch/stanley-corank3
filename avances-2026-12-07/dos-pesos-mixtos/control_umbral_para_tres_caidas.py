"""Contrastes auxiliares de UMBRAL_PARA_TRES_CAIDAS.md, Python 3."""
from itertools import product
from pathlib import Path
import re


def techo(a, b):
    return (a+b-1)//b


def verificar(a):
    # Filas de arriba abajo. Se recuperan las edades usando solo los ceros.
    h = [0]*4
    for y, fila in enumerate(a):
        for x, t in enumerate(map(int, fila)):
            superior = int(a[y-1][x]) if y else 10
            derecha = int(fila[x+1]) if x+1 < len(fila) else 10
            if t:
                assert t == 1+min(superior, derecha)
            h[t] += 1
    return h


def bandas():
    raiz = Path('COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md')
    lineas = [s.split()[2:] for s in raiz.read_text().splitlines()
              if re.match(r'[a-i] \(-?[0-9]+,', s)]
    assert len(lineas) == 9 and all(len(L) == 24 for L in lineas)
    final = ['00', '00', '10', '21']*6
    filas = []
    for i, j in product(lineas, repeat=2):
        filas.append([(a+str(y % 4)+b+str(y % 4)+final[y]).ljust(21, '0')
                      for y, (a, b) in enumerate(zip(i, j))])
    u = ['00000', '00111', '11222', '22210', '21021', '21002']
    for rep in range(1, 5):
        grupo = [(row*rep+v).ljust(21, '0') for row, v in zip(u, '001001')]
        assert verificar(grupo)[1:] == [9*rep+2, 10*rep, 0]
        filas.append(grupo)
    for n in range(1, 20):
        filas.append([(str(y)*n+v).ljust(21, '0')
                      for y, v in enumerate(final[:4])])
        filas.append([(str(y)*n+v).ljust(21, '0') for y, v in enumerate('001')])
    for a, b in product(filas, repeat=2):
        h = [x+y for x, y in zip(verificar(a), verificar(b))]
        assert verificar(a+b) == h
    print("Pares de filas para muchos exteriores", len(filas)**2)

    total = 0
    for K in range(6, 40):
        grupos = [[(str(y)*ancho).rjust(K, '0')
                   for y in range(alto)]
                  for alto in (3, 4) for ancho in range(1, K+1)]
        for a, b in product(grupos, repeat=2):
            assert verificar(a+b) == [x+y for x, y in zip(verificar(a), verificar(b))]
            total += 1
    print("Pares de filas al borde derecho", total)


def pequenos():
    W = 10**23
    for K in range(6, 460):
        q = 10**13*K*K
        assert W >= max(10**12*K**4, 10**15*K**3)
        assert W >= 12*max(K*K+K+15*q, K*(10**12*K+K)+2*K+7*K*q)
        assert 4*(W+5-K)-8*K*(K-1) >= 16*W//5
        assert 11*W >= 300*(10**12+1)*K
    for K in range(460, 1001):
        assert 200*(109*W+2030+17*10**12*K) <= 73*W*K
        assert K//4 >= 115 and K-36 >= 4*33
        for t in range(2, 100):
            if t < 5:
                b2 = 2*6+3*38+2*16+1
            elif t < 14:
                b2 = 2*78+3*182+104+1
            else:
                b2 = 2*K+3*(K+1)+8*t+1
            assert (t-1)*K >= 4*16+2*b2
    print("Valores K hasta 1000", len(range(6, 1001)))


def altos():
    total = 0
    for K in (6, 460, 999, 10**8, 10**10-1, 10**10):
        W = 10**23
        assert W-K+5 > 4*K*(2*10**12+1)
        assert K*(K+1)//2+20*K+4*10**12*K+3*(2*10**12+7)*K < 2*10**13*K
        assert 60000*2*10**13 < W
    for K in (10**10+1, 10**10+13, 10**11, 10**15, 10**20, 10**23, 10**40):
        W = max(K, 10**23)
        u = K//4
        for d in (*range(1, 100), 10846, 10847, 10**6, 10**9, 10**12, 2*10**12):
            q = min(K, 85*d*d)
            p = 32*q+1024*d
            z = q+100*d
            assert 4200*p <= 14*d*K and q*100 <= d*K
            j4, j3 = techo(d*K, u-2), techo((d+1)*K, u-2)
            jp, jz = techo(p, (u-2)//7), techo(z, (u-1)//5)
            assert j4 <= 6*d and j3 <= 16*d and max(jp, jz) <= 2*d
            assert 8*(3*q+3*j4+18*jp+j3) <= p
            assert 100*(10*z+j4) <= 34*d*K and z >= q+j4+2*jz+j3
            assert 4*j4+3*j3+24*jp <= 10**16
            assert 60000*(10**16*K+11*K+5*W+72) <= W*K
            assert 60000*(10**14*K//2+2*K+1+100*d) <= W*K
            total += 1
    print("Perfiles de márgenes para muchos exteriores", total)


if __name__ == '__main__':
    bandas()
    pequenos()
    altos()
