"""Control de la obstrucción por áreas. Solo biblioteca estándar."""

from collections import Counter
from itertools import combinations
from math import comb


def triangulo(m):
    return {(x,y) for x in range(m) for y in range(m-x)}


def angulos(m, a):
    # Numerar las direcciones con 0, 1, 2. Ordenar los demás ejes por índice.
    X = {(y,z) for y,z in triangulo(m) if y<=a}
    Y = triangulo(m-a-1)
    grande = [(X,{(y,z) for y,z in X if y==0 or y+z==m-1}),
              (Y,{(x,z) for x,z in Y if x+z==m-a-2}),
              (set(),set())]
    E = triangulo(m)
    chico = [(set(),set()),(set(),set()),(E,{(x,y) for x,y in E if x==0 or x+y==m-1})]
    return grande,chico


def insertar(i,t,p):
    return p[:i]+(t,)+p[i:]


def verificar_angulo(caso,m):
    D=m-1
    etiqueta={}
    edades=Counter()
    for i,(E,M) in enumerate(caso):
        assert M <= E
        for x,y in E:
            assert x+y<=D
            assert x==0 or (x-1,y) in E
            assert y==0 or (x,y-1) in E
            p=insertar(i,D-x-y,(x,y))
            assert p not in etiqueta
            etiqueta[p]=i
            edad=min(u+v-x-y for u,v in M if x<=u and y<=v)
            edades[edad]+=1
    assert len(etiqueta)==comb(m+1,2)
    assert edades=={0:2*m-1,**{i:m-1-i for i in range(1,m-1)}}
    for i,j in combinations(range(3),2):
        k=3-i-j
        for z in range(m):
            A=sum(insertar(i,0,p)[k]==z for p in caso[i][0])
            B=sum(insertar(j,0,p)[k]==z for p in caso[j][0])
            assert A+B<=m-z
            if i==0 and j==1 and caso[0][0]:
                assert A+B==m-z
    return etiqueta


def objetivo(m,f):
    # Numerador obtenido de las rectas y los grados de incidencia puntuales.
    n=m+1+f
    lineas=[m]+[2]*m+[f+1]*(m+1)
    puntos=[(1,3)]*m+[(1,m+1),(f,m+1)]
    def coef(k):
        return comb(k+2,2) if k>=0 else 0
    return [coef(d)-sum(coef(d-n+w) for w in lineas)
            +sum((r-1)*coef(d-n+w) for w,r in puntos) for d in range(n-2)]


def verificar_ideal(caso,m,f):
    D=m-1
    J=set()
    for i,(E,M) in enumerate(caso):
        for p in E:
            h=max(f+D-u-v for u,v in M if u>=p[0] and v>=p[1])
            J.update(insertar(i,t,p) for t in range(h))
    hist=[0]*(m+f-1)
    for x,y,z in J:
        assert not x or (x-1,y,z) in J
        assert not y or (x,y-1,z) in J
        assert not z or (x,y,z-1) in J
        assert x+y+z==m+f-2 or (x+1,y,z) in J or (x,y+1,z) in J or (x,y,z+1) in J
        hist[x+y+z]+=1
    exceso=[a-b for a,b in zip(hist,objetivo(m,f))]
    assert min(exceso)>=0
    return sum(exceso),len(J)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Usá las aserciones activas.')
    cuentas=Counter()
    print('a m área_x área_y cota_mudanza exceso_en_uno exceso_antes_del_umbral')
    for a in range(5,13):
        m=4*a
        g,c=angulos(m,a)
        x,y,z=[len(E) for E,M in g]
        assert (x,y,z)==(comb(m+1,2)-comb(3*a,2),comb(3*a,2),0)
        t=verificar_angulo(g,m)
        u=verificar_angulo(c,m)
        cambio=comb(m-1,2)-max(x,y,z)
        assert sum(t[p]!=u[p] for p in t)>=cambio and 8*cambio>=m*m
        fallos=[]
        for f in [1,3*a-2,3*a-1,3*a,2*m]:
            eg,ng=verificar_ideal(g,m,f)
            ec,nc=verificar_ideal(c,m,f)
            assert ec==0 and (eg>0)==(f<3*a-1)
            assert eg == a*comb(max(0,3*a-f),2)
            if eg:
                fallos.append(eg)
            cuentas['ideales']+=2
            cuentas['monomios']+=ng+nc
            cuentas['con_exceso']+=int(eg>0)
        print(a,m,x,y,cambio,*fallos)
    print(dict(cuentas))
