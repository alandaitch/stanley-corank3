"""Construcción de TABLA_B. Autor Codex. Ningún humano revisó este código."""
from collections import Counter
from itertools import accumulate, combinations_with_replacement
from pathlib import Path
from random import Random
from signal import alarm
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'virtual-extension'))
from grande import particiones


def construir(p,marcas,h,e,terminal=None,stats=None):
    """Entrega orden, X y filas inferiores como conjuntos de índices.
    terminal=None significa que e comparte el último uso. No se incluye M.
    """
    if stats is None:stats=Counter()
    marcas=set(marcas)
    n=len(marcas)
    m=n+1
    K=m//2
    c=list(p)
    assert m>=3 and h in marcas and e in marcas and h!=e
    assert all(0<=v<=(n if i==h else K) for i,v in enumerate(c))
    assert sum(c)==m*n//2
    if terminal is None:
        assert c[e]>0
        terminal=e
    else:
        assert terminal not in marcas and c[terminal]==1
    c[terminal]-=1
    reserva=terminal==e and c[e]>0
    fuera=sorted(set(range(len(p)))-marcas-{terminal})
    dentro=sorted(marcas-{h,e},key=lambda j:c[j])
    aislado=m>=4 and c[h]>K
    primero,ultimo=h,e
    if not reserva and not aislado and c[h]<c[e]:
        primero,ultimo=e,h
    # Cada grupo registra sus marcas y las columnas interiores por separado.
    N=n-1-int(aislado)
    if N==1:
        ms=[[primero,ultimo]] if not aislado else [dentro+[ultimo]]
        aux=[fuera]
    else:
        u=dentro[0]
        adicional=[]
        if reserva and c[u]==0:
            y=min((j for j in dentro+fuera if c[j]),key=lambda j:c[j])
            if y in marcas:u=y
            else:
                adicional=[y]
                fuera.remove(y)
                stats['reserva con columna no marcada']+=1
        dentro.remove(u)
        simples=([] if aislado else [primero])+dentro
        ms=[[j] for j in simples]+[[u,ultimo]]
        aux=[[] for _ in simples]+[adicional]
        saldo=[sum(c[j] for j in a+b) for a,b in zip(ms,aux)]
        for j in sorted(fuera,key=lambda j:-c[j]):
            i=min(range(N),key=saldo.__getitem__)
            aux[i].append(j)
            saldo[i]+=c[j]
    assert len(ms)==len(aux)==N
    carga=[sum(c[j] for j in a+b) for a,b in zip(ms,aux)]
    l,H=min(carga),max(carga)
    assert l>0 and H-l<=K
    traslados=[]
    dob=N-1
    if H-l==K and (m%2==0 or (aislado and l<K)):
        assert l<K
        cand=range(N if aislado else N-1)
        altos=[i for i in cand if carga[i]==H]
        bajos=[i for i in cand if carga[i]==l]
        for alto,bajo in zip(altos,bajos):
            if dob not in (alto,bajo):
                if alto==0 and not aislado:
                    j=next(j for j in aux[alto] if c[j]==K)
                    aux[alto].remove(j)
                    aux[bajo].append(j)
                    alto,bajo=bajo,alto
                traslados.append((bajo,alto,ms[alto][0]))
                stats['transferencia simple']+=1
            else:
                assert aislado
                simple=bajo if alto==dob else alto
                yi=ms[dob][0]
                if alto==dob and not any(c[j] for j in aux[dob]):
                    assert c[ultimo]==K and c[yi]==l and not reserva
                    traslados.append((simple,dob,yi))
                    stats['doble alto inicial']+=1
                else:
                    j=next(j for j in aux[alto] if c[j]==K)
                    aux[alto].remove(j)
                    extras=[z for z in aux[dob] if c[z]]
                    if extras:
                        assert len(extras)==1 and reserva
                        y=extras[0]
                        aux[dob].remove(y)
                        aux[simple].append(y)
                        aux[dob].append(j)
                        stats['intercambio no marcado']+=1
                    elif c[ultimo]:
                        ms[simple][0],ms[dob][0]=ms[dob][0],ms[simple][0]
                        aux[simple].append(j)
                        stats['intercambio de marcas']+=1
                    else:
                        aux[dob].append(j)
                        traslados.append((simple,dob,yi))
                        stats['doble con última nula']+=1
    pares=[(a,b) for a,b,_ in traslados]
    usados={i for par in pares for i in par}
    bloques=[(i,) for i in range(N) if i not in usados]+pares
    bloques.sort(key=lambda t:(dob in t,0 not in t))
    perm=[i for bloque in bloques for i in bloque]
    assert perm[-1]==dob and (aislado or perm[0]==0)
    if aislado:
        perm.insert(0,N)
        ms.append([h])
        aux.append([])
    # Listas de columnas de cada hueco, con cada unidad transferida explícita.
    usos=[Counter({j:c[j] for j in a+b if c[j]}) for a,b in zip(ms,aux)]
    for bajo,alto,j in traslados:
        usos[alto][j]-=1
        usos[bajo][j]+=1
        assert usos[alto][j]>=0
    orden=[]
    for i in perm:
        orden+=ms[i][:1]+aux[i]+ms[i][1:]
    if primero!=h:orden.reverse()
    if terminal!=e:orden.append(terminal)
    assert orden[0]==h and orden[-1]==terminal
    if reserva:assert any(j!=e and v for j,v in usos[dob].items())
    # El terminal ya está asignado a X. Cada hueco restante también
    # aporta uno a X, así que restamos ese uso al calcular las demandas.
    cargas=[sum(u.values()) for u in usos]
    assert all(x>=i*(i+1)//2 for i,x in enumerate(accumulate(sorted(cargas+[1])),1))
    pendientes=list(range(n-1,0,-1))
    libres=[{0} for _ in usos]
    for i in sorted(range(n-1),key=lambda i:-cargas[i]):
        for r in sorted(range(n-1),key=lambda r:-pendientes[r])[:cargas[i]-1]:
            assert pendientes[r]>0
            pendientes[r]-=1
            libres[i].add(r+1)
    assert not any(pendientes)
    filas=[set() for _ in range(n)]
    filas[0].add(terminal)
    def dar(i,j,r):
        assert j not in filas[r] and usos[i][j]>0
        usos[i][j]-=1
        libres[i].remove(r)
        filas[r].add(j)
    if reserva:
        j=next(j for j,v in usos[dob].items() if j!=e and v)
        dar(dob,j,0)
    for bajo,alto,j in traslados:
        r=min(libres[bajo])
        dar(bajo,j,r)
        for rr in sorted(libres[alto]-{r})[:usos[alto][j]]:dar(alto,j,rr)
        assert usos[alto][j]==0
    for i,u in enumerate(usos):
        for j,v in u.items():
            for _ in range(v):dar(i,j,min(libres[i]))
        assert not libres[i]
    # Suavizar solo las filas inferiores. M y X ya están fijadas.
    pref=[list(accumulate(int(j in row) for j in orden)) for row in [marcas]+filas[1:]]
    assert all(all(x-i<=y<=x for x,y in zip(pref[0],f)) for i,f in enumerate(pref))
    pendientes=set(range(1,n-1))
    while pendientes:
        i=pendientes.pop()
        u,v=pref[i:i+2]
        if all(x-y in (0,1) for x,y in zip(u,v)):continue
        suma=[x+y for x,y in zip(u,v)]
        u[:]=[(s+1)//2 for s in suma]
        v[:]=[s//2 for s in suma]
        if i>1:pendientes.add(i-1)
        if i<n-2:pendientes.add(i+1)
    for i in range(1,n):
        filas[i]={j for j,a,b in zip(orden,[0]+pref[i],pref[i]) if a!=b}
    return orden,filas[0],filas[1:]


def verificar(p,marcas,h,e,terminal,orden,X,filas):
    """Recuento directo sobre los conjuntos finales."""
    marcas=set(marcas)
    n=len(marcas)
    if terminal is None:terminal=e
    assert sorted(orden)==list(range(len(p)))
    assert orden[0]==h and orden[-1]==terminal and orden[-1-int(e!=terminal)]==e
    assert len(X)==n and terminal in X
    assert [len(f) for f in filas]==list(range(n-1,0,-1))
    assert Counter(j for f in [X]+filas for j in f)==Counter(dict(enumerate(p)))
    for u,v in [(marcas,X)]+list(zip([marcas]+filas,filas)):
        assert all(d in (0,1) for d in accumulate((j in u)-(j in v) for j in orden))
    q=p[h]-(h in X)
    assert [h in f for f in filas]==[True]*q+[False]*(n-1-q)
    if p[h]>(n+1)//2:assert h in X


def casos():
    for m in range(3,8):
        K=m//2
        for q in range(m):
            for e in range(K+1):
                for interior in combinations_with_replacement(range(K+1),m-3):
                    a=(q,)+interior+(e,)
                    for compartido in (False,True):
                        if compartido and e==0:continue
                        extra=() if compartido else (1,)
                        restante=m*(m-1)//2-sum(a)-sum(extra)
                        for b in particiones(restante,K):
                            p=a+b+extra
                            yield 'exhaustivo',p,range(m-1),0,m-2,None if compartido else len(p)-1
    rng=Random(924)
    for m in (8,9,10,11,12,15,16,19,20,28,31,32,45,50):
        K=m//2
        for q in (0,1,K,K+1,m-2,m-1):
            for compartido in (False,True):
                for modo in range(3):
                    p=[q]+[0]*(m-3)+[rng.randint(int(compartido),K)]
                    faltan=m*(m-1)//2-sum(p)-int(not compartido)
                    for i in range(1,m-2):
                        p[i]=min(faltan,rng.randint(0,K) if modo else 0)
                        faltan-=p[i]
                    while faltan:
                        x=min(faltan,K if modo==1 else rng.randint(1,K))
                        p.append(x)
                        faltan-=x
                    if not compartido:p.append(1)
                    yield 'grande',p,range(m-1),0,m-2,None if compartido else len(p)-1


if __name__=='__main__':
    alarm(90)
    stats=Counter()
    for grupo,*datos in casos():
        try:
            respuesta=construir(*datos,stats=stats)
            verificar(*datos,*respuesta)
        except Exception:
            print(datos,flush=True)
            raise
        stats[grupo]+=1
        stats['compartido' if datos[-1] is None else 'independiente']+=1
    print(dict(stats))
