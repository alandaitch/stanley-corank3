"""Control del tramo de pocos exteriores y pruebas locales de las franjas."""
from collections import Counter
from math import comb
from sys import version_info

def geometria(filas, borde=False):
    """0 marca, 1 o 2 edad positiva. Las filas se leen desde arriba."""
    ancho = len(filas[0])
    assert all(len(f) == ancho for f in filas)
    c = Counter("".join(filas))
    for y, f in enumerate(filas):
        for x, a in enumerate(f):
            if a == '0':
                continue
            sucesoras = []
            if y:
                sucesoras.append(filas[y-1][x])
            if x+1 < ancho:
                sucesoras.append(f[x+1])
            if a == '1':
                assert '0' in sucesoras
            else:
                assert a == '2' and y and (x+1 < ancho or borde)
                assert '0' not in sucesoras and '1' in sucesoras
    return c['2'], c['1'], c['0']

def piezas():
    inicio = ('00000000 00111000 11222100 22210210 '
              '21021210 21002210 02112100 00222100').split()
    medio = '11210210 22210210 21021210 21002210 02112100 00222100'.split()
    fin = '00210210 00021210 00002210'.split()
    for s in range(1, 65):
        assert geometria(inicio + medio*(s-1) + fin) == (17*s+7,15*s+7,16*s+26)
    print("Bandas de ancho ocho, parámetros de 1 a 64")
    borde = '000 111 222 210 021 002'.split()
    assert geometria(borde, True) == (6,5,7)
    cuenta = 0
    for p in range(1, 21):
        for k in (8,9,13,19,31,45):
            anchos = set()
            for h in range(1, 2*p+1):
                anchos.update(range(3*h-1, (k-3)*h))
                # Variar los extremos izquierdos. Las celdas sin pieza se marcan.
                for f in (lambda i: 3, lambda i: k-3, lambda i: 3+i%(k-5)):
                    filas = []
                    for i in range(6*p):
                        w = f(i//3) if i < 3*h else 0
                        izquierda = '0'*(k-3-w)
                        if w:
                            izquierda += str(i%3)*(w-3)+('210' if i else '100')
                        filas.append(izquierda+borde[i%6])
                    z = sum(f(i) for i in range(h))
                    assert geometria(filas, True) == (6*p+z-1, 5*p+z, 6*p*k-11*p-2*z+1)
                    cuenta += 1
            assert anchos == set(range(2, 2*p*(k-3)))
    print("Rectángulos de borde comprobados", cuenta)

def perfiles():
    datos = Counter()
    margenes = {}
    def exigir(nombre, base, pendiente):
        assert min(base, pendiente) >= 0, (nombre, base, pendiente, v,t,b,m,j,h)
        datos[nombre] += 1
        prev = margenes.get(nombre,(10**8,10**8))
        margenes[nombre] = min(prev[0],base), min(prev[1],pendiente)
    for v in range(36):
        a = 140-v
        for t in range(3, (v+9)//2+1):
            for b in range(v+10-2*t):
                for m in range(2,t):
                    tau0 = max((m-1)*(t-m), ((t-1)*(t-m)+m-1)//m)
                    tau1 = min(comb(t-1,2), (v+4+t-b-m)//2)
                    if tau1 < tau0:
                        continue
                    for j in range(t-m,t+1):
                        t0 = t-j
                        for h in range(b+1):
                            b0 = b-h
                            k = v+2*h+3*j
                            s = v+h+j
                            if s < 6 or (v >= 14 and k >= 36):
                                continue
                            B = a+2*b0+3*t0-4
                            W = B+k
                            f = a*s-comb(s,2)+v*(a+b0+t0-1)
                            z = t0*s+j*(a+b0+t0+s-2)
                            if m > t0:
                                z -= m*(m-2)
                            y = z-h*(a-s+1)
                            superior = tau1-h*(a-s+1)
                            exigir('F', f-2*(W+k), s+v-2)
                            exigir('cabida', k*(B-2)-3*y, k-3*(j-h))
                            if h or 1+comb(v,2)+b0*v >= tau0:
                                exigir('Lambda',f-y-2*(W+4*k),s+v-j+h-2)
                            if superior > 0:
                                exigir('ancho', k-8, 0)
                                exigir('alto', B-6*(superior+1), 1+6*h)
    for nombre,n in datos.items():
        print(nombre, n, "tuplas, mínimos de valor y pendiente", *margenes[nombre])

if __name__ == '__main__':
    print("Python", '.'.join(map(str, version_info[:3])))
    assert __debug__
    piezas()
    perfiles()
