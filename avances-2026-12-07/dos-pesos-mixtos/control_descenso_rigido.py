"""Cramer con aritmética exacta. Python 3.10+ y SymPy 1.14."""
from fractions import Fraction
from itertools import combinations, product
from math import lcm
from sympy import Matrix

def fractional(x):
    return x % 1

def cifras():
    # k X = r a. Se mantiene la fila de la masa total y se eligen dos
    # igualdades suplementarias para una caja de tres coordenadas.
    vec = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
    datos = []
    for l,m in combinations(vec+[(1,-1,0),(0,1,-1)],2):
        E = Matrix([[1,1,1],l,m])
        d = abs(int(E.det()))
        if d:
            datos.append((d,E.inv()))
    P = lcm(*[d for d,_ in datos])
    B = 2*6**4+1
    D = 1+P*B**3
    cuenta = adm = 0
    for a in product(range(1,4),repeat=3):
        nuevo = [D*x+P*B**i for i,x in enumerate(a)]
        for l,m in product(vec,repeat=2):
            F = Matrix([[1,1,1],l,m])
            for _,inv in datos:
                x = inv*F*Matrix(a)
                y = inv*F*Matrix(nuevo)
                assert list(map(fractional,x))==list(map(fractional,y))
                for i in range(3):
                    assert y[i]*x[i]>=0 and (not y[i])<=(not x[i])
                cuenta+=1
                adm+=int(bool(min(y)>0))
    print("Bases, módulo efectivo, pruebas de signo y fracciones, positivas",len(datos),P,cuenta,adm)

def cajas(a,c):
    v,w=a[:3],a[3:]
    n=sum(a)
    z=tuple(v[(i+1)%3]+w[i] for i in range(3))
    S=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        Q=(z[i]+v[k],c-z[i],n-c-v[k])
        P=(v[j],n-c-v[j]+w[j],c-w[j])
        S.extend([Q[-i:]+Q[:-i],P[-i:]+P[:-i]])
    return S+[z]

def duraciones(S):
    return [[p[i]-max([0]+[q[i] for q in S if all(q[j]>p[j] for j in range(3) if i!=j)])
             for i in range(3)] for p in S]

def ejemplo():
    B = 2*6**22+1
    for P in [4,24,240]:
        D = 1+P*B**6
        a = [D+P*B**i for i in range(6)]
        v,w=a[:3],a[3:]
        n=sum(a)
        c=(n+w[0])//2+1
        assert n+w[0]<2*c<n+w[1]
        S=cajas(a,c)
        assert all(len(set(t))==7 for t in zip(*S))
        assert all(min(p)>0 and sum(p)==n for p in S)
        z=S[-1]
        d=duraciones(S)
        assert d[-1]==w
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            assert d[2*i][i]==v[k]
            assert all(d[2*i][l]==S[2*i][l] for l in (j,k))
            assert d[2*i+1][i]==v[j] and d[2*i+1][j]==w[j] and d[2*i+1][k]==v[k]
        # Intersección de todas las desigualdades del orden original.
        a0=[1]*6
        G,H=cajas(a0,0),cajas(a0,1)
        lo,hi=Fraction(0),Fraction(6)
        for i in range(3):
            orden=sorted(range(7),key=lambda p:S[p][i])
            for p,q in zip(orden,orden[1:]):
                u=G[q][i]-G[p][i]
                v1=H[q][i]-H[p][i]-u
                if v1>0: lo=max(lo,Fraction(-u,v1))
                elif v1<0: hi=min(hi,Fraction(-u,v1))
                else: assert u>=0
        print("Módulo de ensayo e intervalo descendido",P,lo,hi)
        assert lo==hi==Fraction(7,2)

if __name__=="__main__":
    cifras()
    ejemplo()
