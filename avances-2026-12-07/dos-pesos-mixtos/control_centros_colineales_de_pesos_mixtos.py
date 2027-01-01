"""Control para CENTROS_COLINEALES_DE_PESOS_MIXTOS.md."""

from collections import Counter
from itertools import accumulate
from math import comb
from platform import python_version

from control_cadenas_de_centros_colineales import construir, comprobar, particiones, perfiles


def unica(s,m,L,C):
    """Una cadena con todas las partes largas en la primera composición."""
    assert not L or m==1 or sum(L)+C<=s
    pares=min(C,(s-sum(L))//2)
    assert pares>=0
    fila=list(L)+[2]*pares+[1]*(s-sum(L)-2*pares)
    X=[fila]
    C-=pares
    for _ in range(1,m):
        siguiente=[]
        for k in fila:
            p=min(C,k//2)
            siguiente += [2]*p + [1]*(k-2*p)
            C-=p
        fila=siguiente
        X.append(fila)
    assert C==0
    return X


def coeficientes(M,r):
    """Cuenta por columnas de valores consecutivos del tercer exponente."""
    diferencias=[0]*(r+2)
    assert all(min(t)>=0 and sum(t)==r for t in M)
    for x in range(max(t[0]for t in M)+1):
        alturas=[-1]*(r+1)
        for i,j,k in M:
            if i>=x:
                alturas[j]=max(alturas[j],k)
        superior=-1
        for y in range(r-x,-1,-1):
            superior=max(superior,alturas[y])
            if superior>=0:
                diferencias[x+y]+=1
                diferencias[x+y+superior+1]-=1
    return list(accumulate(diferencias))[:-1]


def verificar(s,g,b,X,Y,pesos,otras):
    filas=X+Y
    d=s+g
    n=d*b+sum(pesos)
    pares=comb(d,2)-comb(g,2)-sum(comb(k,2) for k in otras+sum(filas,[]))
    if pares<0:
        return False
    largas=sorted([g]+otras+sum(filas,[]),reverse=True)
    if sum(largas[:2])>d+1 or max(largas)>d:
        return False
    masas=[g*b+sum(pesos)]+[k*b for k in otras]+[2*b]*pares
    incidencias=Counter({b:g+s*len(filas)+sum(otras)+2*pares-d})
    for fila,a in zip(filas,pesos):
        masas.extend(a+b*k for k in fila)
        incidencias[a]+=len(fila)
    if sum(max(0,w-4)for w in masas)>n-4+sum(max(0,a-4)*c for a,c in incidencias.items()):
        return False
    assert sum(max(2*k-3,0)for k in sum(filas,[]))+2*sum(k-2 for k in otras)<2*s
    comprobar(X,Y,s)
    M,U,V=construir(X,Y,s,g,otras)
    assert len(X)==len(U) and len(Y)==len(V)
    M={tuple(b*(i+1)-1 for i in t) for t in M}
    previo=b*g
    for i,(a,fila) in enumerate(zip(pesos,U+V)):
        cortes=list(accumulate(([previo] if previo else [])+[b*k for k in fila]))[:-1]
        D=previo+b*s
        if i<len(U):
            M={(x+a,y,z) for x,y,z in M} | {(a-1,c-1,D-c-1) for c in cortes}
        else:
            M={(x,y+a,z) for x,y,z in M} | {(c-1,a-1,D-c-1) for c in cortes}
        previo+=a
    def triangulo(i):
        return comb(max(0,i+2),2)
    h=[triangulo(i)-sum(triangulo(i-n+w) for w in masas)
       +sum(c*triangulo(i-n+a) for a,c in incidencias.items()) for i in range(n-2)]
    assert h==coeficientes(M,n-3)
    return True


def barrer():
    pruebas=Counter()
    for s in range(1,8):
        for b in (2,3):
            for t in range(1,b+1):
                a=5-b
                for m in range(max(1,3-t),6):
                    for heavy in particiones(s,s):
                        if t>1 and max(heavy)>1 and b==2:
                            continue
                        pesos=[1]*m+[a]*t
                        Y=[list(heavy)]+[[1]*s for _ in range(t-1)]
                        base=sum(b*k+a-4 for k in sum(Y,[]))
                        if base>b*s:
                            continue
                        for L,C in perfiles(s):
                            if sum(L)+2*C>m*s or (s%2 and m*s-sum(L)-2*C+sum(k%2 for k in L)<m):
                                continue
                            costo=base+sum(b*k-3 for k in L)+(2*b-3)*C
                            if costo>b*s:
                                continue
                            X=unica(s,m,L,C)
                            for g in range(3):
                                for z in range((b*s-costo)//2+1):
                                    for P in particiones(z,z):
                                        if verificar(s,g,b,X,Y,pesos,[k+2 for k in P]):
                                            pruebas[(b,t)]+=1
    return dict(sorted(pruebas.items()))


if __name__=='__main__':
    assert __debug__
    print("Python",python_version())
    print("Perfiles con pesos menores que cuatro por (b,t)",barrer())
    grandes=0
    for a in (4,5,13):
        for s in range(1,10):
            for g in range(4):
                for P in particiones(s,s):
                    grandes+=verificar(s,g,2,[list(P)],[[1]*s,[1]*s],[a,1,1],[])
    for b in (4,5,12):
        assert verificar(1,0,b,[[1]],[[1],[1]],[1,2,1],[])
        grandes+=1
    print("Perfiles con algún peso al menos cuatro",grandes)
