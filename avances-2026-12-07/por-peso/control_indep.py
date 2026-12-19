"""Control por ideales completos de la separación por tipos de pesos.

Codex. Ningún humano revisó este código. Tablas SMT simultáneas;
no se usan el reparto cíclico, Gale constructivo ni el suavizado de la nota.
La geometría original sólo participa del conteo independiente de Tutte.
"""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import json
import signal
import time
import z3


def exigir(cond,*dato):
    if not cond:raise ArithmeticError(dato)


def particiones(total,maximo,lugares):
    if total==0:
        yield ()
    elif lugares:
        for a in range(min(total,maximo),0,-1):
            for resto in particiones(total-a,a,lugares-1):yield (a,)+resto


def gale(cargas,m):
    cargas=sorted(cargas,reverse=True)
    return all(sum(cargas[:t])<=t*(2*m-1-t)//2 for t in range(1,m))


def geometria(ws,semilla,mezclar):
    rng=Random(semilla);masas={'l0':1,'l1':1};pares={}
    aristas=list(combinations(range(len(ws)),2));rng.shuffle(aristas)
    for e in aristas:
        if rng.randrange(5)==0:continue
        tipo=tuple(sorted((ws[e[0]],ws[e[1]]),reverse=True))
        candidatos=[]
        for j in masas:
            cargo=[f for f,k in pares.items() if k==j]
            if not cargo:continue
            if not mezclar and any(tuple(sorted((ws[f[0]],ws[f[1]]),reverse=True))!=tipo for f in cargo):continue
            if all(set(e).isdisjoint(f) for f in cargo):candidatos.append(j)
        if candidatos and rng.randrange(3)!=0:j=rng.choice(candidatos)
        else:
            j='l'+str(len(masas));masas[j]=1 if mezclar or semilla%3==0 else rng.randint(1,4)
        pares[e]=j
    if mezclar:
        # Se agregan puntos libres para satisfacer el criterio agregado.
        m=Counter(ws);cuentas=Counter(tuple(sorted((ws[x],ws[y]),reverse=True)) for x,y in pares)
        necesarios=sum((M+(m[A] if A>B else (m[B]+1)//2)-1)//(m[A] if A>B else (m[B]+1)//2) for (A,B),M in cuentas.items())
        while len(masas)<necesarios+1:masas['l'+str(len(masas))]=1
    return masas,pares


def cuotas(ws,masas,pares,modo):
    m=Counter(ws);cols={};usadas=set()
    if modo=='real':
        for j,g in masas.items():
            tipos=Counter(tuple(sorted((ws[x],ws[y]),reverse=True)) for (x,y),k in pares.items() if k==j)
            exigir(len(tipos)<=1,'mezcla de tipos en modo real',j)
            if tipos:
                (A,B),p=next(iter(tipos.items()));cols[j]=(g,A,B,p);usadas.add(j)
    else:
        cuentas=Counter((masas[j],)+tuple(sorted((ws[x],ws[y]),reverse=True)) for (x,y),j in pares.items())
        pools={g:sorted(j for j,w in masas.items() if w==g) for g in set(masas.values())}
        for (g,A,B),M in sorted(cuentas.items()):
            if modo=='flujo' and A==B:continue
            cap=m[A] if A>B else (m[B]+1)//2
            while M:
                exigir(pools[g],'faltan columnas',g,A,B,M)
                j=pools[g].pop();p=min(cap,M);M-=p
                cols[j]=(g,A,B,p);usadas.add(j)
        if modo=='flujo':
            for B in sorted(m):
                datos=[(g,M) for (g,A,b),M in sorted(cuentas.items()) if A==b==B]
                libres_B=sum(1 for x,y in combinations(range(len(ws)),2) if ws[x]==ws[y]==B and (x,y) not in pares)
                def elegir(i,cargas):
                    if i==len(datos):return [] if gale(cargas+[1]*libres_B,m[B]) else None
                    g,M=datos[i];cap=(m[B]+1)//2;lugares=(M+cap-1)//cap
                    for parte in particiones(M,m[B]-1,lugares):
                        if not gale(cargas+list(parte)+[1]*libres_B,m[B]):continue
                        resto=elegir(i+1,cargas+list(parte))
                        if resto is not None:return [parte]+resto
                    return None
                partes=elegir(0,[])
                exigir(partes is not None,'ninguna reparticion BB por flujo',B,datos)
                for (g,M),parte in zip(datos,partes):
                    for p in parte:
                        exigir(pools[g],'faltan columnas flujo',g,B)
                        j=pools[g].pop();cols[j]=(g,B,B,p);usadas.add(j)
    for k,(x,y) in enumerate(e for e in combinations(range(len(ws)),2) if e not in pares):
        A,B=sorted((ws[x],ws[y]),reverse=True)
        cols['n'+str(k)]=(0,A,B,1)
    libres={j:g for j,g in masas.items() if j not in usadas}
    # Conservación exacta por masa de base y tipo de pesos.
    original=Counter((masas[j],)+tuple(sorted((ws[x],ws[y]),reverse=True)) for (x,y),j in pares.items())
    virtual=Counter()
    for g,A,B,p in cols.values():
        if g:virtual[g,A,B]+=p
    exigir(original==virtual,'cuotas por masa y tipo')
    return cols,libres


def problema_bloque(B,pivotes,cols,consulta_ms):
    """Una única matriz para TODOS los grupos de pivotes del bloque B.

    El orden de las columnas y todas las entradas se resuelven juntos.
    Se imponen tipos, cuotas, largos y diferencias de prefijos 0/1.
    """
    m=Counter(pivotes);r=len(pivotes);J=len(cols)
    tipos=sorted(set((A,p) for g,A,b,p in cols.values()))
    tipo={j:(A,p) for j,(g,A,b,p) in cols.items()}
    T=[[z3.Bool('t_%s_%s'%(k,a)) for a in range(len(tipos))] for k in range(J)]
    F=[[z3.Bool('f_%s_%s'%(i,k)) for k in range(J)] for i in range(r)]
    ent=lambda b:z3.If(b,1,0)
    total=lambda bs:z3.Sum([ent(b) for b in bs])
    s=z3.Solver();s.set(timeout=consulta_ms,threads=1,random_seed=71207)
    for fila in T:s.add(z3.PbEq([(b,1) for b in fila],1))
    for a,u in enumerate(tipos):
        s.add(z3.PbEq([(T[k][a],1) for k in range(J)],sum(v==u for v in tipo.values())))
    largo=[];visto=Counter()
    for i,w in enumerate(pivotes):
        d=m[B] if w>B else m[B]-1-visto[B] if w==B else 0
        visto[w]+=1;largo.append(d);s.add(total(F[i])==d)
        for k in range(J):
            permitida=z3.Or([T[k][a] for a,(A,p) in enumerate(tipos) if A==w])
            s.add(z3.Implies(F[i][k],permitida))
    for k in range(J):
        s.add(total([F[i][k] for i in range(r)])==z3.Sum([p*ent(T[k][a]) for a,(A,p) in enumerate(tipos)]))
        for arriba,abajo in zip(F,F[1:]):
            dif=total(arriba[:k+1])-total(abajo[:k+1])
            s.add(dif>=0,dif<=1)
    return s,T,F,tipo,tipos,largo


def modelo_bloque(problema,semilla):
    s,T,F,tipo,tipos,largo=problema
    respuesta=str(s.check())
    if respuesta!='sat':return respuesta,None
    modelo=s.model();valor=lambda b:z3.is_true(modelo.eval(b,model_completion=True))
    bolsas=defaultdict(list);rng=Random(semilla)
    for j,u in tipo.items():bolsas[u].append(j)
    for bolsa in bolsas.values():rng.shuffle(bolsa)
    orden=[bolsas[tipos[next(a for a,b in enumerate(fila) if valor(b))]].pop() for fila in T]
    filas=[{j for j,b in zip(orden,fila) if valor(b)} for fila in F]
    exigir([len(f) for f in filas]==largo,'largo SMT')
    for j in orden:exigir(sum(j in f for f in filas)==tipo[j][1],'margen SMT')
    for arriba,abajo in zip(filas,filas[1:]):
        dif=0
        for j in orden:
            dif+=int(j in arriba)-int(j in abajo);exigir(dif in (0,1),'prefijo SMT')
    atomos=[b for fila in T+F for b in fila]
    s.add(z3.Or([b!=valor(b) for b in atomos]))
    return respuesta,(orden,filas)


def escalera(fila):
    M=sum(fila);l=0;E=set()
    for w in fila[:-1]:
        l+=w
        E.update((x,y) for x in range(M-l) for y in range(l))
    return E


def ideal(ws,masas,cols,libres,bloques):
    pivotes=sorted(ws,reverse=True);N=sum(ws)+sum(masas.values());altura=0;Γ=set();ant=None;comps=[]
    for i,D in enumerate(pivotes):
        fila=list(libres.values())
        for B,(orden,filas) in sorted(bloques.items()):
            fila.extend(cols[j][0]+B*int(j in filas[i]) for j in orden)
        fila=[w for w in fila if w]
        exigir(sum(fila)==N-altura-D,'masa de losa',i,fila,N-altura-D)
        E=escalera(fila)
        exigir(ant is None or E<=ant,'losas no anidadas',i,comps,fila)
        Γ.update((x,y,z) for x,y in E for z in range(altura,altura+D))
        altura+=D;ant=E;comps.append(fila)
    h=Counter()
    for u in Γ:
        h[sum(u)]+=1;maximal=True
        for a in range(3):
            v=list(u);v[a]-=1
            exigir(not u[a] or tuple(v) in Γ,'divisor faltante',u,a)
            v[a]+=2
            if tuple(v) in Γ:maximal=False
        exigir(not maximal or sum(u)==N-3,'pureza',u,N-3)
    return h,len(Γ),comps


def hilbert_original(ws,masas,pares):
    r=len(ws);pesos=dict(masas);pesos.update(enumerate(ws));puntos=list(pesos)
    lineas=[frozenset(masas)]
    lineas.extend(frozenset((x,y,j)) for (x,y),j in pares.items())
    cubiertos={frozenset(e) for L in lineas for e in combinations(L,2)}
    lineas.extend(frozenset(e) for e in combinations(puntos,2) if frozenset(e) not in cubiertos)
    c=Counter(frozenset(e) for L in lineas for e in combinations(L,2))
    exigir(len(c)==len(puntos)*(len(puntos)-1)//2 and all(v==1 for v in c.values()),'reticulo de rectas')
    grados=Counter(p for L in lineas for p in L);N=sum(pesos.values());h=Counter()
    for k in range(3,N+1):
        spanning=comb(N,k)-sum(comb(sum(pesos[p] for p in L),k) for L in lineas)+sum((grados[p]-1)*comb(w,k) for p,w in pesos.items())
        exigir(spanning>=0,'conteo rango tres')
        for j in range(k-2):h[N-k+j]+=spanning*(-1)**j*comb(k-3,j)
    exigir(all(v>=0 for v in h.values()),'h negativo')
    return +h


def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('--salida',type=Path,required=True)
    ap.add_argument('--tope-total',type=int,default=90)
    ap.add_argument('--consulta-ms',type=int,default=2000)
    ap.add_argument('--modelos',type=int,default=2)
    ap.add_argument('--repeticiones',type=int,default=2)
    args=ap.parse_args();exigir(args.tope_total>0 and args.consulta_ms>0,'topes positivos')
    signal.alarm(args.tope_total);inicio=time.monotonic();stats=Counter();registros=[]
    perfiles=[[3],[3,2],[2,2],[2,2,2],[3,3,2,2],[5,5,5,3,3,2],[7,5,3,2],
              [5,5,5,2,2,2,2],[4,4,4,4,4,1,1],[4,4,3,3,3,1,1],
              [2,2,2,2,2,2],[5,5,3,3,1,1,1],[7,7,5,5,3,3,2,2],[5,5,5,2]]
    nota=Path(__file__).with_name('RESULTADO.md')
    out=dict(revision_humana=False,arquitectura='SMT conjunto por bloque; reticulo original para Tutte',
        sha_nota=sha256(nota.read_bytes()).hexdigest(),sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),
        z3=z3.get_version_string(),parametros=vars(args)|{'salida':'externa'},registros=registros)
    def guardar(estado):
        out.update(estado=estado,segundos=round(time.monotonic()-inicio,3),estadisticas=dict(stats))
        args.salida.parent.mkdir(parents=True,exist_ok=True)
        tmp=args.salida.with_suffix('.tmp');tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    i=0
    try:
        for rep in range(args.repeticiones):
            for ws in perfiles:
                for mezclar in [False,True]:
                    semilla=91207+i;i+=1
                    masas,pares=geometria(ws,semilla,mezclar)
                    for modo in (['cuotas','flujo'] if mezclar else ['real','cuotas','flujo']):
                        cols,libres=cuotas(ws,masas,pares,modo);pivotes=sorted(ws,reverse=True)
                        grupos={B:{j:u for j,u in cols.items() if u[2]==B} for B in set(ws)}
                        problemas={B:problema_bloque(B,pivotes,cs,args.consulta_ms) for B,cs in grupos.items()}
                        want=hilbert_original(ws,masas,pares)
                        rec=dict(i=i,semilla=semilla,ws=ws,mezclar=mezclar,modo=modo,modelos=0)
                        registros.append(rec);anteriores={}
                        for k in range(args.modelos):
                            bloques={}
                            for B,prob in problemas.items():
                                if not grupos[B]:bloques[B]=([], [set() for _ in ws]);continue
                                estado,tabla=modelo_bloque(prob,semilla*101+k)
                                if estado=='unsat' and B in anteriores:tabla=anteriores[B]
                                else:exigir(estado=='sat','SMT sin tabla',estado,ws,modo,B,cols)
                                bloques[B]=tabla;anteriores[B]=tabla
                            got,tamano,comps=ideal(ws,masas,cols,libres,bloques)
                            exigir(got==want,'Tutte',ws,masas,pares,got,want)
                            testigo=dict(composiciones=comps,masas=masas,pares=[[x,y,j] for (x,y),j in pares.items()],
                                         columnas=cols,bloques={B:dict(orden=o,filas=[sorted(f) for f in fs]) for B,(o,fs) in bloques.items()})
                            rec.setdefault('sha_modelos',[]).append(sha256(json.dumps(testigo,sort_keys=True).encode()).hexdigest())
                            if not k:rec['primer_testigo']=testigo
                            rec['modelos']+=1;stats['ideales']+=1;stats['monomios']+=tamano
                            stats['cuotas']+=int(modo!='real');stats['flujo']+=int(modo=='flujo');stats['mezcla_original']+=int(mezclar)
                            stats['BB_sobre_matching']+=int(any(A==B and p>len([w for w in ws if w==B])//2 for g,A,B,p in cols.values()))
                            stats['BB_sobre_cota_suficiente']+=int(any(A==B and p>(ws.count(B)+1)//2 for g,A,B,p in cols.values()))
                            stats['AB_sobre_matching']+=int(any(A>B and p>min(ws.count(A),ws.count(B)) for g,A,B,p in cols.values()))
                        stats['casos']+=1;guardar('en_curso')
                        print(json.dumps({k:v for k,v in rec.items() if k!='primer_testigo'}),flush=True)
        guardar('completo_lote')
    except Exception as e:
        out['error']=repr(e);guardar('fallo');raise
    print(json.dumps(dict(stats)),flush=True)


if __name__=='__main__':main()
