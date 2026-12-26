"""Control independiente de las igualdades, bases activas y congruencias de siete sitios."""
from collections import Counter
from itertools import combinations, product
from math import lcm
from sympy import Matrix, Rational, eye, ones, zeros


def familia(a,c):
    n = sum(a)
    v,w = a[:3],a[3:]
    z = tuple(v[(i+1)%3]+w[i] for i in range(3))
    Q,P = [],[]
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        x = z[i]+v[k], c-z[i], n-c-v[k]
        y = v[j], n-c-v[j]+w[j], c-w[j]
        Q.append(x[-i:]+x[:-i])
        P.append(y[-i:]+y[:-i])
    return [z]+Q+P


def a_vector(sitios):
    return Matrix([u for p in sitios for u in p])


def verificar(a,c):
    n = sum(a)
    sitios = familia(a,c)
    assert all(min(p)>0 and sum(p)==n for p in sitios)
    # Numerador multigraduado por inclusión y exclusión.
    g = Counter({(0,0,0):1})
    for k in range(1,8):
        for grupo in combinations(sitios,k):
            limites = tuple(map(min,zip(*grupo)))
            for b in product((0,1),repeat=3):
                g[tuple(x*y for x,y in zip(limites,b))] += (-1)**(k+sum(b))
    masas = Counter()
    for b,v in g.items():
        masas[n-sum(b)] += v
    largas = [(0,4,5),(1,3,5),(2,3,4)]
    rectas = largas+[p for p in combinations(range(6),2) if not any(set(p)<=set(L) for L in largas)]
    esperado = Counter({0:7})
    for L in rectas:
        esperado[sum(a[i] for i in L)] += 1
    for i,x in enumerate(a):
        esperado[x] -= sum(i in L for L in rectas)-1
    assert masas==esperado
    return sitios,[b for b,v in g.items() if v==1 and b not in sitios],rectas


def filas():
    # Un representante pequeño de los órdenes estrictos.
    a = [1000+2**i for i in range(6)]
    sitios,positivos,rectas = verificar(a,3537)
    base = eye(21)
    puntos = eye(6)
    n = ones(1,6)
    def fila(j,i):
        return base.row(3*j+i)
    igual = [(sum((fila(j,i) for i in range(3)),zeros(1,21)),n) for j in range(7)]
    extra = {}
    for t,p in enumerate(sitios):
        for i in range(3):
            opciones = [j for j,q in enumerate(sitios) if all(q[k]>p[k] for k in range(3) if k!=i)]
            padre = max(opciones,key=lambda j:sitios[j][i]) if opciones else None
            diferencia = fila(t,i)-(fila(padre,i) if padre is not None else zeros(1,21))
            valor = p[i]-(sitios[padre][i] if padre is not None else 0)
            if 1<=t<=3 and i!=t-1:
                assert padre is None and valor not in extra
                extra[valor] = diferencia
            else:
                assert valor in a
                igual.append((diferencia,puntos.row(a.index(valor))))
    assert len(extra)==6 and len(igual)==22
    assert Matrix.vstack(*(u for u,v in igual)).rank()==20
    lineas = {sum(a[i] for i in L):L for L in rectas}
    for b in positivos:
        coef = zeros(1,21)
        for i,v in enumerate(b):
            if v:
                j, = [j for j,p in enumerate(sitios) if p[i]==v]
                coef += fila(j,i)
        valor = sum(a)-sum(b)
        if valor in lineas:
            L = lineas.pop(valor)
            igual.append((coef,n-sum((puntos.row(i) for i in L),zeros(1,6))))
        else:
            igual.append((coef+extra.pop(valor),n))
    assert not lineas and not extra and len(igual)==37
    U = Matrix.vstack(*(u for u,v in igual))
    F = Matrix.vstack(*(v for u,v in igual))
    orden = [sorted(range(7),key=lambda j:sitios[j][i]) for i in range(3)]
    inecuaciones = [fila(j,i) for j in range(7) for i in range(3)]
    for i,eje in enumerate(orden):
        inecuaciones.extend(fila(k,i)-fila(j,i) for j,k in zip(eje,eje[1:]))
    return U,F,Matrix.vstack(*inecuaciones)


def ejemplo():
    U,F,H = filas()
    indices = list(U.T.rref()[1])
    E,G = U[indices,:],F[indices,:]
    assert E.rank()==20 and U.row_join(F).rank()==20
    print('Matriz de igualdades',U.shape,'rango',U.rank(),'inecuaciones',H.rows)
    # Para el test de soluciones en el interior, se fija también una coordenada.
    L = E.col_join(eye(21).row(4))
    T = L.inv()*G.col_join(zeros(1,6))
    assert U*T==F
    mod = abs(int(L.det()))
    bases = []
    for fila in range(H.rows):
        M = E.col_join(H.row(fila))
        d = int(M.det())
        if d:
            mod = lcm(mod,abs(d))
            R = M.inv()*G.col_join(zeros(1,6))
            assert U*R==F
            numeradores = H*R*d
            assert all(c.is_Integer and abs(c)<=6**22 for c in numeradores)
            bases.append(R)
    print('Bases de frontera con las veinte filas fijadas',len(bases),'módulo efectivo',mod)
    B = 2*6**22+1
    a = ones(6,1)
    original = a_vector(familia([1]*6,Rational(7,2)))
    assert U*original==F*a and min(H*original)==0
    for P in (mod,mod*5):
        D = 1+P*B**6
        elevada = Matrix([D+P*B**i for i in range(6)])
        n = sum(elevada)
        c = (2*n+elevada[3]+elevada[4])//4
        assert n+elevada[3]<2*c<n+elevada[4]
        sitios,_,_ = verificar(list(elevada),c)
        Y = a_vector(sitios)
        assert U*Y==F*elevada and min(H*Y)>0
        # Descenso interior con la misma coordenada fijada como arriba.
        Z = Y-T*(elevada-a)
        assert all(t.is_Integer for t in Z) and U*Z==F*a and min(H*Z)<0
        vertices = set()
        reducidos = set()
        for R in bases:
            Xprima = R*elevada
            X = R*a
            assert all(t.is_Integer for t in Xprima-X)
            if min(H*Xprima)>=0:
                assert min(H*X)>=0 and X==original
                assert any(not t.is_Integer for t in Xprima)
                vertices.add(tuple(Xprima))
            if min(H*X)>=0:
                reducidos.add(tuple(X))
        assert len(vertices)==2 and reducidos=={tuple(original)}
        print('Módulo',P,'vértices arriba',len(vertices),'abajo',len(reducidos),'enteros en frontera',0)
    for c in (3,4):
        sitios,_,_ = verificar([1]*6,c)
        assert min(H*a_vector(sitios))<0
    print('Seis unos, certificados en otras cámaras con c=3 y c=4')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    ejemplo()
