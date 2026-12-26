"""Prueba de la construcción de GIRO_DOS_RECTAS. Ningún humano revisó este código."""
from collections import Counter
from itertools import accumulate
from signal import alarm

from control import completar, exigir
from control_reduccion_pesos import probar


def grid(a,b,m,n):
    return {(x,y,z) for z in range(m*a) for y in range(n*b)
            for x in range((m-1-z//a)*a + (n-1-y//b)*b)}


def girar(a,b,m,n):
    L = (m-1)*a
    return {(x,y,z) if z < L else (x,z-L,L+y) for x,y,z in grid(a,b,m,n)}


def base(a,b,m,n,P,R):
    c = a+b
    if not R:
        return 'sin ternas', {(x,z,y) for x,y,z in grid(a,b,m,n)}
    if a > n*b or b > m*a:
        G = {(z,x,y) if n*b <= m*a else (y,x,z) for x,y,z in grid(a,b,m,n)}
        if P[0] == c:
            return 'masa desigual principio', G
        exigir(P[-1]==c, 'último tramo')
        return 'masa desigual final', {(x,z,y) for x,y,z in G}
    cortes = [0]+list(accumulate(P))
    if any((m-1)*a <= t <= m*a for t in cortes):
        return 'giro a', girar(a,b,m,n)
    exigir(any(m*a <= t <= m*a+b for t in cortes), 'corte')
    return 'giro b', {(x,z,y) for x,y,z in girar(b,a,n,m)}


def perfiles(a,b,m,n,d,R):
    k = min(m,n)
    r = sorted(min(k,max(0,R-j*k)) for j in range(d))
    if not R:
        return [[b]*n+[a]*m]*d
    ans = []
    for h in r:
        fusion = [a+b]*h+[a,b]*(r[-1]-h)
        libres = [b]*(n-r[-1])+[a]*(m-r[-1])
        ans.append(fusion+libres if m > r[-1] else libres+fusion)
    return ans


def ejemplo(a,b,A,m,n,d,R,clase,tot):
    U = list(range(m))
    V = list(range(m,m+n))
    Q = list(range(m+n,m+n+d))
    bloques = [g for g in (U,V) if len(g)>=2]
    if clase == 0 and d>=3:
        bloques.append(Q)
    if clase == 1 and d>=4:
        bloques.append(Q[:3])
    X,Y = (U,V) if m<=n else (V,U)
    ternas = [(x, Y[(i+j)%len(Y)], q) for j,q in enumerate(Q) for i,x in enumerate(X)]
    bloques.extend(ternas[:R])
    L = completar(U+V+Q,bloques)
    pesos = dict.fromkeys(U,a) | dict.fromkeys(V,b)
    listas = perfiles(a,b,m,n,d,R)
    nombre, gt = base(a,b,m,n,listas[-1],R)
    probar(nombre,pesos,A,L,listas,gt,tot)
    tot['ejemplos'] += 1
    tot['red completa'] += int(m==n==d and R==m*n)
    tot['A menor'] += int(A<min(a,b))


if __name__ == '__main__':
    alarm(90)
    tot = Counter()
    for a,b,A,m,n,d in [(4,5,7,5,5,5),(5,4,2,5,5,5),(3,5,2,4,4,4),
                          (4,5,3,7,4,5),(5,3,4,3,6,5),(3,3,3,3,3,3),
                          (1,6,2,3,4,4),(6,1,2,4,3,4),(4,1,5,1,2,2),
                          (2,5,3,3,1,3),(2,3,1,1,1,2),(1,4,3,2,2,2)]:
        k = min(m,n)
        for j,R in enumerate(sorted(set([0,1,k,d*k-1,d*k]))):
            if R <= m*n:
                ejemplo(a,b,A,m,n,d,R,j%3,tot)
        if m==n==d:
            ejemplo(a,b,A,m,n,d,m*n,0,tot)
    print(dict(tot))
