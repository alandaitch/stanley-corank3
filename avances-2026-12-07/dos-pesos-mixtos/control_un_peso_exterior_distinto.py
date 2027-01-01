"""Control de UPED1. Python 3.10 o posterior, sin -O."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random


def listas(e, azar):
    """Los grupos se asignan a centros disjuntos o a rectas libres."""
    pares = set(combinations(range(e), 2))
    familias = []
    while pares:
        a,b = azar.choice(sorted(pares))
        grupo = {a,b}
        for x in range(e):
            if azar.randrange(2) and all(tuple(sorted([x,y])) in pares for y in grupo):
                grupo.add(x)
        pares.difference_update(combinations(sorted(grupo), 2))
        juntos = [i for i,(d,L) in enumerate(familias)
                  if d and all(not (g & grupo) for g in L)]
        if juntos and azar.randrange(2):
            familias[azar.choice(juntos)][1].append(grupo)
        else:
            familias.append((azar.choice([0,1,4,39,104]),[grupo]))
    return familias


def comprobar(a,b,c,e,azar,total):
    assert 1<=c<=b
    X=lambda i:a+i*b
    familias = listas(e,azar)
    # Uno de los simples no reservados tiene altura mayor que b+c.
    base = 2*(b+c)
    D = base
    largo = [base]*e
    marcas = [set() for _ in range(X(e-1)+1)]
    for i in range(1,e+1):
        marcas[X(i-1)].add(base)
    q = Counter()
    def prisma(u,v,veces=1):
        for i in range(u):
            for j in range(v):
                q[i+j]+=veces
    prisma(base,b,e-1)
    prisma(a,base)

    def alcanzar(x,piso):
        return piso+(x-piso)%c

    def ordinarios(i,fin):
        assert fin>=largo[i] and (fin-largo[i])%c==0
        marcas[X(i)].update(range(largo[i]+c,fin+1,c))
        largo[i]=fin

    def fase(i):
        return (X(i)+largo[i])%c

    def cambiar(i):
        s=(fase(i)-fase(i+1))%c
        n=(b-s+c-1)//c
        v=n*c+s-b
        if s and i+2<e:
            h=(largo[i+2]-largo[i+1]-1)%c+1
            assert h>=v
        if not s:
            return
        inicial=alcanzar(largo[i+1],max(largo)+3*b)
        anterior=(fase(i),fase(i+1))
        for k in range(e):
            if k==i:
                ordinarios(k,inicial+b+s-c)
            elif k==i+1:
                ordinarios(k,inicial)
            else:
                ordinarios(k,alcanzar(largo[k],inicial+b+c))
        largo[i]=inicial+b+c
        largo[i+1]=inicial+b+v
        marcas[X(i)].add(largo[i])
        marcas[X(i+1)].add(largo[i+1])
        for j in range(n):
            marcas[X(i)+s+j*c].add(inicial+b)
        assert anterior==(fase(i+1),fase(i))
        total.update(intercambios=1)

    def diagonal():
        i=e-2
        s=(fase(i)-fase(i+1))%c
        V=b+s
        k,u=divmod(V,c)
        if not u:
            return
        inicial=alcanzar(largo[i+1],max(largo)+3*b)
        antes=(largo[i]%c,largo[i+1]%c)
        ordinarios(i+1,inicial)
        ordinarios(i,inicial+V-c)
        largo[i]=inicial+V-u
        largo[i+1]=inicial+V
        marcas[X(e-1)].add(largo[i+1])
        for j in range(k):
            p=u+j*c
            marcas[X(e-2)+p].add(inicial+V-p)
        assert antes==(largo[i+1]%c,largo[i]%c)
        total.update(diagonales=1)

    def ajustar(i,t):
        pasos=0
        while fase(i)!=t:
            pasos+=1
            assert pasos<c//gcd(b,c)
            if i==e-2:
                cambiar(i)
                diagonal()
            else:
                ajustar(i+1,(fase(i)-b)%c)
                cambiar(i)
    for d,L in familias:
        D+=d
        inc=[0]*e
        grupo_cero={0}
        for grupo in L:
            if 0 in grupo:
                grupo_cero=grupo
            for j in grupo:
                inc[j]=sum(x>j for x in grupo)
            masa=d
            for j in sorted(grupo):
                prisma(a if j==0 else b,masa)
                masa+=a if j==0 else b
        if d:
            for j in range(e):
                if not any(j in grupo for grupo in L):
                    prisma(a if j==0 else b,d)
        h=inc[0]
        inc=list(range(h,-1,-1))+sorted(inc[i] for i in range(e) if i not in grupo_cero)
        if h<e-1:
            for k in range(1,h+1):
                ajustar(k,(largo[0]+X(k))%c)
        inicial=alcanzar(largo[0],max(largo)+3*b+e*(c-1))
        for k in range(e):
            previo=inicial
            inicial-=(inicial-largo[k])%c
            if k<=h:
                assert previo==inicial
            ordinarios(k,inicial)
            delta=d+b*inc[k]
            if delta:
                largo[k]+=delta
                marcas[X(k)].add(largo[k])
        if h:
            total.update(inicios_comunes=1)
    fin=(D+X(e-1))%c
    for i in range(1,e-1):
        ajustar(i,fin)
    assert all(fase(i)==fin for i in range(e))
    R=(max(largo)+3*b+c-D+c-1)//c
    D+=R*c
    prisma(b,c,R*(e-1))
    prisma(a,c,R)
    for k in range(e):
        ordinarios(k,D+(e-k-1)*b)
    age=[10**9]*(largo[0]+2)
    hist=[0]*(max(q)+1)
    for x in range(X(e-1),0,-1):
        columna=marcas[x]
        arriba=10**9
        for y in range(largo[0 if x<=a else (x-a-1)//b+1],0,-1):
            arriba=0 if y in columna else 1+min(arriba,age[y])
            hist[arriba]+=1
            age[y]=arriba
    assert sum(hist)==sum(q.values()) and all(t==q[i] for i,t in enumerate(hist))
    total.update(tableros=1, celdas=sum(hist), listas=len(familias))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    total=Counter()
    azar=Random(3130)
    for b,c in [(1,1),(4,1),(4,4),(3,2),(4,3),(6,4),(7,4),(7,5),(8,3),(9,6),(10,4),
                (11,4),(11,7),(12,5),(14,6),(15,4),(17,8),(19,9)]:
        for e in range(2,8 if c<=4 else 6):
            comprobar(azar.choice([1,2,7,b-1 or 1,b+2,2*b+1]),b,c,e,azar,total)
    for i in sorted(total):
        print(i,total[i])
    print('Sin diferencias.')
