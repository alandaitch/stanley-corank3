"""Canje de rayos. Control independiente con alturas en la dirección Z."""
from collections import Counter
from itertools import combinations, product
from math import comb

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
    assert comprobar(H,d)==truncado([1]*d,rectas)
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

def investigar(caso,a,b,p):
    s,g,P,T,U,libres=caso
    u,t=len(U),len(T)
    d = s+g
    # Los elementos de P,T,U son únicamente las partes no triviales.
    datos = [P]+T+U
    for fila in datos:
        todos = [i for grupo in fila for i in grupo]
        assert len(set(todos))==len(todos)
        assert all(0<=i<s for i in todos)
        assert all(len(grupo)>=2 for grupo in fila)
    pp = sum(len(r)-1 for r in P)
    D = sum(len(r)-1 for fila in T for r in fila)
    R = sum(len(r)-2 for fila in U for r in fila)
    B = sum(len(r)-1 for fila in U for r in fila)
    assert pp+2*D+2*R+sum(len(r)-2 for r in libres)<=s
    assert B<=u*(s//2)
    pesos = [b]*d+[p]+[a+b]*t+[a]*u
    A = list(range(s,len(pesos)))
    nuevas = [r+[d+i] for i,fila in enumerate(datos) for r in fila]
    rectas = geometria(len(pesos),[A]+nuevas+libres)
    objetivo = truncado(pesos,rectas)
    # Acortar en los ordinarios, reteniendo un subconjunto de cada recta.
    largas = [r[:-1] for fila in U for r in fila if len(r)>2]
    largas += [r for fila in [P]+T for r in fila]
    core = geometria(d,[list(range(s,d))]+largas+libres)
    def completar(n):
        return sorted(n+[1]*(s-sum(n)))
    filas = [completar([len(r) for r in P])]
    filas.append(completar([len(r) for fila in T for r in fila]+
                            [len(r)-1 for fila in U for r in fila if len(r)>2]))
    filas.extend([[1]*s for _ in range(t-1)])
    for _ in range(u):
        cantidad=min(B,s//2)
        B-=cantidad
        filas.append(completar([2]*cantidad))
    assert B==0 and len(filas)==1+u+t
    H = simple(d,g,filas[:2],[len(r) for r in libres],core)
    vacio = not H
    H = {(b*x+i,b*y+j):b*h for (x,y),h in H.items() for i in range(b) for j in range(b)}
    comprobar(H,b*d)
    v = 0
    for idx,(fila,c) in enumerate(zip(filas,pesos[d:])):
        inicial=b*g+v
        partes=([inicial] if inicial else [])+[b*r for r in fila]
        H=insertar(H,int(idx>0),c,partes,b*d+v)
        v+=c
    assert comprobar(H,sum(pesos))==objetivo
    return vacio,len(objetivo)

def casos():
    yield (1,0,[],[[]],[[]],[])
    yield (2,0,[[0,1]],[[]],[[]],[])
    yield (2,0,[],[[[0,1]]],[[]],[])
    yield (1,1,[],[[]],[[]],[])
    yield (4,0,[[0,1,2,3]],[[]],[[]],[])
    yield (4,0,[],[[]],[[[0,1,2,3]],[]],[])
    yield (3,0,[],[[]],[[[0,1,2]],[]],[])
    yield (5,0,[[2,3,4]],[[]],[[[0,1,2]]],[])
    yield (8,1,[[0,4,6]],[[[2,3]]],[[[0,1,2]],[[3,4,5]]],[])
    yield (8,1,[[4,5]],[[[3,4]]],[[[0,1,2,3]]],[[2,5,6]])
    yield (12,3,[[9,10,11]],[[[5,6]],[[7,8]]],[[[0,1,2,3,4]]],[])
    fano = [[x-1,y-1,(x^y)-1] for x in range(1,8) for y in range(x+1,8) if y<(x^y)]
    yield (7,0,[],[[],[]],[],fano)
    for k in range(3,11):
        for g in (0,1,3):
            yield (2*(k-1),g,[],[[]],[[list(range(k))]],[])

def polinomios():
    total=0
    for a,b,k in product(range(1,9),range(1,9),range(3,16)):
        dif=Counter()
        for signo,peso,lista in [(1,a,[2]*(k-1)),(-1,a,[k]+[1]*(k-2)),
                                 (1,a+b,[k-1]),(-1,a+b,[1]*(k-1))]:
            for j in lista:
                dif[peso+b*j]-=signo
                dif[peso]+=signo
                dif[b*j]+=signo
                dif[0]-=signo
                # Pérdida o ganancia de una recta en el núcleo.
                if j>=2:
                    dif[b*j]-=signo
                    dif[b]+=j*signo
                    dif[0]-=(j-1)*signo
        assert not any(dif.values())
        total+=1
    print("identidades de canje",total)

def transiciones():
    def cortes(s):
        if s==0:
            yield []
        else:
            for k in range(1,min(s,2)+1):
                for cola in cortes(s-k):
                    yield [k]+cola
    total=0
    for a,b,s in product((1,2,5,17),(2,3,5),range(1,12)):
        for fila in cortes(s):
            v=4
            llegada=[v+a+b+b*sum(fila[:i]) for i in range(len(fila))]
            for j in range(s):
                t=v+b*j
                assert any(t<=z<=t+a+b for z in llegada)
                total+=1
    print("cortes de transición",total)

if __name__=="__main__":
    polinomios()
    transiciones()
    totales = Counter()
    for caso in casos():
        for b in (2,3,4):
            for a,p in [(1,1),(b,b),(b+1,2*b+1)]:
                vacio,l=investigar(caso,a,b,p)
                totales["vacíos" if vacio else "positivos"]+=1
                totales["coeficientes"]+=l
    for nombre,n in totales.items():
        print(nombre,n)
