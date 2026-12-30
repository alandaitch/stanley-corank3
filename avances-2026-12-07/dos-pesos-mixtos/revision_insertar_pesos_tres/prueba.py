"""Control independiente de Insertar pesos tres. No requiere librerías externas."""
from collections import Counter
from functools import lru_cache
from random import Random
from itertools import combinations

@lru_cache(None)
def partes(n,w):
    if not n:
        return ((),)
    return tuple((i,)+r for i in range(1,min(n,w)+1) for r in partes(n-i,i))

@lru_cache(None)
def alcanzables(g):
    if not g:
        return {(0,0)}
    a = alcanzables(g[1:])
    return {(x+b.count(1),y+b.count(3)) for b in partes(g[0],3) for x,y in a}

def reparto():
    total = si = 0
    for n in range(1,25):
        for g in partes(n,n):
            a=alcanzables(g)
            U=sum(i//3 for i in g)
            p=sum(i>=3 and i%2 for i in g)
            o=sum(i%2 for i in g)
            T=sum(max(j for j in range(i//3+1) if i==1 or (i-j)%2==0) for i in g)
            for z in range(n//3+1):
                minimo=max(o-z,o-p+(z-p)%2,o-p+z-T)
                for x in range((n-3*z)%2,n-3*z+1,2):
                    assert ((x,z) in a)==(z<=U and x>=minimo)
                    total+=1
                    si+=(x,z) in a
    print('Repartos, factibles',total,si)

def tablero(g):
    return {(x,y) for i,n in enumerate(g)
            for x in range(sum(g[:i]),sum(g[:i+1])) for y in range(sum(g[i+1:]))}

def comprobar(g,a,fijo=False):
    # Calcula desde los ceros por sombras sucesivas.
    assert set(a)==tablero(g)
    sombra={p for p,d in a.items() if not d}
    visto=set()
    for j in range(5):
        assert sombra=={p for p,d in a.items() if d==j}
        visto.update(sombra)
        sombra={(x+i,y+k) for x,y in sombra for i,k in ((-1,0),(0,-1)) if x+i>=0 and y+k>=0}-visto
    assert visto==set(a)
    for i,w in enumerate(g):
        x,y=sum(g[:i]),sum(g[i+1:])
        for r in range(w):
            for p in [(x-1,y+r),(x+r,y-1)]:
                if min(p)>=0:
                    assert a[p]<=2
                    assert a[p]!=2 or (i==0 and fijo) or (w-r)%3==0, (p,g)

def aporte(c):
    return Counter(i+j for b in c for i in range(3) for j in range(b))

cambios=Counter()
def insertar(g,a,i,c,fijo):
    previo=Counter(a.values())
    if i==len(g):
        g.append(0)
    for j,w in enumerate(g):
        if j==i:
            continue
        x,y=sum(g[:j]),sum(g[j+1:])
        def pos(s,h):
            return (x+s,y+h) if j<i else (x+h,y+s)
        lista=c[j]
        assert sum(lista)==w
        especial=2 not in lista and (w==2 or (1 in lista and a.get(pos(-1,2))==2))
        if especial:
            assert lista.count(1)>=2
            cambios[w]+=1
        s=0
        for b in sorted(lista,key=(2,1,3).index):
            for l in range(b):
                for h in range(3):
                    punto=pos(s+l,h)
                    assert punto not in a
                    a[punto]=((0,2,1),(2,1,0))[s+l][h] if especial and s+l<2 else b+1-l-h
            s+=b
        previo+=aporte(lista)
    g[i]+=3
    comprobar(g,a,fijo)
    assert Counter(a.values())==previo

def tiras():
    azar=Random(20261229)
    n=0
    for _ in range(420):
        g=[azar.randint(1,6) for j in range(azar.randint(2,5))]
        a={p:0 for p in tablero(g)}
        for j in range(7):
            i=azar.randrange(len(g)+(j<3))
            c=[azar.choice(partes(w,3)) for w in g]
            insertar(g,a,i,c,False)
            n+=1
    assert cambios[2] and sum(cambios.values())>cambios[2]
    print('Inserciones, piezas especiales',n,dict(sorted(cambios.items())))

def serie(linea):
    # Coeficientes del numerador sin descomposición en productos.
    n=sum(linea)
    return Counter({d:(d+1)*(len(linea)-1)-sum(max(0,d+1-w) for w in linea) for d in range(n-1)})

def libre(g,t):
    # g[0]=1 o 0 señala el rayo libre con un unitario o ninguno.
    # Todas las masas de partida provienen de unitarios.
    # Se agrupan t ternas disjuntas fuera del primer rayo,
    # cada una en una transversal con el triple por insertar.
    H=sum(g[1:])
    assert min(g[1:])>=t and len(g)==4 and sum(g)-max(g)>=85
    inicio=0 if g[0] else H-3*t
    reservas=range(inicio,inicio+3*t,3)
    n=sum(i*j for i,j in combinations(g,2))
    a={p:0 for p in tablero(g)}
    assert n==len(a)
    U=n-3*t
    M=t
    S=U+t
    m=extra=0
    for y in reservas:
        if (0,y) not in a:
            extra+=1
            continue
        a[0,y]=1
        if (1,y) not in a:
            m+=1
            assert (0,y+1) in a and y+1 not in reservas
    for y in range(extra):
        assert (3,y) in a
        a[2,y]=1
    h=sum(w%2 for w in g)//2
    assert S>=h+m+1 and S%2==h%2
    comprobar(g,a)
    assert Counter(a.values())==Counter({0:S+M,1:M})
    a={(x+3,y):d for (x,y),d in a.items()}
    nueva=[3]*t+[1]*(H-3*t)
    if not g[0]:
        nueva.reverse()
    y=0
    for c in nueva:
        for x in range(3):
            for z in range(c):
                a[x,y+z]=2-x+c-1-z
        y+=c
    orig=g.copy()
    g[0]+=3
    comprobar(g,a,True)
    # Cálculo por transversales ordinarias, de peso 13 y de peso 1113.
    objetivo=Counter({0:U})
    for v,k in [((1,3),H-3*t),((1,1,1,3),t)]:
        for j,b in serie(v).items():
            objetivo[j]+=b*k
    assert Counter(a.values())==objetivo
    for i in (1,2):
        # Siguientes triples con solo transversales de dos puntos.
        c=[(1,)*v+(3,)*((w-v)//3) for w,v in zip(g,orig)]
        insertar(g,a,i,c,True)
    return m

def margenes():
    # Prueba las desigualdades de (6) en los tres tramos, con e>=2.
    total=0
    for k in range(1,64):
        h=k//2
        for t in range(1,501):
            maxm=t-1 if k==2 else t//max(2,k-1)
            if maxm<1:
                continue
            n=max(t,k-1)
            n+=(n-(k-1))%2
            minimo=n//2+1 if k==1 else (n if k==2 else (n+1)//2)
            minimo+=(minimo-h)%2
            e=2*((maxm+(k==1))//2)
            assert minimo>=e+h
            total+=1
    print("Márgenes",total)

if __name__=="__main__":
    reparto()
    tiras()
    margenes()
    ejemplos=[(0,58,57,57),(0,59,59,59),(1,58,58,58),(1,57,58,58),
              (1,57,57,58),(1,57,57,57),(1,101,102,102)]
    for g in ejemplos:
        print(g,"reservas en el desnivel",libre(list(g),min(g[1:])))
