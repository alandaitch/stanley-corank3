"""Comprobación de ARCOIRIS_TRES. Ningún humano revisó este código."""
from math import isqrt
from signal import alarm

from criba_arcoiris import admisibles, maximo, techo


def revisar(s):
    # Cotas por clase de ARCOIRIS_COLINEAL, §5.
    d = next(x for x in range(maximo(s)-1, 0, -1)
             if next(admisibles(x, s, 2), None) is not None)
    r = 1+(d-2)//(2*(s-1))
    T = 2*s-1
    filas = 0
    minimo = None
    for m in range(maximo(r)-1, 4*s+1, -1):
        for K in admisibles(m, r, 2*s+1):
            e, b = divmod(m-1, K-1)
            if d <= T*e+min(T, b):
                continue
            k = m-K
            h = m-3
            J = K-2
            L = max(m-1, techo(K*K*k, m-1), techo((K-1)*k+1, r),
                    techo(m*(m-1)-K*(K-1)-(K+r)*(k-1), r*(r+1)))
            for B in range(L, 3*m-2*K-3):
                # Rectas de al menos tres puntos, contando la máxima.
                beta = 1+max(techo(K*k-B, J),
                             techo(m*(m-1)-K*(K-1)-2*B, J*(J+3)))
                P = min((m-2)//3, beta-1-(m-2)//3)
                if P < 0:
                    raise ValueError((s,m,K,B,beta))
                R = isqrt(m*(m-1)*(B+1))-(B+1)
                c = min(h//2, isqrt(max(0, R-P-h)))
                margen = B-(m-1)+2*P-c-J*(J+1)//2
                if margen < 0:
                    raise ValueError((s,m,K,B,P,c,margen))
                filas += 1
                if minimo is None or margen < minimo:
                    minimo = margen
    return filas, minimo


if __name__ == '__main__':
    alarm(45)
    datos = [revisar(s) for s in range(3,24)]
    print(datos)
    print('Total', sum(a for a,b in datos))
    print('Margen mínimo', min(b for a,b in datos if a))
