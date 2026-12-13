"""Control de PILA_ARCOIRIS. Ningún humano revisó este código."""
from collections import Counter
from signal import alarm

from control import completar, exigir, pieza, pg, ag
from control_arco import cadenas
from control_reduccion_pesos import probar, alturas


def inicial(m,n,a,b,ls,tot):
    # Cada parte de V es (índice de cadena, tamaño). Una letra de U es (None, 0).
    k,C = cadenas(n,ls) if ls and max(ls)<n else (0,[])
    K = n-k
    bloques = []
    if k:
        juntas = [(i,1+len(c)) for i,c in enumerate(C) if k in c]
        if juntas:
            J = sorted(ls,reverse=True)[1]-2
            exigir(sum(t for _,t in juntas)<=K+J-1,'persistentes',k,K,C)
            bloques.append(juntas)
        tot['con persistentes'] += bool(juntas)
        tot['varias persistentes'] += len(juntas)>=2
        bloques.extend([[(i,1+len(c))] for i,c in enumerate(C) if k not in c])
        libres = n-1-sum(1+len(c) for c in C)
        exigir(libres>=0,'ocupación')
        bloques.extend([[(None,1)]]*libres)
    elif n>1:
        bloques.append([(None,n-1)])
    h = 1+b//a
    c = a+b
    letra = [(None,0)]
    falta = min(m,n-1)
    fila,P = [],[]
    for bloque in bloques:
        l = sum(t for _,t in bloque)
        u = min(falta,l,2*h-1)
        falta -= u
        p = min(h,u)
        q = u-p
        fila += letra*p+bloque+letra*q
        P += [c]*p+[b]*(l-u)+[c]*q
    exigir(not falta,'criterio',m,n,a,b,bloques)
    if m>=n:
        fila += letra*(m-n+1)
        P += [c]+[a]*(m-n)
    else:
        P += [b]
    exigir(sum(P)==m*a+n*b and P.count(c)==min(m,n),'parejas')
    return fila,P,k,C


def paso(fila,s,k,C,n,m):
    if s>=k:
        # En el primer paso fuera de D' se cuentan las letras antes del primer ladrillo.
        # Si k=0, la única parte de V ya viene fijada por la construcción inicial.
        p = next((j for j,(_,t) in enumerate(fila) if t>1),0)
        r = sum(t==0 for _,t in fila[:p])
        medio = [(None,n-s-1)] if n-s>1 else []
        return [(None,0)]*r+medio+[(None,0)]*(m-r)
    afectados = [j for j,(i,t) in enumerate(fila) if i is not None and s in C[i]]
    if not afectados:
        nueva = fila.copy()
        nueva.remove((None,1))
        return nueva
    nueva = []
    for j,(i,t) in enumerate(fila):
        if j not in afectados:
            nueva.append((i,t))
        else:
            nueva.append((i if t>2 else None,t-1))
            if j!=afectados[-1]:
                nueva.append((None,1))
    return nueva


def construir(m,n,a,b,L,tot):
    V = set(range(m,m+n))
    ls = [len(V & F) for F in L if len(V & F)>=2]
    fila,P,k,C = inicial(m,n,a,b,ls,tot)
    G = {(x+n*b,y,z) for x,y,z in pieza(set(range(m)),L,a)}
    anterior = alturas(P)
    for s in range(1,n+1):
        partes = [t*b if t else a for _,t in fila]
        exigir(sum(partes)==m*a+(n-s)*b,'masa')
        actual = alturas(partes)
        exigir(all(t<=v for t,v in zip(actual,anterior)),'inclusión',s,partes)
        G.update((x,y,z) for z,t in enumerate(actual) for y in range(t)
                 for x in range((s-1)*b,s*b))
        anterior = actual
        if s<n:
            fila = paso(fila,s,k,C,n,m)
    return G,P


def geometria(m,n,d,tipo,R):
    U = list(range(m))
    V = list(range(m,m+n))
    Q = list(range(m+n,m+n+d))
    bloques = []
    if m>=4:
        bloques.append(U[:3])
    if d>=4:
        bloques.append(Q[:d-1])
    if tipo=='colineal':
        if n>1:
            bloques.append(V)
    elif tipo=='haz':
        bloques.append(V[:-1])
    elif tipo=='proyectivo' or tipo=='afín':
        puntos,rectas,_ = pg(2 if n==7 else 3) if tipo=='proyectivo' else ag(3,2)
        renombre = dict(zip(puntos,V))
        bloques.extend([[renombre[x] for x in f] for f in rectas])
    elif tipo=='cíclico':
        especial = {V[i] for i in [0,1,2,4,7]}
        bloques.append(especial)
        for base in [(0,1,4),(0,2,7)]:
            for j in range(13):
                F = {V[(j+i)%13] for i in base}
                if len(F & especial)<2:
                    bloques.append(F)
    elif tipo=='dos largas':
        bloques.extend([V[:5],V[4:8]])
    X,Y = (U,V) if m<=n else (V,U)
    ternas = [(x,Y[(i+j)%len(Y)],q) for j,q in enumerate(Q) for i,x in enumerate(X)]
    bloques.extend(ternas[:R])
    return completar(U+V+Q,bloques)


def ejemplo(m,n,d,a,b,A,tipo,R,tot):
    L = geometria(m,n,d,tipo,R)
    gt,P = construir(m,n,a,b,L,tot)
    perfiles = []
    for j in range(d):
        r = min(min(m,n),max(R-(d-1-j)*min(m,n),0))
        perfil = []
        for v in P:
            if v==a+b and not r:
                perfil.extend([a,b])
            else:
                perfil.append(v)
                r -= int(v==a+b)
        perfiles.append(perfil)
    pesos = dict(enumerate([a]*m+[b]*n))
    probar(tipo,pesos,A,L,perfiles,gt,tot)
    tot['ejemplos'] += 1
    tot['red completa'] += m==n==d and R==m*n
    tot['peso superior menor'] += A<a


if __name__=='__main__':
    alarm(90)
    tot = Counter()
    casos = [(7,7,7,4,5,2,'proyectivo'),(4,7,5,2,3,4,'proyectivo'),
             (8,7,4,2,2,3,'proyectivo'),(9,9,9,2,3,1,'afín'),
             (5,13,4,1,2,3,'proyectivo'),(13,13,5,1,2,1,'proyectivo'),
             (8,13,4,1,2,3,'cíclico'),(4,8,3,2,3,4,'haz'),(8,8,8,3,4,2,'haz'),
             (7,8,5,2,4,1,'dos largas'),(6,6,6,4,5,7,'uniforme'),
             (3,3,3,2,3,1,'colineal'),(3,8,4,2,3,1,'colineal'),
             (1,4,3,2,4,1,'colineal'),(5,1,3,1,3,4,'colineal')]
    for m,n,d,a,b,A,tipo in casos:
        top = d*min(m,n)
        for R in sorted(set([0,1,top-1,top])):
            ejemplo(m,n,d,a,b,A,tipo,R,tot)
    print(dict(tot))
