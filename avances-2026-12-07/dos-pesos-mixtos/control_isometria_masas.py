"""Control de isometrías con aritmética racional. Python 3.10+ y SymPy 1.14."""
from collections import Counter
from itertools import combinations, permutations, product
from sympy import Matrix, eye, zeros, ones

def datos(P):
    h = len(P)
    r = 2*h+1
    n = sum(P[0])
    assert all(min(p)>0 and sum(p)==n for p in P)
    assert all(len(set(a))==h for a in zip(*P))
    X = Matrix([n]+[a for p in P for a in p[:2]])
    e = eye(r)
    sitios = []
    for j in range(h):
        x,y=e.row(2*j+1),e.row(2*j+2)
        sitios.append([x,y,e.row(0)-x-y])
    # Generadores del ideal complementario por producto de cadenas.
    def dentro(b):
        return any(all(y < x for y,x in zip(b,p)) for p in P)
    T=[]
    for I in product(range(-1,h),repeat=3):
        b=tuple(P[l][i] if l>=0 else 0 for i,l in enumerate(I))
        if dentro(b):
            continue
        if all(dentro(b[:j]+(v-1,)+b[j+1:]) for j,v in enumerate(b) if v):
            m=e.row(0)
            for i,l in enumerate(I):
                if l>=0:
                    m=m-sitios[l][i]
            T.append(m)
    A=Matrix.vstack(*T)
    D=[]
    for k,p in enumerate(P):
        for i in range(3):
            J=[l for l,q in enumerate(P) if l!=k and all(q[j]>p[j] for j in range(3) if j!=i)]
            q=max(J,key=lambda l:P[l][i]) if J else -1
            D.append(sitios[k][i]-(sitios[q][i] if q>=0 else zeros(1,r)))
    B=Matrix.vstack(*D,e.row(0))
    assert A.shape==(r,r) and A.det()!=0 and A.T*A==B.T*B
    U=B*A.inv()
    assert U.T*U==eye(r) and ones(1,U.rows)*U==ones(1,r)
    assert min(A*X)>0 and min(B*X)>0
    return U,A*X,B*X,abs(int(A.det()))

def reducir(U,pairs):
    c=[i for i,j in pairs]
    d=[j for i,j in pairs]
    a=[i for i in range(U.cols) if i not in c]
    b=[j for j in range(U.rows) if j not in d]
    C=U.extract(d,c)
    R=U.extract(d,a)
    G=U.extract(b,c)
    F=U.extract(b,a)
    J=eye(len(pairs))-C
    K=J.nullspace()
    for v in K:
        assert G*v==zeros(len(b),1)
    # Solución particular con parámetros libres nulos.
    if pairs:
        sol,pars=J.gauss_jordan_solve(R)
        sol=sol.xreplace({p:0 for p in pars})
        assert J*sol==R
        V=F+G*sol
    else:
        V=F
    assert V.T*V==eye(len(a))
    assert ones(1,len(b))*V==ones(1,len(a))
    return V,a,b,len(K)

def ejemplo():
    P=[(754,384,335),(332,747,394),(407,333,733),
       (254,573,646),(662,252,559),(580,638,255),(502,492,479)]
    U,T,D,det=datos(P)
    pares=[(i,list(D).index(x)) for i,x in enumerate(T) if x in D]
    assert len(pares)==6 and len({j for i,j in pares})==6
    V,a,b,k=reducir(U,pares)
    print("Siete sitios. Determinante absoluto",det,"cancelaciones",sorted(T[i] for i,j in pares))
    print("Dimensión libre",k,"tamaño de la isometría",V.shape)
    W=[256-2**i for i in range(6)]
    triples=[(0,4,5),(1,3,5),(2,3,4)]
    lines=triples+[l for l in combinations(range(6),2) if not any(set(l)<=set(t) for t in triples)]
    incid={sum(W[i] for i in l):[int(j in l) for j in range(6)] for l in lines}
    out={w:eye(6).row(i).tolist()[0] for i,w in enumerate(W)}
    out[sum(W)]=[1]*6
    I=Matrix([incid[T[i]] for i in a])
    Q=Matrix([out[D[j]] for j in b])
    assert V*I==Q
    print("Identidad de incidencia",I.shape,Q.shape)

def main():
    ejemplo()
    cuenta=Counter()
    for h in (1,2,3):
        vistos=set()
        candidatos=[(x,y,10-x-y) for x in range(1,9) for y in range(1,10-x)]
        for P in combinations(candidatos,h):
            if any(len(set(v))<h for v in zip(*P)):
                continue
            clave=tuple(tuple(sorted(range(h),key=lambda j:P[j][i])) for i in range(3))
            if clave in vistos:
                continue
            vistos.add(clave)
            U,T,D,det=datos(P)
            cuenta[h,det]+=1
            for i in range(U.cols):
                for j in range(U.rows-1):
                    reducir(U,[(i,j)])
    print("Órdenes por (cantidad de sitios, determinante absoluto)",sorted(cuenta.items()))
    print("Reducciones simples",sum((2*h+1)*3*h*v for (h,d),v in cuenta.items()))

if __name__=='__main__':
    main()
