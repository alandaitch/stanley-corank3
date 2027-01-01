"""Control independiente por el numerador multigraduado de las intersecciones."""
from collections import Counter
from itertools import combinations, product
from sympy import Matrix, eye, ones, symbols, Rational


def ordenes():
    tabla = {}
    for n in range(3,10):
        posibles = [(x,y,n-x-y) for x in range(1,n) for y in range(1,n-x)]
        for h in range(1,5):
            for sitios in combinations(posibles,h):
                if not all(len({p[i] for p in sitios})==h for i in range(3)):
                    continue
                clave = tuple(tuple(sorted(range(h),key=lambda j:sitios[j][i])) for i in (1,2))
                tabla.setdefault(clave,(n,sitios))
    return tabla


def bordes(sitios):
    g = Counter({(0,0,0):1})
    for r in range(1,len(sitios)+1):
        for I in combinations(sitios,r):
            minimo = tuple(min(c) for c in zip(*I))
            for bits in product((0,1),repeat=3):
                exponente = tuple(i*j for i,j in zip(bits,minimo))
                g[exponente] += (-1)**(r+sum(bits))
    positivos = set()
    negativos = set()
    for b,valor in g.items():
        if b in sitios:
            assert valor==1
        elif valor:
            assert abs(valor)==1
            (positivos if valor>0 else negativos).add(b)
    assert len(negativos)==3*len(sitios)
    assert len(positivos)==2*len(sitios)+1
    return sorted(positivos), sorted(negativos)


def comprobar(sitios,P,N):
    def dentro(b):
        return any(all(u>v for u,v in zip(p,b)) for p in sitios)
    for b in P:
        assert not dentro(b)
        for i in range(3):
            if b[i]:
                assert dentro(tuple(x-int(i==j) for j,x in enumerate(b)))
    esquinas = []
    for p in sitios:
        for i in range(3):
            candidatos = [q[i] for q in sitios if q!=p and all(q[j]>p[j] for j in range(3) if j!=i)]
            esquinas.append(tuple(x if i!=j else max([0]+candidatos) for j,x in enumerate(p)))
    assert sorted(esquinas)==N


def forma(b,sitios):
    # Coordenadas libres n, x_1,y_1,...,x_H,y_H. Siempre z=n-x-y.
    fila = [1]+[0]*(2*len(sitios))
    for i in range(3):
        if b[i]:
            j, = [k for k,p in enumerate(sitios) if p[i]==b[i]]
            if i==2:
                fila[0] -= 1
                fila[2*j+1] += 1
                fila[2*j+2] += 1
            else:
                fila[2*j+1+i] -= 1
    return fila


def verificar(T):
    assert T.T*T==eye(T.cols)
    assert ones(1,T.rows)*T==ones(1,T.cols)


def enlazar(T, entradas, salidas, detallado=False):
    fijas = [k for k in range(T.cols) if k not in entradas]
    libres = [k for k in range(T.rows) if k not in salidas]
    M = eye(len(entradas))-T.extract(salidas,entradas)
    objetivo = T.extract(salidas,fijas)
    solucion, parametros = M.gauss_jordan_solve(objetivo)
    A = T.extract(libres,entradas)*solucion + T.extract(libres,fijas)
    assert not A.free_symbols
    verificar(A)
    if detallado:
        return A, M, objetivo
    return int(parametros.rows>0)


def clausura(sitios):
    # Perturbación de etiquetas enteras que refina todos los órdenes débiles.
    L = 4*len(sitios)+1
    ampliados = [tuple(x*L+k*d for x,d in zip(p,(1,1,-2))) for k,p in enumerate(sitios)]
    inversa = [{q[i]:p[i] for q,p in zip(ampliados,sitios)}|{0:0} for i in range(3)]
    P,N = bordes(ampliados)
    al_limite = [tuple(inversa[i][u] for i,u in enumerate(b)) for b in P+N]
    observado = Counter(al_limite[:len(P)])
    observado.subtract(al_limite[len(P):])
    observado.update(sitios)
    # Cálculo directo por la serie de los monomios.
    ideal = set()
    for p in sitios:
        ideal.update(product(*map(range,p)))
    previsto = Counter({(0,0,0):1})
    for u in ideal:
        for bits in product((0,1),repeat=3):
            previsto[tuple(map(sum,zip(u,bits)))] -= (-1)**sum(bits)
    assert previsto==observado
    return ampliados, P, N, al_limite[:len(P)], al_limite[len(P):]


def exteriores():
    casos = 0
    for n in range(3,8):
        opciones = [(x,y,n-x-y) for x in range(1,n) for y in range(1,n-x)]
        for h in range(1,5):
            for sitios in combinations(opciones,h):
                clausura(sitios)
                casos += 1
    print('Clausuras hasta n=7 y cuatro sitios',casos)


def coincidencia():
    a = Matrix([1,1,2,2])
    sitios = [(1,1,4),(3,1,2),(2,2,2)]
    q,P,N,P0,N0 = clausura(sitios)
    X = Matrix([forma(b,q) for b in P])
    T = Matrix([forma(b,q) for b in N+[(0,0,0)]])*X.inv()
    verificar(T)
    J = [tuple(int(i in L) for i in range(4)) for L in combinations(range(4),2)]
    K = [tuple(int(i==j) for i in range(4)) for j in range(4) for _ in range(2)]
    # Se cancela la recta 01 de masa dos contra una aparición del punto 2.
    J.pop(0)
    K.pop(4)
    def reservar(lista,etiquetas):
        pendientes = lista.copy()
        usados, libres = [], []
        for i,b in enumerate(etiquetas):
            valor = sum(a)-sum(b)
            coincidencias = [r for r in pendientes if a.dot(r)==valor]
            if coincidencias:
                usados.append(coincidencias[0])
                pendientes.remove(coincidencias[0])
            else:
                libres.append(i)
        assert not pendientes
        return usados,sorted(libres,key=lambda j:sum(etiquetas[j]))
    J,entradas = reservar(J,P0)
    K,salidas = reservar(K,N0)
    assert [sum(P0[i]) for i in entradas]==[sum(N0[i]) for i in salidas]
    V,M,R = enlazar(T,entradas,salidas,True)
    J = Matrix(J)
    K = Matrix(K+[(1,1,1,1)])
    z = Matrix([sum(a)-sum(P0[i]) for i in entradas])
    assert M*z==R*J*a and V*J*a==K*a and V*J!=K
    print('Uniforme (1,1,2,2), pares restantes',len(entradas),'igualdad puntual verificada')


def siete():
    sitios=[(754,384,335),(332,747,394),(407,333,733),(254,573,646),
            (662,252,559),(580,638,255),(502,492,479)]
    pesos = Matrix([256-2**i for i in range(6)])
    n = sum(pesos)
    assert n==1473 and all(sum(p)==n for p in sitios)
    P,N = bordes(sitios)
    comprobar(sitios,P,N)
    P.sort(key=lambda b:n-sum(b))
    N.sort(key=lambda b:n-sum(b),reverse=True)
    N[:6] = reversed(N[:6])
    assert [n-sum(v) for v in P[:6]]==[n-sum(v) for v in N[:6]]==[332,333,335,384,394,407]
    X = Matrix([forma(b,sitios) for b in P])
    T = Matrix([forma(b,sitios) for b in N+[(0,0,0)]])*X.inv()
    assert abs(X.det())==250
    verificar(T)
    V,M,R = enlazar(T,list(range(6)),list(range(6)),True)
    lineas = [{0,4,5},{1,3,5},{2,3,4}]
    lineas += [set(p) for p in combinations(range(6),2) if not any(set(p)<=L for L in lineas)]
    lineas.sort(key=lambda L:sum(pesos[i] for i in L))
    J = Matrix([[int(i in L) for i in range(6)] for L in lineas])
    K = Matrix([[int(i==j) for i in range(6)] for j in range(6)
                for _ in range(sum(j in L for L in lineas)-1)]+[[1]*6])
    assert V.shape==(16,9) and M.rank()==5 and V*J==K
    a = Matrix(symbols('a:6'))
    tau = symbols('tau')
    z = Matrix([-a[0]+a[1]+a[2]+a[3]+a[4]-tau, a[2]+a[3]+a[4]-tau,
                a[1]+a[3]+a[4]-tau, a[0]-a[1]-a[3]+a[5]+tau,
                a[0]-a[2]-a[4]+a[5]+tau, tau])
    assert M*z==R*J*a
    Y = X.inv()*z.col_join(J*a)
    Y = Y.subs(dict(zip(a,pesos)))
    assert Y[0]==n
    filas = [(Y[i],Y[i+1],n-Y[i]-Y[i+1]) for i in range(1,len(Y),2)]
    extremos = [[-n,n] for i in range(3)]
    for i in range(3):
        orden = sorted(range(7), key=lambda j:sitios[j][i])
        valores = [filas[j][i] for j in orden]
        assert [t.subs(tau,407) for t in valores]==[sitios[j][i] for j in orden]
        for dif in [valores[0]]+[b-c for b,c in zip(valores[1:],valores)]:
            u = dif.coeff(tau)
            v = dif.subs(tau,0)
            if u>0:
                extremos[i][0] = max(extremos[i][0],-v/u)
            elif u<0:
                extremos[i][1] = min(extremos[i][1],-v/u)
            else:
                assert v>0
    inferior = max(t[0] for t in extremos)
    superior = min(t[1] for t in extremos)
    assert (inferior,superior)==(Rational(763,2),485)
    for t in (inferior,superior):
        assert all(min(e.subs(tau,t) for e in fila)>0 for fila in filas)
    assert filas[0][2]==742-tau and 742-superior>max(pesos) and 742-inferior<2*min(pesos)
    print('Siete sitios, determinante absoluto',abs(X.det()),'forma reducida',V.shape,'libertad',6-M.rank())
    print('Intervalos por eje de tau',extremos)


def principal():
    datos = Counter()
    casos = ordenes()
    for n,sitios in casos.values():
        h = len(sitios)
        datos[f'H={h}'] += 1
        P,N = bordes(sitios)
        comprobar(sitios,P,N)
        X = Matrix([forma(b,sitios) for b in P])
        Y = Matrix([forma(b,sitios) for b in N+[(0,0,0)]])
        T = Y*X.inv()
        verificar(T)
        if abs(X.det())>1:
            datos['no unimodulares'] += 1
        pares = []
        for s in sorted({sum(b) for b in P}):
            ii = [i for i,v in enumerate(P) if sum(v)==s]
            jj = [j for j,v in enumerate(N) if sum(v)==s]
            pares.extend(zip(ii,jj))
        if pares:
            datos['con cancelaciones en los sitios'] += 1
            datos['singulares en los sitios'] += enlazar(T,*zip(*pares))
            datos['cantidad de pares'] += len(pares)
        # Para dos columnas cuya diferencia va a e_u-e_v,
        # enlazamos las dos entradas con las salidas u,v.
        for i,j in combinations(range(T.cols),2):
            v = list(T[:,i]-T[:,j])
            if v[-1]==0 and 1 in v and -1 in v:
                assert enlazar(T,[i,j],[v.index(1),v.index(-1)])==1
                datos['pares de enlaces singulares'] += 1
    print('Órdenes representados con n hasta nueve',len(casos))
    print(dict(sorted(datos.items())))
    exteriores()
    coincidencia()
    siete()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
