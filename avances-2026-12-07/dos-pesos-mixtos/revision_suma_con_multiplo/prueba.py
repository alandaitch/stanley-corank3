"""Control independiente de SCMU1. Ejecutar con aserciones activas."""
from collections import Counter
from math import gcd


def verificar(c,p,M,finito,total):
    r=p%c
    n=c//gcd(c,r)
    assert r and M*c>n*p
    d=max(2*c,p if c%r==0 else p+c-r)
    b=max(d,4*c)
    T=n*p-c
    # Construir las abscisas temporales, sin usar la sucesión de D.
    D=[(j*p//c)*c for j in range(n)]+[T]
    saltos=[y-x for x,y in zip(D,D[1:])]
    assert all(c<=j<=d and j%c==0 for j in saltos)
    assert sum(saltos)//c-(M-1)==n*p//c-M<0
    total['redondeos_altos']+=sum(t>p for t in saltos)
    total['sin_redondeos_altos']+=int(max(saltos)<p)
    marcas=[D[:-1]]
    for j in range(M-1):
        marcas.append(sorted((i*p-c+j*(p-c))%T for i in range(1,n)))
    perfiles=[]
    for j,L in enumerate(marcas):
        assert len(L)==(n-1 if j else n)
        assert min(v-u for u,v in zip(L,L[1:]+[T+L[0]]))>=c
        A=[0]*T
        for a,t in zip(L,L[1:]+[T+L[0]]):
            for k in range(a,t):
                A[k%T]=k-a
        if j:
            A=[min(u,c+v) for u,v in zip(A,perfiles[-1])]
            for t,u in enumerate(A):
                X=(t-(j-1)*(p-c))%T
                assert u==(X+c)%p
        assert max(A)<d
        perfiles.append(A)
    q=Counter(v for L in perfiles for v in L)
    q.update({i:M-1 for i in range(c)})
    pedido=Counter(i for a in saltos for i in range(a))
    pedido.update({i:n*(M-1) for i in range(p)})
    assert q==pedido
    total.update(periodos=1,posiciones=M*T)
    if not finito:
        return
    # Verificar el límite comparando montajes finitos con una copia de más.
    def tablero(copias):
        entrada=[0]
        for L in marcas:
            t=entrada[-1]+c*c
            entrada.append(t+(L[0]-t)%T)
        centro=entrada[-1]+copias*T
        salida=[centro]*M
        t=centro
        for j in reversed(range(M)):
            L=marcas[j]
            t+=1+(L[-1]-(1+t))%T
            salida[j]=t
        techo=t+c*c
        W=M*c
        A=[10**9]*(W+2)
        Q=Counter()
        def puente(u,v):
            n,r=divmod(v-u,c)
            assert n>=r
            return {u+c*i+min(i,r) for i in range(n+1)}
        marcas_fijas=set()
        for j,L in enumerate(marcas):
            u,v=entrada[j+1],salida[j]
            S=puente(0,u)|puente(v,techo)
            for t in L:
                a=u+(t-u)%T
                S.update(range(a,v+1,T))
            marcas_fijas.update((W-j*c,t) for t in S)
        for t in range(techo+c):
            for i in range(W,0,-1):
                A[i]=0 if (i,t) in marcas_fijas else 1+min(A[i],A[i+1])
            if t==0:
                assert max(A[1:-1])<c
            Q.update(A[1:-1])
        assert Q[0]==len(marcas_fijas)
        assert all(Q[j]==Q[0]*(j+1) for j in range(c))
        assert max(Q)<=b+c-2
        total.update(tableros=1,celdas=sum(Q.values()))
        return Q
    esperado=Counter(i+u for u in range(c) for L in perfiles for i in L)
    assert tablero(2)==tablero(1)+esperado


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    total=Counter()
    for c in range(2,19):
        for p in range(c+1,4*c+1):
            if p%c:
                M=1+p//gcd(c,p)
                verificar(c,p,M,c<=6 and p<3*c,total)
    for s in sorted(total):
        print(s,total[s])
    print('Sin diferencias.')
