"""Cambios en anchura múltiplo de tres. Python 3.10 con aserciones."""
from pathlib import Path
from math import gcd
from itertools import combinations

def revisar(W, filas, D):
    q = [0]*(D+1)
    arriba = [D+2]*W
    for m in filas[::-1]:
        assert m < 1 << W
        z = D+2
        for x in range(W-1,-1,-1):
            z = 0 if m >> x & 1 else min(arriba[x],z)+1
            assert z <= D
            arriba[x] = z
            q[z] += 1
    assert q[1] == 2*q[0] and q[2] == 3*q[0]
    return q

def ternas(W):
    return sum(1 << x for x in range(2,W,3))

def certificado():
    base = []
    for linea in Path('piezas_pulsos_de_ternas.txt').read_text().splitlines():
        d,w,*p = linea.split()
        d,w = int(d),int(w)
        f = [int(t,16) for t in p]
        assert w%3 == len(f)%3 == 0 and w <= 15
        f.extend([0,0,ternas(w)])
        q = revisar(w,f,d)
        normal = len(f)*w//9
        if d == 4:
            base.append((q[0]-normal,q[3]-2*normal))
        else:
            print('Pieza',d,'últimas cuentas',q[5:])
            yield d,q
    assert base == [(-5,21),(-5,11),(1,11),(-3,5),(3,-5),(0,-1)]
    def det(u,v):
        return u[0]*v[1]-u[1]*v[0]
    assert gcd(*(det(u,v) for u,v in combinations(base,2))) == 1
    for u in base:
        assert min(det(u,v) for v in base) < 0 < max(det(u,v) for v in base)
    print('Vectores',base)

def grande(j):
    # Coordenadas desde uno.
    H = j+2
    p = [(3,4),(6,4),(9,3),(9,H)]
    y = 4
    while y < H:
        if (H-y)%3:
            p.extend([(3,y+3),(5,y+4)])
            y += 4
        else:
            p.append((5,y+3))
            y += 3
    assert y == H
    p.extend((x,H+4) for x in (3,6,9))
    f = [0]*(H+4)
    for x,y in p:
        f[y-1] |= 1 << (x-1)
    q = revisar(9,f,j)
    assert q[-3:] == [4,3,2],(j,q)

def pulsos(b):
    for j in range(1,b//3):
        for signo in (-1,1):
            T = 2*b
            marcas = [{0,b},{b-3,b}]
            for h in range(1,j+1):
                if signo == 1:
                    marcas.append({2*b-3*h,2*b-3})
                else:
                    marcas.append({b-3*h-3,b} | ({b-3} if h == 1 else set()))
            q = periodo(b,T,marcas)
            for t,r in enumerate(q):
                def cuadrado(x):
                    return max(0,3-abs(x-2))
                assert r == 2*(j+2)*min(t+1,3,b+2-t)+signo*(cuadrado(t-3*j)-cuadrado(t))

def periodo(b,T,marcas):
    v = [b+2]*len(marcas)
    q = [0]*(b+2)
    for i,f in enumerate(marcas):
        assert f and all((t-d)%T not in f for t in f for d in (1,2))
    for t in range(2*T):
        for i,f in enumerate(marcas):
            v[i] = 0 if t%T in f else min(v[i]+1,3+v[i-1] if i else b+2)
            if t >= T:
                assert v[i] < b
                for z in range(3):
                    q[v[i]+z] += 1
    return q

def resto(l):
    M = l+1
    T = 3*l-3
    f = [{0,l-1,2*l-2}]
    for i in range(M-1):
        f.append({((i+1)*(l-3)+r)%T for r in (0,l)})
    q = periodo(l,T,f)
    for j,u in enumerate(q):
        assert u == 3*min(j+1,3,l+1-j)+(M-1)*(3*min(j+1,3,l+2-j)-max(0,3-abs(j-2)))

if __name__ == '__main__':
    s = dict(certificado())
    assert sorted(s) == [5,6,7,8]
    assert s[5][5] == 16 and s[6][5:] == [5,3]
    assert s[7][5:] == [21,16,10] and s[8][6:] == [2,2,2]
    for j in range(9,201):
        grande(j)
    for b in range(6,81):
        pulsos(b)
    for l in range(4,101,3):
        resto(l)
    print('Piezas largas 9 a 200. Pulsos 6 a 80. Resto uno 4 a 100.')
