"""Cotas necesarias para ARCOIRIS_COLINEAL. Ningún humano revisó este código."""
from math import isqrt
from functools import cache
from signal import alarm


def techo(a,b):
    return (a+b-1)//b


def maximo(t):
    return 3*t*t+8*t+9


@cache
def limite_c(x):
    if x<12:
        return x
    R = isqrt(3*x**3)-3*x

    def cabe(c):
        suma = c*c
        j = 1
        while suma<=R and 3*x*j < (c-1)**2:
            y = c-1-isqrt(3*x*j)
            suma += y*(y+1)//2
            j += 1
        return suma<=R

    lo,hi = 0,isqrt(R)+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if cabe(mid):
            lo = mid
        else:
            hi = mid
    return lo


def admisibles(x,t,primero):
    # K(K-2)<3x equivale a (K-1)^2 <= 3x.
    for K in range(primero, min(x//2,1+isqrt(3*x))+1):
        k = x-K
        L = max(x-1, techo(K*K*k,x-1), techo((K-1)*k+1,t),
                techo(x*(x-1)-K*(K-1)-(K+t)*(k-1),t*(t+1)))
        if L>=3*x-2*K-3:
            continue
        c = min((k-1)//2, limite_c(x))
        z = min((K-1)*(K-2),L-K)
        q = min(t,techo(z,K-1))
        if (L-x+1-c)*(K-1) < q*z-(K-1)*q*(q-1)//2:
            yield K


def cotas(s):
    d = next((x for x in range(maximo(s)-1,0,-1)
              if next(admisibles(x,s,2),None) is not None),0)
    r = 1+(d-2)//(2*(s-1))
    if r<3:
        return None
    t = 2*s-1
    for m in range(maximo(r)-1,4*s+1,-1):
        for K in admisibles(m,r,2*s+1):
            enteros,resto = divmod(m-1,K-1)
            if d > t*enteros+min(t,resto):
                return (s,d,r,m)
    return None


if __name__=='__main__':
    alarm(75)
    datos = [p for s in range(3,64) if (p:=cotas(s)) is not None]
    print('Cotas por razón', datos)
    print('Máximos por coordenada', tuple(map(max,zip(*datos))))
