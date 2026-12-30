"""Control local de cruces repetidos. Filas desde la base y abscisas crecientes."""
from collections import Counter

def ejemplo(Z,Y,t,forma):
    # P incluye las inserciones ya hechas en R. Ensayo de contacto
    # con la tira vertical de R y de histogramas en el rectángulo nuevo.
    P=3
    X=Z+3*P
    N=Z+Y+1
    assert N>=85 and Z%2==0 and t>=2
    rotar=forma=='h'
    alta=forma=='c'
    assert (alta or rotar)==(Y%3==1)
    A={}
    cuenta=Counter({0:1})
    def aporte(a,b,copias=1):
        for i in range(a):
            for j in range(b):
                cuenta[i+j]+=copias
    def poner(x,y,d):
        assert (x,y) not in A
        A[x,y]=d
    def rect(x,y,w,h):
        for i in range(w):
            for j in range(h):
                poner(x+i,y+j,w+h-2-i-j)
    # R termina en la columna adyacente a V y la extensión.
    h=Y+1
    inicio=int(rotar)
    bordes=[1]*inicio+[3]*((h-inicio)//3)+[1]*((h-inicio)%3)
    y=3*t
    for b in bordes:
        rect(X-3,y,3,b)
        aporte(3,b)
        y+=b
    for j in range(t):
        cuatro=alta and j==t-1
        aporte(3,1,N-2 if cuatro else N)
        if cuatro:aporte(3,2)
        aporte(3,3,P)
        y=3*(t-1-j)
        a=X+3*(t-1-j)
        # Intercambio entre el H previo y este V.
        con3=rotar and Z<3
        vf=[3]+[1]*(Y-3) if con3 and j else [1]*Y
        assert sum(vf)==Y
        b=0
        for w in vf:
            rect(a,b,3,w)
            b+=w
        # En H las tres últimas posiciones salvo la última inserción
        # se leen horizontalmente para proteger la sucesión de marcas.
        especial=rotar and j<t-1
        hf=[3]*(P-int(especial and con3))+[1]*(Z-3*int(especial and not con3))
        if j==0 and Z%3==1:
            assert hf[-1]==1
            hf=[hf.pop()]+hf
        pos=0
        for w in hf:
            rect(pos,y,w,3);pos+=w
        if especial:
            for i in range(3):rect(pos,y+i,3,1)
            pos+=3
        assert pos==X
    if alta:
        rect(X,Y,1,4)
        for j in range(t-1):rect(X,Y+4+3*j,1,3)
    else:
        for j in range(t):rect(X,Y+3*j,1,3)
        rect(X,Y+3*t,1,1)
    assert Counter(A.values())==cuenta
    for (x,y),d in A.items():
        if d:assert d==1+min(A.get((x+1,y),9),A.get((x,y+1),9)),(x,y,d,Z,Y,t,forma)
    return len(A)

def margenes(G):
    n=G-1
    plazas=2*(G//2-(G+5)//6)
    assert 2*plazas*(n-5)>=G*n
    for c in range(n//3+1):
        for b in range((n-3*c)//2+1):
            a=n-3*c-2*b
            d=b+3*c
            if 2*d<n:
                assert a>3*c
                if n%2==0:assert a>=2
            if d<=n-6 and b==0:assert a>=6

if __name__=='__main__':
    for G in range(86,301):margenes(G)
    cuenta=Counter();total=0
    for Z,Y in [(0,85),(2,85),(4,82),(6,82),(8,79),(84,1),(86,1),
                (82,4),(80,7),(78,10),(82,5),(82,3),(84,2),(0,86),(0,87)]:
        for t in (2,3,7,36):
            for f in ('ch' if Y%3==1 else 't'):
                total+=ejemplo(Z,Y,t,f)
                cuenta[f]+=1
    print('Pares de posiciones',dict(cuenta))
    print('Celdas',total)
    print('Márgenes desde 86 hasta 300')
