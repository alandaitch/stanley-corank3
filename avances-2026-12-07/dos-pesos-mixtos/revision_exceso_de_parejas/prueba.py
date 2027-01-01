"""Exceso de parejas. Control independiente de repartos y de ideales."""
from itertools import accumulate, combinations
from collections import Counter
from math import comb

def refinar(pre,nueva,impar):
    # Cada parte larga de llegada se asigna a una parte distinta de salida.
    slots=[[] for _ in pre]
    libres=list(pre)
    for i,w in zip(sorted(range(len(pre)),key=lambda j:(-(pre[j]%2) if impar else 0,-pre[j])),
                   sorted((p for p in nueva if p>=3),reverse=True)):
        slots[i].append(w)
        libres[i]-=w
        assert libres[i]>=0
    d=nueva.count(2)
    for i,h in enumerate(libres):
        p=min(d,h//2)
        slots[i].extend([2]*p+[1]*(h-2*p))
        d-=p
    res=sum(slots,[])
    assert sorted(nueva)==sorted(res), (pre,nueva,res)
    assert set(accumulate(pre))<=set(accumulate(res))
    return res

def asignar(s,u,t,B,q):
    # Cada fila se etiqueta con cero para peso a y uno para peso a+b.
    X,Y=[],[]
    R=sum(q)
    if u==1:
        L=2*B-s
        m=next(i+1 for i,v in enumerate(accumulate(q)) if v>=L)
        m=max(m,(len(q)+1)//2)
        largas=[[x+2 for x in q[:m]]]
        arriba=[x+1 for x in q[m:]]
    elif s%2:
        o=[x for x in q if x%2]
        largas=[[x+2 for x in q if x%2==0]]+[[] for _ in range(u-1)]
        for i,x in enumerate(o[:u]):
            largas[i].append(x+2)
        arriba=[2]*(len(o)-u)
    else:
        largas=[[x+2 for x in q if x>=2]]+[[] for _ in range(u-1)]
        l=q.count(1)
        if l<=1:
            x=int(l==1 and sum(largas[0])+3>s)
        else:
            x=max(j for j in range(2,l+1,2) if 3*j<=s and 3*j>=l)
        largas[0].extend([3]*(l-x))
        largas[1].extend([3]*x)
        assert sum(sum(a)%2 for a in largas)<=1
        arriba=[]
    assert sum(arriba)<=s
    dosis=B-sum(v-1 for p in largas for v in p)
    assert dosis>=0
    menores=[]
    for p in largas:
        h=s-sum(p)
        assert h>=0
        n=min(h//2,dosis)
        dosis-=n
        menores.append((0,sorted(p+[2]*n+[1]*(h-2*n))))
    assert not dosis
    altos=[(1,sorted(arriba+[1]*(s-sum(arriba))))]+[(1,[1]*s)]*(t-1)
    if u==1:
        Y=menores+altos
    elif s%2:
        X,Y=altos,menores
    else:
        X=[menores[1]]
        Y=menores[:1]+altos+menores[2:]
    return X,Y

def ordenar(s,u,t,B,q):
    X,Y=asignar(s,u,t,B,q)
    for lista in (X,Y):
        for i in range(1,len(lista)):
            tipo,pre=lista[i-1]
            flag,fila=lista[i]
            if tipo==1 and flag==0:
                assert max(fila)<=2
            else:
                lista[i]=(flag,refinar(pre,fila,u>=2))
    assert len(X)+len(Y)==u+t
    assert all(sum(v)==s for _,v in X+Y)
    assert sum(w-1 for i,v in X+Y if not i for w in v)==B
    assert sorted((w-2+i for i,v in X+Y for w in v if w>2-i),reverse=True)==q
    return X,Y

def listas(k,m):
    if k==0:
        yield []
    else:
        for x in range(1,min(m,k)+1):
            for v in listas(k-x,x):
                yield [x]+v

def barrido():
    cuenta=Counter()
    pares=0
    for s in range(6,35):
        for R in range(1,s//2+1):
            for q in listas(R,R):
                pares+=1
                o=sum(x%2 for x in q)
                for u in range(1,8):
                    for B in range(u*(s//2)+1,(u*s+R)//2+1):
                        J=u*s-2*B+R
                        if J<max(0,u*(s%2)-o):
                            continue
                        if u==1:
                            L=2*B-s
                            i=next(j+1 for j,v in enumerate(accumulate(q)) if v>=L)
                            if L+i>B:
                                continue
                            clave=1
                        elif s%2==0:
                            clave=2
                        elif o<=u:
                            clave=3
                        elif o-u<=min(q.count(1),J):
                            clave=4
                        else:
                            continue
                        ordenar(s,u,1,B,q)
                        cuenta[clave]+=1
    print("pares de tamaño y lista",pares)
    print("ramas",sorted(cuenta.items()),"suma",sum(cuenta.values()))

def geometria(n,largas):
    todas = set(combinations(range(n),2))
    rectas = []
    for r in largas:
        if len(r)<3:
            continue
        assert len(set(r))==len(r) and min(r)>=0 and max(r)<n
        rectas.append(tuple(sorted(r)))
        for e in combinations(rectas[-1],2):
            todas.remove(e)
    return rectas+sorted(todas)

def truncado(pesos,rectas):
    # Extraer el h de la geometría inicial por las rectas y el número de incidencias.
    n = sum(pesos)
    col = Counter({0:1})
    f = Counter()
    for L in rectas:
        col[n-sum(pesos[i] for i in L)]-=1
        f.update(L)
    for i,x in enumerate(pesos):
        col[n-x]+=f[i]-1
    return [sum(z*comb(j-e+2,2) for e,z in col.items() if e<=j) for j in range(n-2)]

def comprobar(H,m):
    # H[x,y] es la cantidad de monomios presentes en la columna.
    pol = Counter()
    for (x,y),h in H.items():
        assert h>0 and x>=0 and y>=0
        if x: assert h<=H[x-1,y]
        if y: assert h<=H[x,y-1]
        if h>max(H.get((x+1,y),0),H.get((x,y+1),0)):
            assert x+y+h-1==m-3
        pol[x+y]+=1
        pol[x+y+h]-=1
    s = 0
    coefs = []
    for j in range(max(0,m-2)):
        s+=pol[j]
        coefs.append(s)
    assert sum(coefs)==sum(H.values())
    return coefs

def simple(d,g,visible,libres,rectas):
    if d<=2 or any(len(r)==d for r in rectas):
        return {}
    # Se usan órdenes crecientes de las dos listas en las muestras.
    gen = []
    if g>=3:
        gen.append((0,0,d-g))
    margenes = []
    for eje,v in enumerate(visible):
        z = g
        margenes.append(max([0]+[k-2 for k in v]))
        for k in v:
            if k>=3:
                gen.append((0,z,d-z-k) if eje==0 else (z,0,d-z-k))
            z+=k
        assert z==d
    x = margenes[0]
    if d==7 and libres==[3]*7:
        gen.extend([(0,0,4),(2,0,2)])
        libres=libres[:-2]
    for k in libres:
        gen.append((x,d-k-x,0))
        x+=k-2
    assert sorted(d-sum(a) for a in gen)==sorted(len(r) for r in rectas if len(r)>=3)
    assert all(min(a)>=0 for a in gen)
    H = Counter()
    for x in range(d-2):
        for y in range(d-2-x):
            for z in range(d-2-x-y):
                usados = sum(i<=x and j<=y and k<=z for i,j,k in gen)
                assert usados<=1
                if not usados:
                    H[x,y]+=1
    pol=comprobar(H,d)
    assert all(a==comb(j+2,2)-sum(comb(j-d+len(r)+2,2) for r in rectas if j>=d-len(r))
               for j,a in enumerate(pol))
    return H

def insertar(H,eje,c,partes,total):
    escalera = {}
    t = 0
    for a in partes:
        for i in range(t,t+a):
            if t+a<total:
                escalera[i]=total-t-a
        t+=a
    assert total==t
    nuevo = {}
    for (x,y),h in H.items():
        assert escalera.get(y if eje==0 else x,0)>=h
        nuevo[(x+c,y) if eje==0 else (x,y+c)]=h
    for k,h in escalera.items():
        for i in range(c):
            nuevo[(i,k) if eje==0 else (k,i)]=h
    comprobar(nuevo,total+c)
    return nuevo

def casos():
    yield 6,[],[[[0,4]]],[[[0,1,2,3],[4,5]]]
    yield 7,[],[[[0,3,5]]],[[[0,1,2],[3,4],[5,6]]]
    plantilla=[[[0,1,2],[3,4],[5,6]],[[0,3,5],[1,4],[2,6]]]
    yield 7,[[0,6]],[[],[]],plantilla
    yield 7,[],[[[1,6]]],plantilla
    yield 8,[],[[[0,5],[1,6]]],[[[0,1,2,3],[4,5],[6,7]],[[0,4],[1,5],[2,6],[3,7]]]
    yield 10,[],[[[1,7]]],[[[0,1,2,3],[4,5],[6,7],[8,9]],[[0,4,6,8],[1,5],[2,7],[3,9]]]
    yield 8,[],[[]],[[[0,1,2],[3,4,5],[6,7]],[[0,3,6],[1,4,7],[2,5]]]

def ideal(caso,a,b,p,g):
    s,P,T,U=caso
    t,u=len(T),len(U)
    d=s+g
    B=sum(len(r)-1 for v in U for r in v)
    q=sorted([len(r)-2 for v in U for r in v if len(r)>2]+[len(r)-1 for v in T for r in v],reverse=True)
    assert sum(len(r)-1 for r in P)+2*sum(q)<=s and B>u*(s//2)
    X,Y=ordenar(s,u,t,B,q)
    if X:
        assert p>=b*(max(X[0][1])-1)
    pesos=[b]*d+[p]+[a+b]*t+[a]*u
    A=list(range(s,len(pesos)))
    inicial=geometria(len(pesos),[A]+[r+[d+i] for i,fila in enumerate([P]+T+U) for r in fila])
    objetivo=truncado(pesos,inicial)
    fila=sorted([len(r) for r in P]+[1]*(s-sum(map(len,P))))
    vis = [fila,Y[0][1]]
    libres=[w for i,v in X+Y[1:] for w in v if w>=3]
    # Lista numérica de longitudes, sin asignar puntos a las rectas.
    largos=[k for v in vis for k in v if k>=3]+libres+([g] if g>=3 else [])
    resto=comb(d,2)-sum(comb(w,2) for w in largos)
    assert resto>=0 and all(j+k<=d+1 for j,k in combinations(largos,2))
    # Comprobar por coeficientes el núcleo simple.
    H=simple(d,g,vis,libres,[range(k) for k in largos])
    H={(b*x+i,b*y+j):b*h for (x,y),h in H.items() for i in range(b) for j in range(b)}
    comprobar(H,b*d)
    v=0
    for eje,lista in enumerate(([(-1,fila)]+X,Y)):
        for flag,vista in lista:
            c=p if flag<0 else a+b*flag
            grupo=b*g+v
            H=insertar(H,eje,c,([grupo] if grupo else [])+[b*j for j in vista],b*d+v)
            v+=c
    assert comprobar(H,sum(pesos))==objetivo
    return len(objetivo)

if __name__=="__main__":
    n=total=0
    for idx,caso in enumerate(casos()):
        for a,b in ((1,2),(2,2),(4,3)):
            for g in (0,1,3):
                p=1 if idx<3 else b if idx==3 else 2*b
                total+=ideal(caso,a,b,p,g)
                n+=1
    print("ideales",n,"coeficientes",total)
    barrido()
