"""SIEX1. Control finito del §5 y pruebas auxiliares del §3. Sin dependencias."""
from collections import Counter


def chico(c):
    if c == 7:
        return 15, [(20,0),(17,7),(14,14),(10,11),(7,3)], [9,20], \
            (0,[-4,-7]), (0,[6,7]), (5,-3,-6,1)
    if c == 9:
        return 21, [(24,0),(23,9),(18,18),(10,17),(9,5)], [11,24], \
            (0,[-4,-9]), (0,[6,9]), (5,-2,-4,1)
    assert c == 11
    return 28, [(41,0),(41,13),(30,14),(29,25),(18,7),(13,1),(13,18)], [13,26,41], \
        (13,[-6,-6,-11]), (7,[11,3,4]), (7,1,2,1)


def familia(c, A):
    a = next(i for i in range(7, c, 2) if 4*i >= c+3)
    assert 2*a-1 <= c <= 4*a-3
    b, m, n, d = a-4, c-2*a+4, 2*a-2, c-a
    t, g, s, u, v = c-b, c+a+2, d+2, c+b, 2*c-a
    H = u+v
    W = A+2*c+6
    marcas = [(W,0),(W,u),(W-a,u+c),(W-t,c),(A+t,H-a+2),
              (A+a,2*d+2),(A,3*c-2*a+2),(A,s)]
    inferior = (0,[2-a,0,-c])
    superior = (s,[c,1,c-s])
    # Las entradas (i,j) representan z^i [j].
    D = [(g,b),(0,2*d+2)] if c >= 3*a else [(0,2*c-a-2)]
    perfiles = [
        (a, [(0,v),(0,u)]),
        (m, [(a,d),(a,u),(0,c)]),
        (n, [(t,d),(0,c),(t,b),(m,c)]),
        (m, [(g,a-2),(n,c)] + D),
        (a, [(0,v),(m,u)]),
        (A, [(0,c),(a,d),(0,c),(t,b)]),
    ]
    borde = W
    for ancho, terminos in perfiles:
        supuesto = Counter(i+k for i,j in terminos for k in range(j))
        real = Counter(min(x-borde+(y-l)%H for x,y in marcas if x >= borde)
                       for l in range(H))
        assert supuesto == real, (c,A,borde,supuesto,real)
        borde -= ancho
    assert borde == 0
    return H, marcas, [A,A+c+2,W], inferior, superior, (8,0,0,1)


def edades_cortes(c, B, H, marcas, extremos, inferior, superior, tres):
    """Todas las coordenadas de fila son relativas a su fase de corte."""
    abajo, Y = inferior
    arriba, T = superior
    W = extremos[-1]
    assert all(-c <= y <= 0 for y in Y)
    assert all(0 < t <= c for t in T)
    # Solo estos períodos pueden aportar triángulos que toquen las esquinas.
    inicio = [(u,(v-abajo)%H) for u,v in marcas]
    final = [(u,-((arriba-v)%H)) for u,v in marcas]
    for X,y,t in zip(extremos,Y,T):
        for u,v in inicio:
            assert abs(u-X) >= c or v-y+max(0,u-X) >= c
        for u,v in final:
            assert abs(u-X) >= c or t-v+max(0,X-u) >= c
    # Filas inferiores hasta la primera fila retenida, sin incluirla.
    bajas = inicio + list(zip(extremos,Y))
    # Últimas B+1 filas retenidas. La fila -B ya admite el destino original.
    altas = [(u,v-j*H) for u,v in final for j in range(1+B//H)] + list(zip(extremos,T))
    maximos = []
    for puntos, filas in [(bajas,range(min(Y)+1,0)), (altas,range(-B,1))]:
        # Por cada fila basta la primera abscisa y las siguientes a una marca.
        # A la derecha de cada una la distancia decrece hasta el próximo corte.
        inicios = {1} | {u+1 for u,v in puntos if u<W}
        maxima = 0
        for x in inicios:
            for y in filas:
                edad = min(u-x+v-y for u,v in puntos if u >= x and v >= y)
                assert edad <= B, (c,W,x,y,edad)
                if x == 1 and tres:
                    assert edad <= extremos[0]+c-2
                maxima = max(maxima,edad)
        maximos.append(maxima)
    return maximos


def verificar(c, datos):
    H, marcas, extremos, inferior, superior, esperado = datos
    tres = len(extremos) == 3
    P = c+2
    A = extremos[0] if tres else P
    B = c+max(c+4,A)-2
    W = extremos[-1]
    assert min(x for x,y in marcas) >= c
    assert H >= c and all(0 <= y < H for x,y in marcas)
    # En la zona periódica se mide la distancia de cada celda.
    hist = Counter()
    for x in range(1,W+1):
        destinos = [(u,v) for u,v in marcas if u>=x]
        for y in range(H):
            hist[min(u-x+(v-y)%H for u,v in destinos)] += 1
    assert sum(hist.values()) == W*H
    assert max(hist) <= B
    assert all(hist[i] == len(marcas)*(i+1) for i in range(c))
    cortes = edades_cortes(c,B,H,marcas,extremos,inferior,superior,tres)
    if tres:
        assert min(x for x,y in marcas) == A
        J = [min(x-A+(v-y)%H for x,v in marcas) for y in range(H)]
        assert max(J) < c and len(J) == H
        # Q se obtiene retirando las A-P primeras abscisas.
        hist.subtract(h+i for h in J for i in range(P,A))
        assert min(hist.values()) >= 0
        hist = +hist
    assert sum(hist.values()) == (W-A+P)*H
    assert max(hist) <= 2*c+2
    q0 = hist[0]
    X, Y = hist[c]-c*q0, hist[c+1]-c*q0
    e = sum((-1)**i * v for i,v in hist.items()) - q0
    assert (q0,X,Y,e) == esperado
    assert Y == 2*X and e == 1
    coef = c*q0 + 2*X - len(extremos)*H
    assert coef < 0
    return max(hist), cortes, coef


if __name__ == '__main__':
    for c in [7,9,11]:
        datos = chico(c)
        BQ, cap, coef = verificar(c,datos)
        print('c',c,'Q0,x,y,e',datos[-1],'edad',BQ,'cortes',cap,'coeficiente de M',f'{coef}/{c}')
    cantidad = 0
    for c in range(13, 64, 2):
        for A in (c+2,c+3,c+4,3*c+1):
            verificar(c,familia(c,A))
            cantidad += 1
    print('Controles auxiliares para c impar de 13 a 63',cantidad)
