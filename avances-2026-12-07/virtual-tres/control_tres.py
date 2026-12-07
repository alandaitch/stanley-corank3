"""Control por ideales completos de las dos paredes de TRES.
Codex. Ningún humano revisó este código. Ejecutar sin -O.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random
from signal import alarm
from control_marcas import directo


@lru_cache(None)
def resolver(m, primero, ultimo, tipos):
    # El estado es el vector de sumas prefijas en las m filas.
    # No se forman huecos. Se intenta cada tipo de columna y cada
    # subconjunto de filas compatible con la carga y el entrelazado.
    n=m-1
    destino=tuple(m-i-int(i<=ultimo) for i in range(m))
    ini=tuple(int(i<=primero) for i in range(m))
    @lru_cache(None)
    def buscar(u,resto):
        if not resto:
            return () if u==destino else None
        for j,(marca,p) in enumerate(resto):
            if j and resto[j-1]==resto[j]:
                continue
            if u[0]+marca>destino[0]:
                continue
            for filas in combinations(range(1,m),p):
                v=list(u)
                v[0]+=marca
                for i in filas:v[i]+=1
                if any(x-y not in (0,1) for x,y in zip(v,v[1:])):
                    continue
                if any(not 0<=d-x<len(resto) for d,x in zip(destino,v)):
                    continue
                sig=buscar(tuple(v),resto[:j]+resto[j+1:])
                if sig is not None:
                    return ((marca,p,filas),)+sig
        return None
    r=buscar(ini,tipos)
    assert r is not None,(m,primero,ultimo,tipos)
    return r


def tabla(m,h1,h2,cols,p,marcas):
    tipo={j:(int(j in marcas),p[j]) for j in cols if j not in (h1,h2)}
    activos=tuple(sorted((v for v in tipo.values() if any(v)),reverse=True))
    r=resolver(m,p[h1],p[h2],activos)
    mapa={h1:tuple(range(1,p[h1]+1))}
    for a,b,filas in r:
        j=next(j for j,v in tipo.items() if v==(a,b))
        mapa[j]=filas
        del tipo[j]
    mapa.update((j,()) for j in tipo)
    mapa[h2]=tuple(range(1,p[h2]+1))
    filas=[set(marcas)]+[{j for j,v in mapa.items() if i in v} for i in range(1,m+1)]
    assert [len(f) for f in filas]==list(range(m,-1,-1))
    assert all(sum(j in f for f in filas[1:])==p[j] for j in mapa)
    for u,v in zip(filas,filas[1:]):
        dif=0
        for j in mapa:
            dif+=(j in u)-(j in v)
            assert dif in (0,1)
    return list(mapa),filas[1:]


def muestra(m,k,modo,larga,A,B,semilla,doble=False):
    # V=m-k y W=0. Las posiciones de A son 0,1,2.
    rng=Random(semilla)
    v=m-k
    g=[]
    pares={}
    def nuevo(peso=1):
        g.append(peso)
        return len(g)-1
    def unir(j,x,y):
        xy=tuple(sorted((x,y)))
        assert xy not in pares
        assert all(set(uv).isdisjoint(xy) for uv,h in pares.items() if h==j)
        pares[xy]=j
    for i in range(v):
        j=nuevo()
        unir(j,2 if doble and i==1 else 0,3+i)
        unir(j,1,3+(i+1)%m)
    h1=0 if k==0 else nuevo()
    if k:
        if doble and not larga:
            unir(h1,1,3)
            unir(h1,0,2)
        else:
            unir(h1,2,3)
    h2=next((j for j in range(v) if j!=h1),None)
    e,f=nuevo(),nuevo()
    if doble:
        unir(e,0,4)
        unir(e,1,2)
    else:
        unir(e,2,4)
    unir(f,2,5)
    unir(f,0,1)
    izq,der=[e],[f]
    if larga or doble:
        w=nuevo()
        unir(w,2,6)
        izq.insert(0,w)
        if k and larga:
            z=nuevo()
            if doble:
                unir(z,1,3)
                unir(z,0,2)
            else:
                unir(z,0,3+v)
                unir(z,1,2)
            der.insert(0,z)
    P=(m-1)//2 if k else m//2-1
    Q=P-1
    # Cada emparejamiento BB requerido se elige sobre vértices libres.
    def reservar(j,cantidad):
        ocupados={x for uv,h in pares.items() if h==j for x in uv}
        candidatos=sorted(set(range(3,3+m))-ocupados)
        for _ in range(1000):
            rng.shuffle(candidatos)
            lote=[tuple(sorted(candidatos[i:i+2])) for i in range(0,2*cantidad,2)]
            if all(uv not in pares for uv in lote):
                for x,y in lote:unir(j,x,y)
                return
        raise ArithmeticError((m,k,modo,j))
    reservar(h1,P)
    reservar(e,P)
    reservar(f,Q)
    if doble:reservar(w,P)
    if h2 is not None:reservar(h2,Q-1)
    restantes=[xy for xy in combinations(range(3,3+m),2) if xy not in pares]
    rng.shuffle(restantes)
    libres=0 if modo!='libre' else Q+1
    donantes=[]
    for xy in restantes[libres:]:
        j=nuevo(B+1 if modo=='pesado' and not donantes else rng.randint(1,B-1))
        unir(j,*xy)
        donantes.append(j)
    # Se alojan las AA restantes cuando es posible, incluida la del donante.
    for xy in ((0,2),(1,2)):
        if xy not in pares and donantes:
            unir(donantes.pop(0),*xy)
    return g,pares,izq,der,h1,h2


def soporte_corto(pesado,B):
    # En 12 ordinarios una factorización del completo deja tres
    # emparejamientos que se reparten entre cuatro columnas de cargas
    # 5,5,4,4. El total restante está en ocho perfectos, de carga 6.
    m=12
    roundrobin=[[(i,11)]+[((i-j)%11,(i+j)%11) for j in range(1,6)] for i in range(11)]
    escogidos=next(([u],[v],list(w)) for u in roundrobin[0] for v in roundrobin[1]
                   for w in combinations(roundrobin[2],2)
                   if len(set(u+v+sum(w,())))==8 and set(u)!=set(v))
    # h1, E y F reciben las tres partes grandes. Las cuatro aristas
    # extraídas van a h2, el primero de los once puntos de tipo 2.
    h1,e,f,h2=11,12,13,0
    g=[1]*22
    if pesado:g[14]=B+1
    pares={}
    for i,matching in enumerate(roundrobin):
        for x,y in matching:
            j=(h2 if (x,y) in escogidos[i] else (h1,e,f)[i]) if i<3 else i+11
            pares[tuple(sorted((x+3,y+3)))]=j
    for j,lista in zip((h1,e,f),escogidos):pares[2,lista[0][0]+3]=j
    pares[0,1]=f
    disp=sorted(set(range(3,15))-{x for uv,j in pares.items() if j==h2 for x in uv})
    for j in range(11):
        pares[0,3+(disp[0]-3+j)%12]=j
        pares[1,3+(disp[1]-3+j)%12]=j
    return g,pares,[e],[f],h1,h2


def capas(m,A,B,g0,pares,izq,der,h1,h2,stats):
    fuera=set(izq+der)
    g={j:w for j,w in enumerate(g0) if j not in fuera}
    def nula():
        j=max(g)+1
        g[j]=0
        return j
    p=Counter(j for (x,y),j in pares.items() if x>=3 and j in g)
    t=Counter(j for (x,y),j in pares.items() if x<3<=y and j in g)
    aa={j for (x,y),j in pares.items() if y<3 and j in g}
    while len(aa)<3:aa.add(nula())
    marcas=set(t)
    if h2 is None:
        h2=nula()
        marcas.add(h2)
        stats['h2 nula']+=1
    while len(marcas)<m:marcas.add(nula())
    P,Q=[sum(j==lista[-1] and x>=3 for (x,y),j in pares.items()) for lista in (izq,der)]
    b,b2=p[h1],p[h2]
    libres=m*(m-1)//2-sum(p.values())
    p[h1]=max(b,2*P)
    libres-=p[h1]-b
    D=max(0,2*Q-b2-libres)
    don=[]
    pesada=False
    soporte=sum(vv>0 for j,vv in p.items() if j!=h2)+int(max(2*Q,b2)>0)+max(0,libres-max(0,2*Q-b2))
    if D or soporte<m-1:
        if D==0:stats['reparación del soporte']+=1
        candidatos=[j for j in g if not t[j] and p[j]]
        altos=[j for j in candidatos if g[j]>=B]
        if altos:
            don=[altos[0]]
            pesada=True
        else:
            for j in candidatos:
                don.append(j)
                if sum(p[l] for l in don)>D:break
    r=sum(p[j] for j in don)
    p[h2]=b2+r if pesada else max(2*Q,b2+r)
    sueltas=p[h2]-b2-r
    libres-=sueltas
    assert libres>=0 and (not don or libres>=1)
    for _ in range(libres):p[nula()]=1
    orden,filas=tabla(m,h1,h2,[j for j in g if j not in don],p,marcas)
    assert orden[0]==h1 and orden[-1]==h2
    # Tercer A y sus dos refinamientos. En el último lugar se lee desde la derecha.
    desplegado=orden[:-1]+don+[h2]
    if A>B:
        # Una AA sin anfitrión, de base nula y carga BB cero, por
        # cada pared cuyo punto interior empieza por un par AA.
        disponibles={j for j in aa if not g[j] and j not in marcas}
        cantidad=0
        for lado,lista in enumerate((izq,der)):
            if any(y<3 and j==lista[-1] for (x,y),j in pares.items()):
                j=next(j for j in desplegado if j in disponibles)
                disponibles.remove(j)
                assert p[j]==0
                desplegado.remove(j)
                desplegado.insert(len(desplegado) if lado else 0,j)
                cantidad+=1
        assert cantidad in (1,2)
        stats['dos bordes AA' if cantidad==2 else 'solo borde derecho AA']+=1
        if h1 in aa:stats['h1 mixto con AA']+=1
    regla=dict(zip([j for j in desplegado if j in aa],(0,1,0)))
    assert len(regla)==3
    clases=[]
    for i in range(3):
        f=[]
        for j in desplegado:
            c=g[j]+A*(regla.get(j)==i)
            if j not in marcas:f.append(c)
            elif i>=3-t[j]:f.append(c+B)
            elif j==h2:f.extend([c,B])
            else:f.extend([B,c])
        clases.append(f)
    if A>B:
        extremos_positivos=[v for v in clases[0] if v]
        assert extremos_positivos[-1]==A
        if cantidad==2:assert extremos_positivos[0]==A
    # Desplegar desde la derecha. En el bloque liviano el orden de los
    # lugares que no reciben la ficha es libre. Al desactivar, el mayor va primero.
    grupo=[h2]+don
    uso=[h2]*b2+[j for j in don for _ in range(p[j])]+[None]*sueltas
    assert len(uso)==p[h2]
    for i,f in enumerate(filas):
        fila=[g[j]+B*(j in f) for j in orden[:-1]]
        if i<p[h1]-b:fila[:1]=[B,g[h1]]
        if pesada:
            c=g[don[0]]
            dcha=[c+B*(i<r),g[h2]+B*(r<=i<r+b2)]
        elif i<len(uso):
            j=uso[i]
            dcha=[B+(g[j] if j is not None else 0)]+[g[l] for l in grupo if l!=j]
        else:
            dcha=sorted((g[l] for l in grupo),reverse=True)
        clases.append(fila+dcha[::-1])
    if don:
        stats['donante pesado' if pesada else 'donantes livianos']+=1
        if pesada and b2:stats['pesado con relevo']+=1
        if len(don)>=3:stats['tres o más donantes']+=1
    else:stats['sin donante']+=1
    stats['aperturas BB']+=p[h1]-b+sueltas
    stats['aperturas derechas BB']+=sueltas
    return clases


def pared(fila):
    res=set()
    x,y=0,sum(fila)
    for c in fila:
        y-=c
        res.update((u,v) for u in range(x,x+c) for v in range(y))
        x+=c
    return res


def montar(m,A,B,g,pares,izq,der,clases):
    # Coordenadas x,y,z. Los pivotes exteriores avanzan en z.
    pivotes=[A]*3+[B]*m
    en_L=sum(g)-sum(g[j] for j in izq+der)
    total=en_L+sum(pivotes)
    ideal=set()
    altura=0
    for fila,peso in zip(clases,pivotes):
        altura+=peso
        assert sum(fila)+altura==total
        ideal.update((u,v,z) for u,v in pared(fila) for z in range(altura-peso,altura))
    assert len(clases)==len(pivotes)
    for lado,lista in enumerate((izq,der)):
        for j in reversed(lista):
            # Rayos verdaderos del punto, con la clase de L al final.
            aa=any(y<3 and h==j for (x,y),h in pares.items())
            p=sum(x>=3 and h==j for (x,y),h in pares.items())
            perfil=([2*A] if aa else [A,A])+[A+B]+[2*B]*p+[B]*(m-1-2*p)+[en_L]
            muro=pared(perfil)
            en_L+=g[j]
            if lado==0:
                assert all((z,y) in muro for x,y,z in ideal if x==0)
                ideal={(x+g[j],y,z) for x,y,z in ideal}|{
                    (x,y,z) for z,y in muro for x in range(g[j])}
            else:
                assert all((z,x) in muro for x,y,z in ideal if y==0)
                ideal={(x,y+g[j],z) for x,y,z in ideal}|{
                    (x,y,z) for z,x in muro for y in range(g[j])}
    h=Counter()
    for x,y,z in ideal:
        assert not x or (x-1,y,z) in ideal
        assert not y or (x,y-1,z) in ideal
        assert not z or (x,y,z-1) in ideal
        if not ((x+1,y,z) in ideal or (x,y+1,z) in ideal or (x,y,z+1) in ideal):
            assert x+y+z==en_L+sum(pivotes)-3
        h[x+y+z]+=1
    assert h==directo(pivotes,g,pares)
    return len(ideal)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--mayores',action='store_true',help='ensayos con A>B y columnas AA en los bordes')
    mayores=parser.parse_args().mayores
    alarm(80)
    stats=Counter()
    for m in (6,8,7,9):
        for k in (0,1,2,m):
            for modo in ('libre','pesado','liviano'):
                for larga in (False,True):
                    casos=((3,2,False),(5,2,False),(4,3,True)) if mayores else ((1,2,False),(2,3,False),(3,3,False))
                    for A,B,doble in casos:
                        datos=muestra(m,k,modo,larga,A,B,700+stats['ideales'],doble)
                        g,pares,izq,der,h1,h2=datos
                        clases=capas(m,A,B,*datos,stats)
                        stats['monomios']+=montar(m,A,B,g,pares,izq,der,clases)
                        stats['ideales']+=1
                        stats['k=0' if k==0 else 'k positivo']+=1
                        stats['dos listas largas']+=min(len(izq),len(der))>1
    for pesado in (True,False):
        A,B,m=(4 if mayores else 1),2,12
        datos=soporte_corto(pesado,B)
        g,pares,izq,der,h1,h2=datos
        clases=capas(m,A,B,*datos,stats)
        stats['monomios']+=montar(m,A,B,g,pares,izq,der,clases)
        stats['ideales']+=1
        stats['k positivo']+=1
    print(dict(stats),flush=True)


if __name__=='__main__':
    main()
