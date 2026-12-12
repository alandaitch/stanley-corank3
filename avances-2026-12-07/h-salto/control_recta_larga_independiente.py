"""RECTA_LARGA: núcleo MT, paredes y pegado por regiones disjuntas.

Codex. Ningún humano revisó este código. Armado propio desde incidencias.
Sólo reutiliza los controles monomiales y de Tutte de control_ideales.py.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
from pathlib import Path
import json
import signal
import time
from control_ideales import exigir,completar,revisar_ideal,h_rectas


def geometria(caso):
    k=4 if caso.startswith('tres') or caso=='dos_seis_remanentes' else 3 if caso=='dos_cuatro' else 2
    av=[1,3,2] if caso.startswith('tres') else [1,4] if caso=='dos_cuatro' else []
    m=15 if caso.startswith('tres') else 9 if caso=='dos_seis_remanentes' else 7 if caso=='dos_cuatro' else 5
    U=list(range(m));V=list(range(m,m+len(av)));O=list(range(m+len(av),m+len(av)+k))
    a=len(U)+len(V)+len(O);A=list(range(a,a+(3 if caso.startswith('tres') else 2)))
    M=U+V;largas=[M]
    if caso=='tres_torres':
        p,q,r=A
        largas += [[p,r,V[0],O[0]],[q,r,V[1],O[1]], [r,U[0],O[2],O[3]],
                   [U[1],O[0],O[1]],[V[2],O[0],O[2]],[p,q,U[2]]]
    elif caso.startswith('tres_ordinaria'):
        p,q,r=A
        if caso.endswith('derecha'):p,q=q,p
        largas += [[p,r,U[0],O[0],O[1]],[q,r,V[1],O[2]],
                   [r,U[1],O[3]],[V[0],O[0],O[2]],[U[2],O[1],O[3]]]
    elif caso=='dos_cuatro':
        p,q=A;largas += [[U[0]]+O,[p,q,V[0],O[0]]]
    elif caso=='dos_seis_remanentes':
        p,q=A
        largas += [[U[i],x,y] for i,(x,y) in enumerate(combinations(O,2))]+[[p,q,U[6]]]
    else:largas += [[U[0]]+O]
    N=completar(A[-1]+1,largas)
    exigir(not any(set(A)<=set(L) for L in N) if len(A)==3 else True,'excepciones colineales')
    Q=set(M+O)
    lineasQ=[tuple(x for x in L if x in Q) for L in N if len(set(L)&Q)>=2]
    cuenta=Counter(tuple(sorted(e)) for L in lineasQ for e in combinations(L,2))
    exigir(len(cuenta)==len(Q)*(len(Q)-1)//2 and all(v==1 for v in cuenta.values()),'incidencias Q')
    return dict(caso=caso,k=k,m=m,av=av,U=U,V=V,O=O,A=A,M=M,Q=Q,N=N,LQ=lineasQ)


def clases(d,p):
    cs=[tuple(x for x in L if x in d['Q']) for L in d['N'] if p in L and set(L)&d['Q']]
    exigir(Counter(x for C in cs for x in C)==Counter(d['Q']),'clases no particionan Q')
    return cs


def escalera(fila,invertir=False):
    M=sum(fila);l=0;E=set()
    for a in fila[:-1]:
        l+=a
        E.update((x,y) for x in range(l) for y in range(M-l))
    return {(y,x) for x,y in E} if invertir else E


def construir(d,w):
    k=d['k'];V=d['V'];A=d['A'];pesos={x:w for x in d['Q']}
    pesos.update(zip(V,d['av']));W=sum(pesos.values())
    torres={}
    for v in V:
        rayos=[len(set(L)&set(d['O'])) for L in d['LQ'] if v in L and set(L)!=set(d['M'])]
        h=max([0]+[g-1 for g in rayos]);z=[sum(max(0,g-c) for g in rayos) for c in range(1,h+1)]
        torres[v]=[sum(t>=s for t in z) for s in range(1,k+1)]
    S=sum(js[0] for js in torres.values())
    exigir(d['m']>=3*k+S+2 if len(A)==3 else d['m']>=max(2*k+1,S+k-1),'hipotesis multiplicidad')
    csR=clases(d,A[2]) if len(A)==3 else []
    sep=[C for C in csR if not(set(C)&set(V)) and len(C)>=2]
    rem=[L for L in d['LQ'] if set(L)!=set(d['M']) and not(set(L)&set(V)) and L not in sep]
    J=max([0]+[len(L)-2 for L in rem])
    E=[sum(max(0,len(L)-1-i) for L in rem) for i in range(1,J+1)]
    cadenas={};restantes=[];sep_id={}
    for t in range((max(E) if E else 0)//k+1):
        c=[min(k,max(0,e-t*k)) for e in E];c=[a for a in c if a]
        if c:
            j=len(cadenas);cadenas[j]=c;restantes.append(j)
    for C in sep:
        if len(C)>=3:
            j=len(cadenas);cadenas[j]=list(range(len(C)-2,0,-1));sep_id[C]=j
    def masa(item,s=1):
        tipo,j=item
        if tipo=='T':return pesos[j]+w*torres[j][s-1]
        if tipo=='C':
            c=cadenas[j]
            return w*(1+sum(a>=s for a in c)) if c[0]>=s else 0
        return w
    arena=('S',None)
    paredR=[]
    if len(A)==3:
        p,q,r=A
        rp=next((C for C in csR if any(p in L and r in L and set(C)<=set(L) for L in d['N'])),None)
        rq=next((C for C in csR if any(q in L and r in L and set(C)<=set(L) for L in d['N'])),None)
        exigir(rp is None or rp!=rq,'extremos iguales')
        unidades=[C for C in csR if len(C)==1 and C[0] not in V and C not in (rp,rq)]
        especiales=[C for C in csR if C not in unidades]
        orden=([rp] if rp is not None else [])+[C for C in especiales if C not in (rp,rq)]+([rq] if rq is not None else [])
        bloques=[]
        for C in orden:
            v=next((x for x in C if x in V),None)
            if v is not None:
                h=torres[v][0];t=len(set(C)&set(d['O']));pi=[('T',v)];pared=[sum(pesos[x] for x in C)]
                if t==h+1:pi.append(arena)
                else:
                    exigir(t<=h,'t frente a h')
                    for _ in range(h-t):exigir(unidades,'faltan unidades pared');unidades.pop();pared.append(w)
            elif len(C)>=3:pi=[('C',sep_id[C]),arena];pared=[len(C)*w]
            elif len(C)==2:pi=[arena,arena];pared=[2*w]
            else:pi=[arena];pared=[w]
            if C==rq:pi.reverse();pared.reverse()
            exigir(sum(masa(it) for it in pi)==sum(pared),'trozo no tiene igual masa',C)
            bloques.append((C,pi,pared))
        centro=[('C',j) for j in restantes]
        ocupado=sum(masa(it) for C,pi,pa in bloques for it in pi)+sum(masa(it) for it in centro)
        falta=W-w-ocupado;exigir(falta>=w and falta%w==0,'arena central',falta)
        centro += [arena]*(falta//w)
        izq=[b for b in bloques if b[0]!=rq];der=[b for b in bloques if b[0]==rq]
        items=[it for C,pi,pa in izq for it in pi]+centro+[it for C,pi,pa in der for it in pi]
        paredR=[a for C,pi,pa in izq for a in pa]+[w]*len(unidades)+[a for C,pi,pa in der for a in pa]
        exigir(sum(paredR)==W,'masa pared r')
    else:
        items=[('T',v) for v in V]+[('C',j) for j in cadenas]
        falta=W-w-sum(masa(it) for it in items);exigir(falta>=0 and falta%w==0,'arena inicial')
        items += [arena]*(falta//w)
    usados=[it for it in items if it[0]!='S']
    exigir(Counter(usados)==Counter([('T',v) for v in V]+[('C',j) for j in cadenas]),'items duplicados o ausentes')
    pisos=[]
    for s in range(1,k+1):
        fila=[masa(it,s) for it in items]
        exigir(all(fila) and sum(fila)==W-s*w and len(fila)>=2,'masa o partes',s,fila)
        pisos.append(fila)
        if s==k:break
        afectados=[i for i,it in enumerate(items) if it[0]!='S' and masa(it,s)>masa(it,s+1)]
        nuevos=[]
        for i,it in enumerate(items):
            if i not in afectados:nuevos.append(it);continue
            nuevo=masa(it,s+1)
            if nuevo:nuevos.append(it);nuevos.append(arena)
            else:nuevos.extend([arena,arena])
            if i==afectados[-1]:nuevos.pop()
        if not afectados:
            idx=next((i for i,it in enumerate(nuevos) if it==arena and 0<i<len(nuevos)-1),None)
            exigir(idx is not None,'no queda arena interior');nuevos.pop(idx)
        items=nuevos
    G=set();ant=None
    for i,fila in enumerate(pisos):
        B=escalera(fila);exigir(ant is None or B<=ant,'pisos no anidados',i)
        G.update((x,y,z) for x,y in B for z in range(i*w,(i+1)*w));ant=B
    caras={};ordenes={}
    for i,p in enumerate(A):
        if i==2:
            fila=paredR
        else:
            cs=clases(d,p)
            otro=A[1-i]
            ultimo=next((C for C in cs if any(p in L and otro in L and set(C)<=set(L) for L in d['N'])),None)
            primero=None
            if len(A)==3:
                r=A[2];primero=next((C for C in cs if any(p in L and r in L and set(C)<=set(L) for L in d['N'])),None)
            exigir(primero is None or primero!=ultimo,'clases laterales coinciden')
            unidades=[C for C in cs if len(C)==1 and C[0] in d['U'] and C not in (primero,ultimo)]
            exigir(len(unidades)>=k,'faltan unidades laterales')
            orden=([primero] if primero is not None else [])+unidades[:k]
            orden += [C for C in cs if C not in orden and C!=ultimo]
            if ultimo is not None:orden.append(ultimo)
            exigir(len(orden)==len(cs),'clases pared repetidas')
            fila=[sum(pesos[x] for x in C) for C in orden]
        exigir(sum(fila)==W,'masa de cara')
        caras[i]=escalera(fila,invertir=(i<2));ordenes[i]=fila
    return G,caras,pesos,W,dict(pisos=pisos,paredes=ordenes,S=S,cadenas=cadenas,separadas=[list(C) for C in sep],E_restante=E)


def pegar(G,caras,d,pesos,W,ap):
    A=d['A'];n=len(A);umbrales=list(ap)+[0]*(3-n);I=set()
    aristas={}
    for i,j in combinations(range(n),2):
        L=next(L for L in d['N'] if A[i] in L and A[j] in L)
        masa=sum(pesos[x] for x in L if x in pesos);eje=next(a for a in range(3) if a not in (i,j))
        longitud=W-masa;exigir(longitud>0,'arista vacia')
        proys=[]
        for v in (i,j):
            ejes=[a for a in range(3) if a!=v];ix=ejes.index(eje)
            proy={u[ix] for u in caras[v]}
            exigir(proy<=set(range(longitud)),'arista no contiene cara',i,j,v,masa)
            proys.append(len(proy))
        exigir(not masa or longitud in proys,'falta igualdad de arista',i,j,masa)
        aristas[i,j]=(longitud,masa)
    for i,B in caras.items():
        ejes=[a for a in range(3) if a!=i]
        exigir({tuple(u[a] for a in ejes) for u in G}<=B,'proyeccion G no cabe',i)
    for mask in range(1<<n):
        S=[i for i in range(n) if mask>>i&1];libres=[a for a in range(3) if a not in S]
        if not S:pieza=G
        elif len(S)==1:pieza=caras[S[0]]
        elif len(S)==2:pieza={(t,) for t in range(aristas[tuple(S)][0])}
        else:pieza={()}
        for u in pieza:
            for bajos in product(*(range(umbrales[i]) for i in S)):
                v=[0]*3
                for a,t in zip(libres,u):v[a]=t+umbrales[a]
                for a,t in zip(S,bajos):v[a]=t
                I.add(tuple(v))
    return I,aristas


def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument('--salida',type=Path,required=True);ap.add_argument('--tope-total',type=int,default=90)
    args=ap.parse_args();signal.alarm(args.tope_total);inicio=time.monotonic();registros=[];stats=Counter()
    aqui=Path(__file__).parent
    out=dict(revision_humana=False,sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),
       sha_dependencia=sha256((aqui/'control_ideales.py').read_bytes()).hexdigest(),
       sha_notas={n:sha256((aqui/n).read_bytes()).hexdigest() for n in ['RECTA_LARGA.md','CUBO.md']},registros=registros)
    def guardar(estado):
        out.update(estado=estado,segundos=round(time.monotonic()-inicio,3),estadisticas=dict(stats))
        args.salida.parent.mkdir(parents=True,exist_ok=True);tmp=args.salida.with_suffix('.tmp')
        tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    try:
        for caso in ['tres_torres','tres_ordinaria_izquierda','tres_ordinaria_derecha','dos_cuatro','dos_sin_clase','dos_seis_remanentes']:
            d=geometria(caso)
            for w in [1,2]:
                G,B,pesos,W,testigo=construir(d,w)
                HG,maxG=revisar_ideal(G,W-3);exigir(HG==h_rectas(pesos,d['LQ']),'Tutte Q')
                for i,C in B.items():
                    HC,mc=revisar_ideal(C,W-2)
                    exigir(HC==h_rectas(pesos,clases(d,d['A'][i]),2),'Tutte cara',i)
                especiales=[1,2,4][:len(d['A'])]
                I,aristas=pegar(G,B,d,pesos,W,especiales)
                H,maxI=revisar_ideal(I,W+sum(especiales)-3)
                pesosN=pesos|dict(zip(d['A'],especiales))
                exigir(H==h_rectas(pesosN,d['N']),'Tutte N',caso,w)
                rec=dict(caso=caso,w=w,k=d['k'],m=d['m'],a_V=d['av'],a_A=especiales,W=W,
                         monomios_G=len(G),monomios_N=len(I),maximos_N=len(maxI),
                         aristas=[dict(i=i,j=j,longitud=l,masa=c) for (i,j),(l,c) in aristas.items()],testigo=testigo,
                         geometria=dict(M=d['M'],V=d['V'],O=d['O'],A=d['A'],lineas=d['N']))
                registros.append(rec);stats['ideales_N']+=1;stats['monomios_N']+=len(I);stats['monomios_Q']+=len(G)
                guardar('en_curso');print(json.dumps({k:v for k,v in rec.items() if k not in ('testigo','geometria')}),flush=True)
        guardar('completo')
    except Exception as e:out['error']=repr(e);guardar('fallo');raise
    print(json.dumps(dict(stats)),flush=True)


if __name__=='__main__':main()
