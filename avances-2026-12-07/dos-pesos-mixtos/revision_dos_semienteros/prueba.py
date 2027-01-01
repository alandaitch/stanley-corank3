"""Control de DOS_SEMIENTEROS.md mediante franjas entre alturas sucesivas."""

from collections import Counter
from itertools import product
from math import factorial
import platform


W = [9,11,9,9,12,13,7,5,21,21,19,1]
pasos = [[2,3,4,5,7,8,9],[2,3,4,5,6,8,9,10,11],
         [1,2,2,3,4,4,5,6,7,8,9],[1,2,3,5,6,7,7,8,9]]
aumentos = [[(0,i) for i in [0,11,11,11,0,11,11]],[(0,0)]*9,
            [(0,0),(4,5),(3,17),(2,7),(8,1),(3,6),(0,0),(9,0),(0,0),(0,9),(0,9)],
            [(0,0),(8,1),(1,8),(4,5),(0,0),(8,1),(7,22),(7,2),(0,0)]]


def sitios(a,cuatro=False):
    x,p,u,v,*A=a
    n=sum(a)
    I=(x-p+u+v)//2
    J=x-I
    assert I+p==J+u+v
    H=x+p
    if cuatro:
        piezas=[p,x,u,v]
        filas=[A[:-1]+[A[-1]+sum(piezas[:i])] for i in range(4)]
        edades=[{}]*4
    else:
        piezas=[p,I,J,u,v]
        filas=[A,
               [p]+A[:4]+[p]+A[4:7]+[A[-1]+p],
               [J+u,v]+[t+I for t in A[:4]]+[u,J+v]+[t+I for t in A[4:7]]+[A[-1]+p+I],
               [2*J+u,A[3],*A[:3],2*J+v,*A[4:7],A[-1]+H],
               [2*J+2*u,A[1],A[3],A[2],u,A[0],A[6],A[5],A[4],A[-1]+H+u]]
        edades=[{}, {2:p,7:p}, {2:I,3:p+I,4:I,5:I,6:I,8:I,9:p+I,10:I,11:I},
                {1:J,5:J,7:H}, {1:J+u,6:J+u,9:u}]
    altura=sum(piezas)
    S,tablas,subidas,coste=[],[],[],[]
    for b,G,E in zip(piezas,filas,edades):
        c=0
        fila=[]
        margen=[]
        for i,g in enumerate(G,1):
            margen.extend([g-E.get(i-1,0),g-E.get(i,0)])
            y=n-altura-c-g
            c+=g-E.get(i,0)
            if i==len(G):
                assert y==0
            else:
                fila.append((c,y))
                if not E.get(i,0):
                    S.append((c,y,altura))
        if tablas and not cuatro:
            destino=pasos[len(tablas)-1]
            subidas.append([(fila[j-1][0]-t,fila[j-1][1]-z) for j,(t,z) in zip(destino,tablas[-1])])
        altura-=b
        tablas.append(fila)
        coste.extend(margen)
    assert min(coste)>0 and len(S)==28
    assert all(min(t)>0 and sum(t)==n for t in S)
    return S,subidas,coste


def objetivo(a):
    n=sum(a)
    x,p,u,v,*A=a
    pol=Counter({0:1, n:-28})
    pol[n-sum(A)]-=1
    pol[n-sum(a[:4])-A[-1]]-=1
    for t in a[:4]:
        pol[n-t]+=7
        for b in A[:-1]:
            pol[n-t-b]-=1
    for b in A[:-1]:
        pol[n-b]+=4
    pol[n-A[-1]]+=1
    return pol


def serie(S):
    """Particiona la unión de cajas por z y después por x."""
    resultado=Counter()
    z0=0
    for z in sorted({w for _,_,w in S}):
        x0=0
        activos=sorted((x,y) for x,y,w in S if w>=z)
        for i,(x,_) in enumerate(activos):
            if x==x0:
                continue
            alto=max(y for _,y in activos[i:])
            for x1,y1,z1 in product((x0,x),(0,alto),(z0,z)):
                resultado[x1+y1+z1]+=(-1)**((x1==x)+(y1==alto)+(z1==z))
            x0=x
        z0=z
    return resultado


def datos(S):
    """Huecos de las proyecciones maximales y duración de cada esquina."""
    n=sum(S[0])
    alturas=sorted({z for _,_,z in S},reverse=True)+[0]
    huecos,anchos,duraciones=[],[],Counter()
    for z,z1 in zip(alturas, alturas[1:]):
        activas=[t for t in S if t[2]>=z]
        fila=sorted(t for t in activas if not any(t!=v and t[0]<=v[0] and t[1]<=v[1] for v in activas))
        anchos.append(z-z1)
        huecos.append([n-z-x-y for x,y in zip([0]+[t[0]for t in fila],[t[1]for t in fila]+[0])])
        duraciones.update({t:z-z1 for t in fila})
    assert len(duraciones)==28
    return anchos,huecos,Counter(duraciones.values())


def evaluar(T):
    # Pesos y coordenadas a escala doble.
    a=[2*t for t in T]
    S,aumentos_reales,margenes=sitios(a)
    assert serie(S)==objetivo(a)
    S4,_,_=sitios(a,True)
    assert serie(S4)==objetivo(a)
    x,p,u,v,*A=a
    I=(x-p+u+v)//2
    J=x-I
    H=x+p
    anchos,G,D=datos(S)
    assert anchos==[p,I,J,u,v]
    assert D==Counter([p]*5+[H,H+u]+[x]*7+[p+I]*2+[u]*5+[u+v]+[v]*6)
    return S,aumentos_reales,margenes


def redondeos(a,S):
    x,p,u,v,*A=[2*t for t in a]
    I=(x-p+u+v)//2
    J=x-I
    n=2*sum(a)
    base=datos(S)[1]
    Q=[i for i,t in enumerate(S) if any(w%2 for w in t)]
    assert len(Q)==9 and sum(z%2 for _,_,z in S)==2
    exitos=[]
    for signos in product((-1,1),repeat=len(Q)):
        B=S[:]
        for i,sg in zip(Q,signos):
            l,h,z=B[i]
            l+=sg*(l%2)
            h-=sg*(h%2)
            B[i]=(l,h,n-l-h)
        assert all(sum(t)==n and min(t)>0 and not any(w%2 for w in t) for t in B)
        if serie(B)!=objetivo([2*t for t in a]):
            continue
        exitos.append(signos)
        assert len(set(signos))==1
        pasos,G,D=datos(B)
        assert pasos==[p,I-1,2,J-1,u,v]
        assert G[:2]+G[-2:]==base[:2]+base[-2:]
        if signos[0]==1:
            p1,p2,q1,q2=[p+I-1],[u,J+v-1],[J+u+1,v],[u+2,J+v+1]
        else:
            p1,p2,q1,q2=[J+u-1,v],[p+I-1],[J+u+1,v+2],[u,J+v+1]
        assert G[2]==p1+[t-1 for t in base[2][2:6]]+p2+[t-1 for t in base[2][8:]]
        assert G[3]==q1+[t+1 for t in base[2][2:6]]+q2+[t+1 for t in base[2][8:]]
        assert D==Counter([p]*5+[p+x,p+x+u]+[x]*7+[p+I-1,p+I+1]+[u]*5+[u+v]+[v]*6)
    assert len(exitos)==2
    print("Sitios afectados, índices desde uno",[i+1 for i in Q])
    print("Redondeos válidos entre",2**len(Q),exitos)


if __name__=='__main__':
    assert __debug__
    print("Python",platform.python_version())
    C=10**30
    assert factorial(12)*29**12<C
    _,subidas,margenes=evaluar(W)
    assert subidas==[[(2*u,2*v) for u,v in fila]for fila in aumentos]
    print("Mínimo entre huecos menos edades vecinas",min(margenes)//2)
    for i in range(12):
        T=[1000*w+(i==j) for j,w in enumerate(W)]
        _,actuales,_=evaluar(T)
        for A,B in zip(subidas,actuales):
            for a,b in zip(A,B):
                assert all((x==0)==(y==0) and y>=0 for x,y in zip(a,b))
    print("Tabla de comparaciones verificada en la referencia y doce perturbaciones")
    pesos=[C**12*w+C**j for j,w in enumerate(W)]
    S,actuales,_=evaluar(pesos)
    assert all(min(t)>=0 for fila in actuales for t in fila)
    print("Numeradores de cuatro y cinco alturas verificados sin caminos")
    redondeos(pesos,S)
