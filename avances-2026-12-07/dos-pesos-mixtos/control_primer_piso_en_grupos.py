"""Control de PRIMER_PISO_EN_GRUPOS. Python 3.10 o posterior, sin dependencias."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, isqrt


def ampliaciones():
    c14 = c16 = directos = activos = 0
    for J in (3, 4, 5):
        for a in range(1, J-1):
            for l in range(1, a+1):
                for g in range(3):
                    E = (J+1)**2+1+[2*J+3, J+1, 0][g]
                    H = 3*J-a-2*l-g
                    W = l*H+comb(l,2)
                    T = 2+isqrt(a*E-1)
                    if W+T+(7*H+5*(J-l))//6 > E:
                        raise ValueError(('14',J,a,l,g))
                    c14 += 1

    for J in range(4, 256):
        for a in range(2, J-1):
            E0 = (J+1)**2+1
            S = range(a+1,J+1) if J < 6 else (a+1,J)
            U = range(a+2,J+1) if J < 6 else (a+2,J)
            T = range(J+1) if J < 6 else (0,a,J)
            for s,u,t in product(S,U,T):
                z = max(a,t)
                sigma = s*z+s*u+z*u
                G = sigma-a*(z+u)-2*(s-a)-3
                F4 = J*(s+t+u-2)+sigma+6-max(5-s,0)
                F3 = (J+2)*(s+u-1)+s*u-s-u+4
                if J >= 6:
                    promedio = 3*E0+2*F4 if t >= a else 2*E0+3*F3
                    d = promedio-5*(G+12)
                    if d < 0 or 9*d*d < 1600*a*E0:
                        raise ValueError(('16',J,a,s,u,t))
                    c16 += 1
                else:
                    g = min(2, 3*J-s-u-z)
                    for E in range(E0+[2*J+3,J+1,0][g],200):
                        T0 = 2+isqrt(a*E-1)
                        directos += 1
                        delta = (G+T0-E+1)//2
                        if delta > 0:
                            activos += 1
                            B = max(2*a+1, (F4-E+4)//5 if t >= a else (F3-E+1)//2)
                            if delta > B-5-isqrt(2*(a-1)*E//3):
                                raise ValueError(('12',J,a,s,u,t,E))
    print("TP 14, 16, 12 y 12 con rebaja positiva", c14, c16, directos, activos)


def composiciones(n):
    for selector in range(1, 1 << (n-2)):
        cortes = [0]+[j for j in range(1,n-1) if selector & (1 << (j-1))]+[n-1]
        yield tuple(y-x for x,y in zip(cortes,cortes[1:]))


def perfiles(n, minimo=1):
    if n == 0:
        yield ()
    for t in range(minimo,n+1):
        for resto in perfiles(n-t,t):
            yield (t,)+resto


def interiores(n):
    def generar(x, tope, b):
        if x == n:
            yield b
            return
        for h in range(min(n-1-x,tope)+1):
            yield from generar(x+1, h, b+(h,))
    return generar(0,n-1,())


def paredes(n):
    for b in interiores(n):
        cuenta = Counter(n-1-i-h for i,h in enumerate(b))
        if any(cuenta[i] < cuenta[i+1] for i in range(n-1)):
            continue
        R = tuple(g for g in range(1,n+1) for _ in range(cuenta[g-1]-cuenta[g]))
        if len(R) == 1:
            continue
        u = n-b[0]
        v = b.count(0)
        faltas = [i for i in range(n-1) if b[i] > b[i+1] and i+b[i] < n-1]
        yield b,R,u,v,faltas


def extremos(R):
    for i,u in enumerate((0,)+R):
        for j,v in enumerate((0,)+R):
            if i != j or i == 0:
                yield u,v,tuple(v for k,v in enumerate(R,1) if k not in (i,j))


@lru_cache(None)
def asignar(espacio, grupos):
    if not grupos:
        return True
    h = grupos[-1]
    if h <= 2:
        return sum(k//2 for k in espacio) >= grupos.count(2)
    for i,k in enumerate(espacio):
        if k >= h and (not i or k != espacio[i-1]):
            q = tuple(sorted(espacio[:i]+(k-h,)+espacio[i+1:]))
            if asignar(q,grupos[:-1]):
                return True
    return False


def casos_chicos():
    total = admisibles = 0
    for n in range(3,10):
        candidatos = list(paredes(n))
        consultas = [(R,u,v,otras) for R in perfiles(n) if len(R)>1
                     for u,v,otras in set(extremos(R))]
        for pi in composiciones(n):
            proyeccion = []
            c = n-1
            for h in pi:
                c -= h
                proyeccion.extend([c]*h)
            proyeccion.append(0)
            posibles = set()
            for b,R,u,v,faltas in candidatos:
                if all(x<=y for x,y in zip(proyeccion,b)):
                    if all(b[i] == proyeccion[i] for i in faltas):
                        for x,y in product((0,u),(0,v)):
                            posibles.add((R,x,y))
            for R,u,v,otras in consultas:
                espacio = [h+1 for h in pi]
                espacio[0] -= u
                espacio[-1] -= v
                cabe = min(espacio)>=0 and asignar(tuple(sorted(espacio)), otras)
                assert cabe == ((R,u,v) in posibles), (n, R, pi, u, v)
                total += 1
                admisibles += cabe
    print('Consultas y paredes admitidas en n de 3 a 9', total, admisibles)


if __name__ == '__main__':
    ampliaciones()
    casos_chicos()
