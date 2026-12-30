"""Control de DTC1. Python 3.10 o posterior, sin -O."""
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


def comprobar(b,c,e,azar,total):
    assert c == 3*gcd(b,c) and 3*(b%c)==2*c
    familias = listas(e,azar)
    # Uno de los simples no reservados tiene altura mayor que b+c.
    base = 2*(b+c)
    D = base
    largo = [base]*e
    marcas = [set() for _ in range(e*b+1)]
    for i in range(1,e+1):
        marcas[i*b].add(base)
    q = Counter()
    def prisma(u,v,veces=1):
        for i in range(u):
            for j in range(v):
                q[i+j]+=veces
    prisma(base,b,e)

    def alcanzar(x,piso):
        return piso+(x-piso)%c

    def ordinarios(i,fin):
        assert fin>=largo[i] and (fin-largo[i])%c==0
        marcas[(i+1)*b].update(range(largo[i]+c,fin+1,c))
        largo[i]=fin

    def fase(i):
        return ((i+1)*b+largo[i])%c

    orden=list(range(e))

    def cambiar(i):
        s=(fase(i)-fase(i+1))%c
        n=(b-s+c-1)//c
        v=n*c+s-b
        if s and i+2<e:
            h=(largo[i+2]-largo[i+1]-1)%c+1
            if h<v:
                k,r=divmod(b,c)
                a=c-r
                previo=(fase(i),fase(i+1),fase(i+2))
                assert previo[1]==previo[2] and h==s==a
                inicial=alcanzar(largo[i+2],max(largo)+3*b)
                nivel=inicial+r
                bases=[nivel+b+s-c,nivel,inicial]
                cimas=[nivel+b+c,nivel+b+c+a,nivel+c+2*a]
                for j in range(e):
                    if i<=j<=i+2:
                        ordinarios(j,bases[j-i])
                        largo[j]=cimas[j-i]
                        marcas[(j+1)*b].add(largo[j])
                    else:
                        ordinarios(j,alcanzar(largo[j],max(cimas)))
                marcas[(i+1)*b+s].add(nivel+b)
                for j in range(1,k+1):
                    marcas[(i+1)*b+j*c].add(nivel+b+a-(j-1)*c)
                marcas[(i+3)*b].add(nivel+a)
                marcas[(i+3)*b-r].add(nivel+a+c)
                assert previo==(fase(i+2),fase(i),fase(i+1))
                orden[i],orden[i+1],orden[i+2]=orden[i+1],orden[i+2],orden[i]
                total.update(diagonales=1)
                cambiar(i+1)
                return
        orden[i],orden[i+1]=orden[i+1],orden[i]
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
        marcas[(i+1)*b].add(largo[i])
        marcas[(i+2)*b].add(largo[i+1])
        for j in range(n):
            marcas[(i+1)*b+s+j*c].add(inicial+b)
        assert anterior==(fase(i+1),fase(i))
        total.update(intercambios=1)

    for d,L in familias:
        D+=d
        inc=[0]*e
        for grupo in L:
            for j in grupo:
                inc[j]=sum(x>j for x in grupo)
            masa=d
            for j in grupo:
                prisma(b,masa)
                masa+=b
        if d:
            prisma(b,d,e-sum(map(len,L)))
        destino=list(range(e))
        azar.shuffle(destino)
        destino.sort(key=inc.__getitem__)
        for i,exterior in enumerate(destino):
            for w in range(orden.index(exterior)-1,i-1,-1):
                cambiar(w)
        assert orden==destino
        inicial=max(largo)+3*b
        for k in reversed(range(e)):
            inicial=alcanzar(largo[k],inicial)
            ordinarios(k,inicial)
            h=d+b*inc[orden[k]]
            if h:
                largo[k]+=h
                marcas[(k+1)*b].add(largo[k])
    R=(max(largo)+3*b+c-D+c-1)//c
    D+=R*c
    prisma(b,c,R*e)
    for k in range(e):
        ordinarios(k,D+(e-k-1)*b)
    age=[10**9]*(largo[0]+2)
    hist=[0]*(max(q)+1)
    for x in range(e*b,0,-1):
        columna=marcas[x]
        arriba=10**9
        for y in range(largo[(x-1)//b],0,-1):
            arriba=0 if y in columna else 1+min(arriba,age[y])
            hist[arriba]+=1
            age[y]=arriba
    assert sum(hist)==sum(q.values()) and all(t==q[i] for i,t in enumerate(hist))
    total.update(tableros=1, celdas=sum(hist), listas=len(familias))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    total=Counter()
    azar=Random(3139)
    for b,c in [(5,3),(8,3),(11,3),(14,3),(17,3),(20,3),(10,6),(16,6),(22,6),(15,9)]:
        for e in range(1,8):
            comprobar(b,c,e,azar,total)
    for i in sorted(total):
        print(i,total[i])
    print('Sin diferencias.')
