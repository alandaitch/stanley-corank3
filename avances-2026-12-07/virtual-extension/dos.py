"""Dos soportes prescritos. Ningún humano revisó este código."""
from random import Random
import signal
from tabla import tabla, verificar, completar


def huecos(p,X,Y,U):
    X,Y=set(X),set(Y)
    comunes=X&Y
    assert len(X)==len(Y) and len(comunes)>=2 and U not in X|Y and X!=Y
    def tipo(j):return int(j in Y-X)
    def destino(j):return int(j is not None)
    minimo=min(Y,key=lambda j:(p[j],j))
    pareja=min(j for j in Y if tipo(j)!=tipo(minimo))
    doble=(minimo,pareja)
    marcas=[doble]+[(j,) for j in sorted(Y-set(doble))]
    interior=sorted(X-Y)+[U]+[None]*(len(comunes)-2)
    marcas.sort(key=lambda q:sum(p[j] for j in q))
    interior.sort(key=lambda i:p[i] if i is not None else 0,reverse=True)
    pares=list(zip(marcas,interior))
    d=next(i for i,(q,z) in enumerate(pares) if len(q)==2)
    k=interior.index(U)
    aristas={(a,b):[] for a in range(2) for b in range(2)}
    for i,((s,*_),z) in enumerate(pares):
        if i not in (k,d):
            aristas[tipo(s),destino(z)].append((s,z))
    izq=0 if k==d else tipo(pares[k][0][0])
    ini=0 if k==d else destino(interior[d])
    fin=1-ini
    A,B,C,D=[aristas[j] for j in [(0,0),(0,1),(1,0),(1,1)]]
    assert len(B)-len(C)==izq+fin
    caminos=[A[:],[]]
    for c in C:
        caminos[0].append(B.pop())
        caminos[0].extend(D)
        D.clear()
        caminos[0].append(c)
    for j,val in enumerate((izq,fin)):
        if val:
            caminos[j].append(B.pop())
            caminos[j].extend(D)
            D.clear()
    assert not B and (not D or d!=k)
    # Cada par es un grupo de marcas y una columna interior, quizá ficticia.
    sec=[((s,),z) for s,z in caminos[0]]
    if d!=k:
        sec.append(pares[k])
        sec.extend(((s,),z) for s,z in D)
    sec.append((tuple(sorted(doble,key=lambda j:tipo(j)!=ini)),interior[d]))
    sec.extend(((s,),z) for s,z in reversed(caminos[1]))
    ys=[s for q,z in sec for s in q]
    grupos=[list(q)+([z] if z is not None else []) for q,z in sec]
    extras=[[z] if z is not None else [] for q,z in sec]
    cargas=[sum(p[j] for j in q) for q in grupos]
    for j in sorted(set(range(len(p)))-X-Y-{U}):
        k=min(range(len(cargas)),key=cargas.__getitem__)
        cargas[k]+=p[j]
        grupos[k].append(j)
        extras[k].append(j)
    orden=[ys[0]]
    for i,g in enumerate(extras):
        orden+=g+[ys[i+1]]
    assert max(cargas)-min(cargas)<=len(X)//2
    for i,g in enumerate(grupos):
        assert set(g)<=set(extras[i]+ys[i:i+2])
    return orden,grupos


def construir(p,X,Y,U):
    X,Y=set(X),set(Y)
    if X==Y:
        orden,filas,_=tabla(p,Y)
    else:
        orden,grupos=huecos(p,X,Y,U)
        orden,filas,_=completar(p,Y,orden,grupos)
    verificar(p,Y,orden,filas)
    assert U not in X|Y
    saldo=0
    for i,j in enumerate(orden):
        saldo+=int(j in X)-int(j in Y)
        assert saldo in ((0,1) if i<orden.index(U) else (-1,0))
    return orden,filas


def pruebas():
    rng=Random(208)
    num=0
    for m in range(2,21):
        for c in range(2,m+1):
            for _ in range(6):
                p=[0]*(2*m-c+1)
                resto=m*(m-1)//2
                while resto:
                    t=rng.randint(1,min(resto,m//2))
                    p.append(t)
                    resto-=t
                rng.shuffle(p)
                X=set(range(m))
                Y=set(range(c))|set(range(m,2*m-c))
                U=2*m-c
                construir(p,X,Y,U)
                num+=1
    print("Tablas:",num)


if __name__=='__main__':
    signal.alarm(65)
    pruebas()
