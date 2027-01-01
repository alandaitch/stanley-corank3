"""Control independiente de ORDINARIO: SMT y monomios completos.

Codex. Ningún humano revisó este código. No importa constructores de tablas.
El SMT sólo conoce márgenes, marcas y desigualdades de prefijos de §2.
Tutte se cuenta en el retículo de rectas de la geometría original.
Ejecutar sin -O, por la cola compartida, con topes y checkpoint JSON.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import json
import signal
import time
import z3


def exigir(cond, *dato):
    if not cond:
        raise ArithmeticError(dato)


def muestra(m, modo, A, B):
    """Geometrías explícitas; cada anfitrión recibe un matching de R."""
    masas, pares = {}, {}
    def columna(nombre, aristas, peso=1):
        exigir(nombre not in masas, 'columna repetida', nombre)
        masas[nombre] = peso
        ocupados = set()
        for x, y in aristas:
            x, y = sorted((x, y))
            exigir(x != y and (x,y) not in pares and not ({x,y}&ocupados),
                    'incidencias', nombre, x, y)
            pares[x,y] = nombre
            ocupados.update((x,y))
    if m == 3:
        mixtas = [((0,3),(1,4)), ((0,4),(2,5)),
                  ((1,3),(2,4)), ((0,5),(2,3))]
        for i, e in enumerate(mixtas): columna('h' if not i else 'z'+str(i), e)
        tt = [(3,4),(3,5),(4,5)]
        if modo == 'cruce':
            columna('u', [(1,5), tt.pop(0), (0,2)])
        libres = 2 if modo == 'libres' else 0
        for i, e in enumerate(tt[libres:]):
            aa = [(0,1)] if i==0 else []
            columna('c'+str(i), [e]+aa,
                    B+1 if modo=='pesado' and i==0 else 1)
    elif m == 4:
        mixtas = [((0,3),(1,4)), ((0,4),(2,5)),
                  ((1,3),(2,4)), ((0,5),(1,6)),
                  ((0,6),(2,3)), ((1,5),(2,6))]
        for i,e in enumerate(mixtas):
            if i==5 and modo=='cruce':
                columna('u1', [e[0], (3,4), (0,2)])
                columna('u2', [e[1]])
            else:
                extras = [(5,6)] if not i else ([(3,6)] if i==1 and modo!='p0' else [])
                columna('h' if not i else 'z'+str(i), list(e)+extras)
        tt = [e for e in combinations(range(3,7),2) if e not in pares]
        if modo=='cruce': tt.remove((3,5))  # una libre, además de la liberada por z1
        if modo=='doble':
            columna('c0', [(3,5),(4,6),(0,1)])
            tt.remove((3,5)); tt.remove((4,6))
        for i,e in enumerate(tt):
            aa = [(0,1)] if i==0 and modo!='doble' else []
            columna('c'+str(i+1), [e]+aa,
                    B+1 if modo=='pesado' and i==0 else 1)
    else:
        raise ValueError(m)
    return masas, pares


def muestra_aleatoria(m, A, B, semilla):
    """Packing de AB, luego BB y AA, comprobado por el retículo original.

    V=m+1 si W=0; V=m si W=1. Los tipos 2 se quitan salvo uno.
    Las AA se alojan después, sólo en anfitriones compatibles con el matching.
    """
    rng=Random(semilla); W=semilla%2; V=m+1-W
    masas,pares={},{}
    def poner(j,xy):
        xy=tuple(sorted(xy))
        exigir(xy not in pares,'arista duplicada aleatoria')
        exigir(all(set(xy).isdisjoint(e) for e,k in pares.items() if k==j), 'matching aleatorio')
        pares[xy]=j
    for _ in range(2000):
        e=list((x,y) for x in range(3) for y in range(3,m+3));rng.shuffle(e)
        grupos=[]
        if W:
            trip=next((u for u in combinations(e,3) if len(set(sum(u,())))==6),None)
            if trip is None:continue
            grupos.append(list(trip))
            e=[u for u in e if u not in trip]
        valido=True
        for __ in range(V):
            dos=next((u for u in combinations(e,2) if set(u[0]).isdisjoint(u[1])),None)
            if dos is None:valido=False;break
            grupos.append(list(dos)); e=[u for u in e if u not in dos]
        if valido:
            grupos += [[u] for u in e]
            break
    else:raise ArithmeticError('packing AB no encontrado')
    for i,grupo in enumerate(grupos):
        j='a'+str(i);masas[j]=rng.randint(1,B-1)
        for xy in grupo:poner(j,xy)
    # Tres perfiles: frontera b=S=P, todas las tipo2 sin BB, carga general.
    perfil=(semilla//2)%3
    libres=set(combinations(range(3,m+3),2))
    tipos2=[j for j in masas if sum(x<3<=y for (x,y),k in pares.items() if k==j)==2]
    for i,j in enumerate(tipos2):
        ocupar={x for e,k in pares.items() if k==j for x in e}
        candidatos=[e for e in libres if not(set(e)&ocupar)]
        rng.shuffle(candidatos)
        objetivo=(m-2)//2 if perfil==0 and i<2 else (rng.randint(0,(m-2)//2) if perfil==2 else 0)
        while True:
            matching=next((es for es in combinations(candidatos,objetivo)
                           if len(set(sum(es,())))==2*objetivo),None)
            if matching is not None:break
            exigir(perfil==2,'BB en dos tipo2',m,semilla)
            objetivo-=1
        for e in matching:poner(j,e);libres.remove(e)
    if perfil==2:
        for j in list(masas):
            if j in tipos2:continue
            ocupar={x for e,k in pares.items() if k==j for x in e}
            for e in sorted(libres):
                if not (set(e)&ocupar) and rng.randrange(3)==0:
                    poner(j,e);libres.remove(e);ocupar.update(e)
    # Tipo0: cargas 1..K, con masas a ambos lados de B; a veces una BB libre.
    restantes=sorted(libres);rng.shuffle(restantes)
    if perfil==2 and restantes and semilla%4==0:restantes.pop()
    numero=0
    while restantes:
        e=restantes.pop();grupo=[e];ocupados=set(e)
        if semilla%3==0:
            for f in restantes[:]:
                if not(set(f)&ocupados):grupo.append(f);ocupados.update(f);restantes.remove(f)
        j='c'+str(numero);numero+=1
        masas[j]=rng.choice([1,B-1,B,B+1,A+1])
        for f in grupo:poner(j,f)
    for e in combinations(range(3),2):
        candidatos=[j for j in masas if all(set(e).isdisjoint(f) for f,k in pares.items() if k==j)]
        rng.shuffle(candidatos)
        if candidatos and rng.randrange(4)!=0:poner(candidatos[0],e)
    return masas,pares


def preparar(m, A, B, masas0, pares):
    n, K = m-1, m//2
    t = Counter(j for (x,y),j in pares.items() if x<3<=y)
    carga = Counter(j for (x,y),j in pares.items() if x>=3)
    exigir(all(masas0[j]<B for j in t), 'mixto pesado')
    V = sum(v==2 for v in t.values()); W = sum(v==3 for v in t.values())
    exigir(V>m-W, 'fuera del caso', V,W,m)
    h = max((j for j in t if t[j]==2), key=lambda j:(carga[j],j=='h'))
    Z = sorted((j for j in t if t[j]==2 and j!=h), key=lambda j:(carga[j],j))
    P = max(carga[j] for j in Z)
    masas = {j:w for j,w in masas0.items() if j not in Z}
    p = Counter({j:carga[j] for j in masas})
    b = p[h]
    S = m*(m-1)//2 - sum(p.values())
    exigir(b>=P and S>=P and 2*b<=m-2, 'desigualdades iniciales',b,S,P)
    serial=0
    def nula():
        nonlocal serial
        serial+=1
        j='n'+str(serial)
        masas[j]=0
        return j
    marcas = {j for j in masas if t[j]}
    while len(marcas)<n: marcas.add(nula())
    q = max(b,2*P+1)
    don_izq = None
    if b+S < q:
        exigir(b==S==P, 'caso de falta', b,S,P)
        don_izq = next(j for j in masas if j not in marcas and p[j]>0)
        r,c = p[don_izq],masas[don_izq]
        q = b+r if c>=B else max(b+r,2*P+1)
        prestadas=q-b-r
    else:
        prestadas=q-b
    exigir(0<=prestadas<=S and 1<=q<=n, 'financiamiento',q,prestadas,S)
    p[h]=q
    if don_izq is not None: p[don_izq]=0
    for _ in range(S-prestadas): p[nula()]=1
    otros = sorted(marcas-{h})
    positivos = [j for j in otros if p[j]>0]
    ultimo = positivos[0] if positivos else otros[-1]
    don_der = None
    if not positivos:
        don_der=min((j for j in masas if j not in marcas and j!=don_izq and p[j]>0),key=lambda j:masas[j])
        p[ultimo]=p[don_der]
        p[don_der]=0
    columnas=[j for j in masas if j not in (don_izq,don_der)]
    exigir(sum(p[j] for j in columnas)==m*(m-1)//2, 'carga total')
    exigir(all(p[j]<=K for j in columnas if j!=h), 'cota K')
    exigir(p[ultimo]>0, 'ultimo positivo')
    return dict(m=m,A=A,B=B,n=n,K=K,masas=masas,original=masas0,pares=pares,
                t=t,carga=carga,Z=Z,h=h,P=P,b=b,S=S,p=p,marcas=marcas,
                columnas=columnas,ultimo=ultimo,izq=don_izq,der=don_der,
                prestadas=prestadas,q=q,serial=serial)


def smt(d, consulta_ms, yh):
    """Orden de tipos y matriz binaria simultáneos; no construye huecos."""
    n=d['n']; h=d['h']; ultimo=d['ultimo']; cols=d['columnas']
    tipo = {j:(d['p'][j],int(j in d['marcas']),
               1 if j==h else 2 if j==ultimo else 0) for j in cols}
    tipos=sorted(set(tipo.values()))
    J=len(cols)
    T=[[z3.Bool('t_%s_%s'%(k,a)) for a in range(len(tipos))] for k in range(J)]
    Y=[z3.Bool('y_'+str(k)) for k in range(J)]
    D=[[z3.Bool('d_%s_%s'%(i,k)) for k in range(J)] for i in range(n)]
    X=[z3.Or([T[k][a] for a,u in enumerate(tipos) if u[1]]) for k in range(J)]
    s=z3.Solver(); s.set(timeout=consulta_ms, threads=1, random_seed=71207)
    entero=lambda b:z3.If(b,1,0)
    total=lambda bs:z3.Sum([entero(b) for b in bs])
    for fila in T: s.add(z3.PbEq([(x,1) for x in fila],1))
    for a,u in enumerate(tipos):
        s.add(z3.PbEq([(T[k][a],1) for k in range(J)],sum(v==u for v in tipo.values())))
    s.add(T[0][tipos.index(tipo[h])], T[-1][tipos.index(tipo[ultimo])])
    s.add(total(Y)==n,Y[-1])  # Y_n=X_n, antes de desplegar donantes.
    if yh is not None: s.add(Y[0]==yh)
    for i,fila in enumerate(D): s.add(total(fila)==n-i-1)
    for k in range(J):
        s.add(total([Y[k]]+[fila[k] for fila in D]) ==
              z3.Sum([tipos[a][0]*entero(T[k][a]) for a in range(len(tipos))]))
        dif=total(X[:k+1])-total(Y[:k+1])
        s.add(dif>=0,dif<=1)  # incluye Y_1>=X_1.
        for arriba,abajo in zip([X]+D,D):
            dif=total(arriba[:k+1])-total(abajo[:k+1])
            s.add(dif>=0,dif<=1)
    return s,T,Y,D,X,tipo,tipos


def leer_modelo(s,T,Y,D,X,tipo,tipos,semilla):
    mo=s.model(); rng=Random(semilla)
    por_tipo=defaultdict(list)
    for j,u in tipo.items():por_tipo[u].append(j)
    for bolsa in por_tipo.values():rng.shuffle(bolsa)
    orden=[]
    valor=lambda x:z3.is_true(mo.eval(x,model_completion=True))
    for fila in T:
        a=next(a for a,b in enumerate(fila) if valor(b))
        orden.append(por_tipo[tipos[a]].pop())
    filas=[{j for j,b in zip(orden,fila) if valor(b)} for fila in [Y]+D]
    # Bloquea tabla y orden de tipos para el siguiente modelo.
    atomos=[b for fila in T for b in fila]+Y+[b for fila in D for b in fila]
    s.add(z3.Or([b!=valor(b) for b in atomos]))
    return orden,filas


def desplegar(d, orden, filas):
    B,A=d['B'],d['A']; h=d['h']; ultimo=d['ultimo']; g=d['masas']
    izq,der=d['izq'],d['der']; carga=d['carga']; t=d['t']; n=d['n']
    Y,*D=filas
    # Validación independiente de TODOS los márgenes y prefijos del modelo.
    exigir(orden[0]==h and orden[-1]==ultimo and ultimo in Y, 'extremos SMT')
    exigir([len(f) for f in filas]==list(range(n,-1,-1)), 'largos SMT')
    for j in orden: exigir(sum(j in f for f in filas)==d['p'][j], 'carga SMT',j)
    X=set(d['marcas'])
    for arriba,abajo in [(X,Y)]+list(zip([X]+D,D)):
        dif=0
        for j in orden:
            dif+=int(j in arriba)-int(j in abajo)
            exigir(dif in (0,1), 'prefijo SMT',j,dif)
    expandido=[]
    for j in orden:
        expandido.append(j)
        if j==h and izq is not None:expandido.append(izq)
        if j==ultimo and der is not None:expandido.append(der)
    aa={j for (x,y),j in d['pares'].items() if y<3 and j in g}
    serial=d['serial']
    while len(aa)<3:
        serial+=1; j='aa'+str(serial); g[j]=0; aa.add(j)
        # Lugares nulos AA individuales entre columnas, sin separar bloques.
        expandido.append(j)
    posiciones=[j for j in expandido if j in aa]
    asignacion={j:i for j,i in zip(posiciones,(0,1,0))}
    exigir(len(posiciones)==3,'AA distintas')
    def limpiar(f):return [w for w in f if w>0]
    Afilas=[]
    for i in range(3):
        fila=[]
        for j in expandido:
            a=A if asignacion.get(j)==i else 0
            if j in d['marcas']:
                if t[j]>=3-i:fila += [g[j]+B]
                else:fila += [B,g[j]+a]
                exigir(not a or t[j]<3-i,'AA fusionada ilegalmente',j)
            else:fila += [g[j]+a]
        Afilas.append(limpiar(fila))
    # A cada uso BB agregado se le asigna su pareja verdadera o un préstamo.
    uso_h_Y=None
    if h in Y:
        uso_h_Y=h if d['b'] else izq  # None significa préstamo, si no hay donante.
    restantes_h=d['b']-int(uso_h_Y==h and h in Y)
    restantes_c=(carga[izq]-int(uso_h_Y==izq and h in Y)) if izq is not None else 0
    dueños=[izq]*restantes_c+[h]*restantes_h
    if izq is None or g[izq]<B:
        dueños=[h]*restantes_h+[izq]*restantes_c
    activos_h=[i for i,f in enumerate(D) if h in f]
    exigir(activos_h==list(range(len(activos_h))), 'actividad izquierda')
    dueños += [None]*(len(activos_h)-len(dueños))
    exigir(len(dueños)==len(activos_h) and dueños.count(None)==d['prestadas']-int(h in Y and uso_h_Y is None), 'usos h')
    dueno={i:j for i,j in zip(activos_h,dueños)}
    activos_der=[i for i,f in enumerate(D) if ultimo in f]
    if der is not None:
        exigir(activos_der==list(range(carga[der]-1 if g[der]>0 else d['p'][ultimo]-1)), 'actividad derecha')
    def bloque_h(esY,i=-1):
        activo=h in (Y if esY else D[i])
        destino=uso_h_Y if esY else dueno.get(i)
        if esY:
            return {h:([g[h]+B] if activo and destino==h else [B,g[h]] if activo and destino is None else [g[h]]),
                    izq:([g[izq]+B] if activo and destino==izq else [g[izq]]) if izq is not None else []}
        if izq is None:return {h:([g[h]+B] if destino==h and activo else [B,g[h]] if activo else [g[h]])}
        if g[izq]>=B:
            if not d['b'] and h in Y:
                valores=[g[h],g[izq]+B] if activo else [g[h],g[izq]]
            elif activo and destino==izq:valores=[g[izq]+B,g[h]]
            elif activo:valores=[g[izq],g[h]+B]
            else:valores=[g[izq],g[h]]
        elif activo and destino is not None:
            otro=izq if destino==h else h
            valores=[g[destino]+B,g[otro]]
        elif activo:valores=[B,g[h],g[izq]]
        else:valores=sorted([g[h],g[izq]],reverse=True)
        return {h:valores,izq:[]}
    Bfilas=[]
    for i,conjunto in enumerate([Y]+D):
        esY=i==0
        especiales=bloque_h(esY,i-1)
        if der is not None:
            especiales[ultimo]=[g[ultimo]]
            especiales[der]=[g[der]+B] if esY or ultimo in conjunto else [g[der]]
        fila=[A] if esY else []
        for j in expandido:
            valores=especiales.get(j,[g[j]+B] if j in conjunto else [g[j]])
            fila+=valores
            if esY and asignacion.get(j)==0:fila.append(A)
        Bfilas.append(limpiar(fila))
    return [Bfilas[0]]+Afilas+Bfilas[1:], expandido, asignacion


def escalera(fila):
    M=sum(fila); cortes=[]; l=0
    for w in fila[:-1]:
        l+=w; cortes.append(l)
    # x complementario, y prefijo. Se toma la unión literal de las cajas.
    return {(x,y) for l in cortes for x in range(M-l) for y in range(l)}


def reticulo_original(m, masas, pares):
    r=m+3; puntos=set(range(r))|set(masas)
    lineas=[]
    if len(masas)>=2:lineas.append(frozenset(masas))
    for e,j in pares.items():lineas.append(frozenset(e+(j,)))
    cubiertos={frozenset(e) for L in lineas for e in combinations(L,2)}
    for e in combinations(sorted(puntos,key=str),2):
        if frozenset(e) not in cubiertos:lineas.append(frozenset(e))
    cuenta=Counter(frozenset(e) for L in lineas for e in combinations(L,2))
    exigir(len(cuenta)==len(puntos)*(len(puntos)-1)//2 and all(v==1 for v in cuenta.values()), 'reticulo original')
    return lineas


def hilbert(m,A,B,masas,pares):
    pesos=dict(masas); pesos.update({i:A if i<3 else B for i in range(m+3)})
    lineas=reticulo_original(m,masas,pares)
    grados=Counter(p for L in lineas for p in L)
    N=sum(pesos.values()); h=Counter()
    for k in range(3,N+1):
        rango3=comb(N,k)-sum(comb(sum(pesos[p] for p in L),k) for L in lineas)+sum((grados[p]-1)*comb(w,k) for p,w in pesos.items())
        exigir(rango3>=0,'conteo rango3',k)
        for j in range(k-2):h[N-k+j]+=rango3*(-1)**j*comb(k-3,j)
    exigir(all(v>=0 for v in h.values()),'h negativo')
    return +h,len(lineas)


def hilbert_por_soportes(m,A,B,masas,pares):
    """Segundo cómputo pequeño: todos los soportes, sin Möbius por rectas."""
    pesos=dict(masas);pesos.update({i:A if i<3 else B for i in range(m+3)})
    lineas=reticulo_original(m,masas,pares)
    puntos=list(pesos);N=sum(pesos.values());spans=Counter()
    for mascara in range(1<<len(puntos)):
        soporte={p for i,p in enumerate(puntos) if mascara>>i&1}
        if len(soporte)<3 or any(soporte<=L for L in lineas):continue
        pol=Counter({0:1})
        for p in soporte:
            nuevo=Counter()
            for k,v in pol.items():
                for j in range(1,pesos[p]+1):nuevo[k+j]+=v*comb(pesos[p],j)
            pol=nuevo
        spans.update(pol)
    h=Counter()
    for k,v in spans.items():
        for j in range(k-2):h[N-k+j]+=v*(-1)**j*comb(k-3,j)
    return +h


def ideal_completo(d,composiciones):
    A,B=d['A'],d['B']; g=d['masas']; base=sum(d['original'][j] for j in d['original'] if j not in d['Z'])+3*A+d['m']*B
    pivotes=[B,A,A,A]+[B]*(d['m']-1)
    exigir(len(composiciones)==len(pivotes),'cantidad filas')
    Γ=set(); altura=0; anterior=None
    for k,(p,fila) in enumerate(zip(pivotes,composiciones)):
        exigir(sum(fila)==base-altura-p,'masa fila',k,fila,base-altura-p)
        E=escalera(fila)
        exigir(anterior is None or E<=anterior,'losas no anidadas',k,sorted(E-(anterior or set()))[:8],composiciones)
        Γ.update((x,y,z) for x,y in E for z in range(altura,altura+p))
        anterior=E; altura+=p
    masa_L=sum(d['original'][j] for j in d['original'] if j not in d['Z'])
    for j in reversed(d['Z']):
        p=d['carga'][j]
        rayos=[A+B,A,A+B]+[2*B]*p+[B]*(d['m']-2-2*p)+[masa_L]
        E=escalera(rayos)
        proy={(x,z) for x,y,z in Γ}
        exigir(proy<=E,'pared no contiene proyeccion',j,rayos,sorted(proy-E)[:8])
        w=d['original'][j]
        Γ={(x,y+w,z) for x,y,z in Γ}|{(x,y,z) for x,z in E for y in range(w)}
        masa_L+=w
    N=sum(d['original'].values())+3*A+d['m']*B
    hist=Counter()
    for u in Γ:
        hist[sum(u)]+=1
        maximal=True
        for a in range(3):
            v=list(u);v[a]-=1
            exigir(u[a]==0 or tuple(v) in Γ,'divisor faltante',u,a)
            v[a]+=2
            if tuple(v) in Γ:maximal=False
        exigir(not maximal or sum(u)==N-3,'pureza',u,N-3)
    return Γ,hist


def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('--salida',type=Path,required=True)
    ap.add_argument('--consulta-ms',type=int,default=3000)
    ap.add_argument('--tope-total',type=int,default=60)
    ap.add_argument('--modelos',type=int,default=2)
    ap.add_argument('--limite',type=int,default=1000)
    ap.add_argument('--aleatorios',type=int,default=0)
    args=ap.parse_args()
    exigir(args.tope_total>0 and args.consulta_ms>0 and args.modelos>0,'topes positivos')
    signal.alarm(args.tope_total)
    inicio=time.monotonic(); stats=Counter(); registros=[]
    entrada=Path(__file__).with_name('ORDINARIO.md')
    resultado=dict(autor='Codex, arquitectura independiente SMT y reticulo de rectas',
        revision_humana=False,sha_ordinario=sha256(entrada.read_bytes()).hexdigest(),
        sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),z3=z3.get_version_string(),
        parametros=dict(consulta_ms=args.consulta_ms,tope_total=args.tope_total,
                        modelos=args.modelos,limite=args.limite,aleatorios=args.aleatorios),
        registros=registros)
    def guardar(estado):
        resultado.update(estado=estado,segundos=round(time.monotonic()-inicio,3),estadisticas=dict(stats))
        args.salida.parent.mkdir(parents=True,exist_ok=True)
        tmp=args.salida.with_suffix('.tmp');tmp.write_text(json.dumps(resultado,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    indice=0
    casos=[]
    for m,modos in [(3,['ligero','pesado','libres','cruce']), (4,['ligero','pesado','doble','cruce','p0'])]:
        for modo in modos:
            for A,B in [(3,2),(5,2),(4,3)]:casos.append((m,modo,A,B,None))
    for i in range(args.aleatorios):
        B=2+i%4;A=B+1+(i//4)%4
        casos.append((5+i%2,'aleatorio',A,B,81207+i))
    try:
        for m,modo,A,B,semilla in casos:
            modelos_geometria=0
            for yh in [True,False]:
                if indice>=args.limite:guardar('completo_lote');return
                indice+=1
                masas,pares=(muestra(m,modo,A,B) if semilla is None else muestra_aleatoria(m,A,B,semilla))
                d=preparar(m,A,B,masas,pares)
                rec=dict(i=indice,m=m,modo=modo,semilla=semilla,A=A,B=B,Y_h=yh,b=d['b'],S=d['S'],P=d['P'],q=d['q'],
                         izq=d['izq'],der=d['der'],modelos=0)
                registros.append(rec)
                solver,*datos=smt(d,args.consulta_ms,yh)
                for k in range(args.modelos):
                    status=str(solver.check())
                    if status!='sat':
                        rec['final_smt']=status
                        if not k:stats['sin_modelo_'+status]+=1
                        break
                    orden,filas=leer_modelo(solver,*datos,indice*101+k)
                    comps,expandido,aa=desplegar(d,orden,filas)
                    Γ,got=ideal_completo(d,comps)
                    want,lineas=hilbert(m,A,B,masas,pares)
                    exigir(got==want,'Tutte',got,want)
                    if not stats['ideales']:
                        exigir(want==hilbert_por_soportes(m,A,B,masas,pares),'segundo conteo de Tutte')
                        stats['control_por_soportes']+=1
                    testigo=dict(orden=orden,filas=[sorted(f) for f in filas],composiciones=comps,
                                 masas=masas,pares=[[x,y,j] for (x,y),j in pares.items()])
                    rec.setdefault('sha_modelos',[]).append(sha256(json.dumps(testigo,sort_keys=True).encode()).hexdigest())
                    if not rec['modelos']:rec['primer_testigo']=testigo
                    rec['modelos']+=1;rec['lineas_originales']=lineas;modelos_geometria+=1
                    stats['ideales']+=1;stats['monomios']+=len(Γ)
                    for nombre,cond in [('b_S_P',d['b']==d['S']==d['P']),('h_cero',not d['b']),('donante_izq',d['izq'] is not None),('donante_izq_pesado',d['izq'] is not None and d['masas'][d['izq']]>=B),('donante_der',d['der'] is not None),('donante_der_nulo',d['der'] is not None and d['masas'][d['der']]==0),('AA_en_marca',any(j in d['marcas'] for j in aa)),('tipo_tres',any(v==3 for v in d['t'].values())),('mixta_B_menos_uno',any(d['masas'][j]==B-1 for j in d['marcas'])),('Y_h_si',yh),('Y_h_no',not yh)]:
                        stats[nombre]+=int(cond)
                stats['casos']+=1
                guardar('en_curso')
                print(json.dumps(rec,ensure_ascii=False),flush=True)
            exigir(modelos_geometria>0,'ninguna rama Y_h viable',m,modo,A,B,semilla)
        guardar('completo_lote')
    except Exception as e:
        resultado['error']=repr(e)
        if 'comps' in locals():resultado['ultima_composicion']=comps
        if 'orden' in locals():resultado['ultimo_orden']=orden
        guardar('fallo')
        raise
    print(json.dumps(resultado['estadisticas'],ensure_ascii=False),flush=True)


if __name__=='__main__':main()
