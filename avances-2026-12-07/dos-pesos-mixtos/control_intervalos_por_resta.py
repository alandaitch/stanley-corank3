"""Control auxiliar de las cuentas de patrones y reducciones a intervalos."""
from itertools import product
import z3 as z


def aritmetica():
    r,K,a,b,X,Q_i,Q_j,Q_k,e,g,t = z.Ints('r K a b X Qi Qj Qk e g t')
    s=z.SolverFor('QF_LIA')
    s.add(r>=5,K>=r+1,a>=1,b>=1,X>=1,Q_k>=1)
    s.add(a+b+Q_k+X<=r,Q_j<=r-a,e<=a+b-1,e>0)
    s.add(z.If(X==1,K-1,2*(K-1))<=Q_j-1+e)

    def probar(*afirmaciones):
        s.push()
        s.add(z.Not(z.And(*afirmaciones)))
        assert s.check()==z.unsat
        s.pop()

    probar(X==1,e>=a+1,e<=r-3)
    probar(z.Implies(e-a==1,a==r-Q_j))
    s.add(z.Or(z.And(g==1,Q_i<=Q_k),z.And(g==0,Q_i==a+1+t,t>=0,t<Q_k)))
    probar(Q_i<=a+Q_k)
    s.add(e-a+1<=Q_i-1)
    assert s.check()==z.sat
    probar(2*K<=3*r-4)
    print('Cotas agregadas verificadas')


def filtros(x,y):
    # Se enumeran TODAS las filas binarias de prueba. No se impone
    # al principio la conclusión de que x tiene solo dos bloques.
    for k in range(1,len(x)-1):
        if x[k] or not any(x[:k]) or not any(x[k+1:]):
            continue
        if y[k]:
            return False
        for i in range(k):
            if x[i] and not y[i]:
                return False
        for j in range(k+1,len(x)):
            if x[j] and y[j]:
                return False
    return True


def filas():
    total=0
    for d in range(3,12):
        intervalos={tuple(int(i<=k<j) for k in range(d))
                    for i in range(d) for j in range(i+1,d+1)}
        for x in product(range(2),repeat=d):
            if not any(x) or x in intervalos:
                continue
            for y in intervalos:
                if not filtros(x,y):
                    continue
                assert y.index(1)<=x.index(1)
                if y.index(1)<x.index(1):
                    continue
                assert tuple(i-j for i,j in zip(x,y)) in intervalos
                total+=1
    print('Pares de filas corregidos',total)


def familias():
    # Cada recta contiene un punto de patrón 100, de cardinal a,
    # y otro de patrón 001, de cardinal b. Hay un posible punto
    # de cada patrón fuera de U, que ponemos en el índice cero.
    casos=0
    for a,b in product(range(1,7),repeat=2):
        opciones=[(i,j) for i in range(a) for j in range(b) if i*j==0]
        for bits in product(range(2),repeat=len(opciones)):
            Y=[p for p,t in zip(opciones,bits) if t]
            if len(Y)<a+1:
                continue
            assert sum(i==0 for i,j in Y)>=len(Y)-a+1
            assert sum(j!=0 for i,j in Y)>=1
            if sum(j!=0 for i,j in Y)==1:
                assert len(Y)==a+1
            casos+=1
    print('Familias de pares de patrones',casos)


if __name__=='__main__':
    aritmetica()
    filas()
    familias()
