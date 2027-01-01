"""Prueba independiente: todas las particiones de 2 a 10, tabla y sombras."""
from itertools import combinations
from collections import Counter
from math import comb
import platform

def particiones(n,cota):
    if n==0:
        yield ()
    for i in range(min(n,cota),0,-1):
        for q in particiones(n-i,i):
            yield (i,)+q

def mesa(W):
    puntos=[(x,d-x) for d in range(W) for x in range(d+1)]
    pos={v:i for i,v in enumerate(puntos)}
    T=[0]*(1<<len(puntos))
    D=[0]*3
    for j,(x,y) in enumerate(puntos):
        T[1<<j]=sum(1<<pos[u] for u in ((x,y),(x-1,y),(x,y-1)) if u in pos)
        if x+y>=W-3:D[W-1-x-y]|=1<<j
    igualdad=0
    for B in range(len(T)):
        i=B&-B
        T[B]=T[i]|T[B-i]
        E=T[T[B]]
        d,e,f=((E&bit).bit_count() for bit in D)
        # |E0|=d, |E1|=e, |E2|=f y c=2e−d−f.
        margen=3*B.bit_count()-T[B].bit_count()+4*d+f-2*e
        assert margen>=0
        igualdad+=int(margen==0)
    print("W",W,"subconjuntos",len(T),"igualdad",igualdad)

def modelo(lam):
    # 0 es el doble de la recta A. Unitarios s+1,...,s+3.
    m=sum(lam);s=4*m
    H=[list(range(1,2*m+1)),list(range(2*m+1,4*m+1))]
    lineas=[(0,s+1,s+2,s+3)]
    for i in range(3):
        for j in range(2*m):
            lineas.append((H[0][j],H[1][(j+i)%(2*m)],s+1+i))
    for j in lam:
        lado=max(H,key=len)
        assert len(lado)>=j+2
        lineas.append(tuple(lado[:j+2]))
        del lado[:j+2]
    pares=set(combinations(range(s+4),2))
    for L in lineas:
        for par in combinations(sorted(L),2):pares.remove(par)
    lineas.extend(sorted(pares))
    return lineas

def objetivo(w,lineas):
    v=sum(w)
    num=[0]*(v+1);num[0]=1
    valencias=[0]*len(w)
    for L in lineas:
        R=[i for i in L if i<len(w)]
        if len(R)<2:continue
        num[v-sum(w[i]for i in R)]-=1
        for i in R:valencias[i]+=1
    for i,l in enumerate(valencias):
        num[v-w[i]]+=l-1
    num[v]=-sum(num[:-1])
    h=num[:]
    for _ in range(3):
        for i in range(1,len(h)):h[i]+=h[i-1]
    assert h[-3:]==[0,0,0]
    return h[:-3],num

def divisores(S,h):
    # Bit j en la fila i es X^i Y^j Z^(d-i-j).
    d=len(h)-1
    fila=[0]*(d+1)
    assert len(S)==h[-1]
    for x,y,z in S:
        assert min(x,y,z)>=0 and x+y+z==d
        fila[x]|=1<<y
    for e in range(d,-1,-1):
        assert sum(r.bit_count() for r in fila)==h[e]
        fila=[fila[i+1]|(fila[i]>>1)|(fila[i]&((1<<(e-i))-1))for i in range(e)]
    return len(h)

def certificado(lam):
    s=4*sum(lam);d=s-2
    L=modelo(lam)
    # Reservas desde el extremo derecho, con un hueco.
    cortes=[];tope=d
    for b in lam:
        x=tope-b+1
        cortes.append((x,d-tope))
        tope=x-2
    assert min(min(x,y)for x,y in cortes)>=0
    S={(x,y,d-x-y)for x in range(d+1)for y in range(d-x+1)
       if not any(x>=i and y>=j for i,j in cortes)}
    h,_=objetivo([1]*(s+1),L)
    cuenta=divisores(S,h)
    Sd={(2*x+1,2*y+1,2*z+1)for x,y,z in S}
    h,_=objetivo([2]*(s+1),L)
    cuenta+=divisores(Sd,h)
    for nu in range(3):
        V=2*s+2+nu
        E={(x-1,V-x-1,0)for x in range(2+nu,V,4)}
        assert len(E)==s//2
        assert all(any(a>=x and b>=y for a,b,_ in E) for x,y,_ in Sd)
        Sd={(x,y,z+1)for x,y,z in Sd}|E
        h,num=objetivo([2]*(s+1)+[1]*(nu+1),L)
        cuenta+=divisores(Sd,h)
    F=3*h[-1]-h[-2]
    D=h[-3]-h[-2]
    assert h[-4]==h[-3] and h[-2]-h[-1]==2*D
    assert F==3*s//2 and D==s*s//2-sum(comb(b,2)for b in lam)
    assert -num[2*s]==1+F
    assert all(-num[2*s+1-2*j]==lam.count(j) for j in range(1,s//4+1))
    return tuple(h),cuenta

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    for W in range(3,6):mesa(W)
    p=[1]+[0]*10
    for k in range(1,11):
        for i in range(k,11):p[i]+=p[i-k]
    coef=total=0
    for m in range(2,11):
        vectores=set()
        for lam in particiones(m,m):
            h,n=certificado(lam)
            assert h not in vectores
            vectores.add(h)
            coef+=n;total+=1
        assert len(vectores)==p[m]
        print("s",4*m,"vectores",len(vectores))
    print("Perfiles",total,"etapas",5*total,"coeficientes",coef)
