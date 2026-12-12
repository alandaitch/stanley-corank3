"""Control independiente del salto: incidencias, cadenas, ideales y Tutte.

Codex. Ningún humano revisó este código. No importa constructores históricos.
Las notas originales sólo se leen para registrar su huella.
Usar cola compartida, un núcleo, topes y checkpoint fuera del repositorio.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
from math import comb
from pathlib import Path
import json
import signal
import time


def exigir(cond,*dato):
    if not cond:raise ArithmeticError(dato)


def limpiar(p):return Counter({k:v for k,v in p.items() if v})


def completar(m,largas):
    lineas=[];vistas=set()
    for L in largas:
        L=tuple(sorted(set(L)))
        if len(L)<2:continue
        for e in combinations(L,2):
            exigir(e not in vistas,'dos rectas comparten pareja',e)
            vistas.add(e)
        lineas.append(L)
    lineas += [e for e in combinations(range(m),2) if e not in vistas]
    cuentas=Counter(e for L in lineas for e in combinations(L,2))
    exigir(len(cuentas)==comb(m,2) and all(v==1 for v in cuentas.values()),'incidencias incompletas')
    exigir(max(map(len,lineas))<m,'rango menor que tres')
    return lineas


def td5():
    # TD(5,5): cinco grupos, y las 25 gráficas y=ax+b sobre F_5.
    # Se agregan dos puntos al primer rayo y uno al segundo.
    grupos=[[1+5*x+y for y in range(5)] for x in range(5)]
    grupos[0]+=[26,27];grupos[1]+=[28]
    rectas=[(0,)+tuple(G) for G in grupos]
    rectas += [tuple(1+5*x+(a*x+b)%5 for x in range(5)) for a in range(5) for b in range(5)]
    return 29,0,completar(29,rectas)


def datos(m,p,lineas,q,fraccion):
    Q=[tuple(x for x in L if x!=p) for L in lineas if len(L)-int(p in L)>=2]
    puntosQ=[x for x in range(m) if x!=p]
    cuenta=Counter(tuple(sorted(e)) for L in Q for e in combinations(L,2))
    exigir(len(cuenta)==comb(m-1,2) and all(v==1 for v in cuenta.values()),'rectas Q')
    rayos=sorted((tuple(x for x in L if x!=p) for L in lineas if p in L),key=lambda L:(-len(L),L))
    ext=[L for L in lineas if p not in L]
    L0=max(ext,key=lambda L:(len(L),L));K=len(L0);W=m-1;k=W-K
    f=next(L for L in rayos if len(L)==3) if m in (43,48) else rayos[2]
    T=[L for L in rayos if L!=f]
    excluir=set(T);D=[L for L in Q if L!=L0 and L not in excluir]
    h=max(map(len,T))-1
    z=lambda i:sum(max(0,len(L)-i) for L in T)
    demanda=lambda i:sum(max(0,len(L)-1-i) for L in D)
    J=max(map(len,D))-2
    x=k-z(q+1) if fraccion=='lleno' else (k-z(q+1))//2
    exigir(2<=q<J and 0<=x<=k-z(q+1) and z(q+1)+x>0,'dominio salto')
    c=[]
    for i in range(1,max(q,h)+1):
        a=k if i<q else z(q+1)+x if i==q else z(i+1)
        if a:c.append(a)
    nu=[demanda(i)+z(i+1)-k if i<q else demanda(i)-x if i==q else demanda(i) for i in range(1,J+1)]
    filas=[k]*K+list(range(1,k))
    for i,a in enumerate(c):
        for _ in range(2 if not i else 1):
            exigir(a in filas,'retiro forzado imposible',a,c)
            filas.remove(a)
    r=K-q-int(c[q-1]==k);H0=max(0,h-q-1)+int(c[q-1]<k)
    exigir(filas.count(k)==r,'r');exigir(sum(a not in filas for a in range(1,k))==H0,'huecos')
    b=len(Q)-1
    exigir(sum(filas)-(2*nu[0]+sum(nu[1:]))==b,'identidad de area')
    exigir(nu[-1]>0 and all(a>b for a,b in zip(nu,nu[1:])),'demandas no decrecen',nu)
    exigir(k>=H0+J+1,'N1')
    mayores=sorted(filas,reverse=True)
    exigir(len(mayores)>=J+1 and all(mayores[j]>=k-j for j in range(J+1)),'N2')
    deltas=[demanda(q-1)-demanda(q)-(k-z(q))+x,demanda(q)-demanda(q+1)-x]
    testigos=[]
    for i,delta in zip((q,q+1),deltas):
        if i==q and c[q-1]==k:testigos.append('automatico');continue
        v=next((v for v in (1,delta) if 1<=v<=delta and nu[i-1]-k<=comb(v,2)-i*v),None)
        exigir(v is not None,'N3 en salto',i,delta,nu);testigos.append(v)
    return dict(m=m,p=p,lineas=lineas,Q=Q,puntosQ=puntosQ,rayos=rayos,ext=ext,L0=L0,K=K,W=W,k=k,f=f,T=T,
                q=q,x=x,h=h,J=J,D=D,c=c,nu=nu,filas=filas,b=b,H0=H0,r=r,testigos=testigos)


def cadenas_T(filas,k,necesidad):
    libres=sorted(filas,reverse=True);nu=list(necesidad);p=len(nu);salida=[];registro=[]
    while any(nu):
        exigir(len(libres)>p,'T sin filas',libres,nu,p)
        u=[min(k,libres[p]+p-i) for i in range(p+1)]
        q=0
        while q<p and nu[q]>=u[q+1]:q+=1
        cadena=[];desperdicio=0
        if q:
            desperdicio=sum(libres[i]-u[i] for i in range(q+1))+u[0]-u[1]
            libres=libres[q+1:]
            for i in range(q):nu[i]-=u[i+1];cadena.append(u[i+1])
        for i in range(q,p):
            rho=nu[i]
            if not rho:continue
            for _ in range(2 if i==0 else 1):
                suficientes=[a for a in libres if a>=rho]
                exigir(suficientes,'T salida imposible',rho)
                a=min(suficientes);libres.remove(a);desperdicio+=a-rho
            cadena.append(rho);nu[i]=0
        if cadena:salida.append(cadena)
        registro.append(dict(p=p,q=q,ofertas=u,pago=cadena,desperdicio=desperdicio))
        p=q
    return salida,registro


def pisos_Q(d):
    resto,log=cadenas_T(d['filas'],d['k'],d['nu'])
    cadenas=[d['c']]+resto;k=d['k'];W=d['W']
    for c in cadenas:
        exigir(all(1<=a<=k for a in c),'etiqueta fuera de rango')
        exigir(all(a>b or a==b==k for a,b in zip(c,c[1:])),'cadena no decrece',c)
    niveles=max(map(len,cadenas))
    for i in range(1,niveles+1):
        suma=sum(c[i-1] for c in cadenas if len(c)>=i)
        objetivo=sum(max(0,len(L)-1-i) for L in d['Q'] if L!=d['L0'])
        exigir(suma==objetivo,'C1',i,suma,objetivo)
    for s in range(1,k+1):
        exigir(sum(1+sum(a>=s for a in c) for c in cadenas if c[0]>=s)<=W-s,'C2',s)
    pared=[(1+len(cadenas[i]),i) for i in range(1,len(cadenas))]
    ocupada=sum(w for w,i in pared)+1+len(cadenas[0])
    exigir(ocupada<=W-1,'primera masa')
    pared += [(1,None)]*(W-1-ocupada)+[(1+len(cadenas[0]),0)]
    pisos=[]
    for s in range(1,k+1):
        comp=[w for w,i in pared]
        exigir(sum(comp)==W-s and len(comp)>=2,'masa o dos partes',s,comp)
        exigir(comp[-1]==1+sum(a>=s for a in cadenas[0]),'ultima forzada',s)
        pisos.append(comp)
        if s==k:break
        afectados=[i for i,(w,c) in enumerate(pared) if c is not None and s in cadenas[c]]
        nueva=[]
        for i,(w,c) in enumerate(pared):
            if i in afectados:
                exigir(cadenas[c].count(s)==1 and w>=2,'pierde mas de uno')
                nueva.append((w-1,c if w>2 else None))
                if i!=afectados[-1]:nueva.append((1,None))
            else:nueva.append((w,c))
        if not afectados:
            idx=next((i for i,x in enumerate(nueva) if x==(1,None)),None)
            exigir(idx is not None,'sin unidad para perder');nueva.pop(idx)
        pared=nueva
    return pisos,cadenas,log


def ideal_pisos(pisos):
    G=set();anterior=None
    for z,fila in enumerate(pisos):
        M=sum(fila);l=0;E=set()
        for a in fila[:-1]:
            l+=a
            E.update((x,y) for x in range(M-l) for y in range(l))
        exigir(anterior is None or E<=anterior,'escaleras no anidadas',z)
        G.update((x,y,z) for x,y in E);anterior=E
    return G


def torre(d):
    theta=d['q']+1
    altos=sorted((i for L in d['T'] for i in range(theta,len(L))),reverse=True)
    js=altos[:]
    for L in sorted(d['T'],key=lambda L:-min(theta,len(L))):js.extend(range(min(theta,len(L))-1,-1,-1))
    exigir(Counter(js)==Counter(i for L in d['T'] for i in range(len(L))),'multiconjunto torre')
    exigir(js[-1]==0 and all(b>=a-1 for a,b in zip(js,js[1:])),'torre no es ideal')
    return js


def revisar_ideal(G,grado=None):
    h=Counter();maximos=[]
    for u in G:
        h[sum(u)]+=1;maximal=True
        for i in range(len(u)):
            v=list(u);v[i]-=1
            exigir(not u[i] or tuple(v) in G,'divisor ausente',u,i)
            v[i]+=2
            if tuple(v) in G:maximal=False
        if maximal:
            maximos.append(u)
            exigir(grado is None or sum(u)==grado,'pureza',u,grado)
    return h,maximos


def h_rectas(pesos,lineas,rango=3):
    N=sum(pesos.values());h=Counter()
    grados=Counter(p for L in lineas for p in L)
    for k in range(rango,N+1):
        spanning=comb(N,k)-sum(comb(sum(pesos[p] for p in L),k) for L in lineas)
        if rango==3:spanning+=sum((grados[p]-1)*comb(w,k) for p,w in pesos.items())
        exigir(spanning>=0,'conteo de generadores',rango,k)
        for i in range(k-rango+1):h[N-k+i]+=spanning*(-1)**i*comb(k-rango,i)
    exigir(all(v>=0 for v in h.values()),'h negativo')
    return limpiar(h)


def dilatar(G,w):
    r=len(next(iter(G)))
    return {tuple(w*a+b for a,b in zip(e,v)) for e in G for v in product(range(w),repeat=r)}


def factor(p,r):
    out=Counter()
    for k,v in p.items():
        for j in range(r+1):out[k+j]+=v*(-1)**j*comb(r,j)
    return limpiar(out)


def identidad_a_formal(d,hB,hG,w):
    # Comparamos coeficientes en A=y^a de (1-y)^3 H_N.
    W=d['W'];t=len(d['rayos']);ext=d['ext']
    constante=Counter({0:1,w*W:t-1})
    for L in d['rayos']:constante[w*(W-len(L))]-=1
    coefA=Counter({w*(W-1):sum(map(len,ext)),w*W:-sum(len(L)-1 for L in ext)})
    for L in ext:coefA[w*(W-len(L))]-=1
    const_ideal=factor(hB,2)
    exigir(const_ideal==limpiar(constante),'coeficiente constante en y^a')
    Aideal=factor(hG,3)
    for k,v in const_ideal.items():Aideal[k]-=v
    exigir(limpiar(Aideal)==limpiar(coefA),'coeficiente de y^a')


def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('--salida',type=Path,required=True)
    ap.add_argument('--tope-total',type=int,default=90)
    args=ap.parse_args();exigir(args.tope_total>0,'tope positivo');signal.alarm(args.tope_total)
    inicio=time.monotonic();base=Path(__file__).resolve().parents[2]
    fuente=base/'avances-2026-11-29/pared/registros/caza_union_52_resisten.json'
    muestras=[]
    for c in json.loads(fuente.read_text()):muestras.append(('historico_'+str(c['m']),c['m'],c['p'],completar(c['m'],c['R']),4))
    m,p,L=td5();muestras.append(('tipo_II_TD5_mas_tres',m,p,L,2))
    stats=Counter();registros=[]
    out=dict(revision_humana=False,sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),
             sha_notas={n:sha256(Path(__file__).with_name(n).read_bytes()).hexdigest() for n in ['RESULTADO.md','DENSO_GENERAL.md','ASINTOTICO.md']},
             sha_fuente_historica=sha256(fuente.read_bytes()).hexdigest(),registros=registros)
    def guardar(estado):
        out.update(estado=estado,segundos=round(time.monotonic()-inicio,3),estadisticas=dict(stats))
        args.salida.parent.mkdir(parents=True,exist_ok=True);tmp=args.salida.with_suffix('.tmp')
        tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    try:
        for nombre,m,p,lineas,q in muestras:
            for fraccion in ['lleno','intermedio']:
                d=datos(m,p,lineas,q,fraccion);pisos,cadenas,log=pisos_Q(d)
                G=ideal_pisos(pisos);hG,maxG=revisar_ideal(G,d['W']-3)
                exigir(hG==h_rectas({i:1 for i in d['puntosQ']},d['Q']),'Tutte Q unitario')
                js=torre(d);W=d['W']
                B={(y,z) for z,j in enumerate(js) for y in range(W-z-1-j)}
                hB,maxB=revisar_ideal(B)
                cara={(y,z) for x,y,z in G if x==0}
                exigir(cara<=B,'G1')
                exigir(all(u in cara for u in maxB if sum(u)<W-2),'G2')
                exigir(hB==h_rectas({i:1 for i in d['puntosQ']},d['rayos'],2),'Tutte contraccion')
                rec=dict(nombre=nombre,m=m,q=q,x=d['x'],fraccion=fraccion,K=d['K'],k=d['k'],h=d['h'],J=d['J'],b=d['b'],
                    rayos=[len(L) for L in d['rayos']],L0=list(d['L0']),f=list(d['f']),demanda=d['nu'],forzada=d['c'],
                    testigos_N3=d['testigos'],r=d['r'],H0=d['H0'],cadenas=cadenas,rondas=log,pisos=pisos,
                    monomios_G=len(G),monomios_B=len(B),maximos_G=sorted(maxG),maximos_B=sorted(maxB),pesos=[])
                registros.append(rec)
                for w in [1,2]:
                    Gw=G if w==1 else dilatar(G,w);Bw=B if w==1 else dilatar(B,w)
                    HG,mg=revisar_ideal(Gw,w*W-3);HB,mb=revisar_ideal(Bw)
                    exigir(HG==h_rectas({i:w for i in d['puntosQ']},d['Q']),'Tutte Q dilatado',w)
                    exigir(HB==h_rectas({i:w for i in d['puntosQ']},d['rayos'],2),'Tutte P dilatado',w)
                    Cw={(y,z) for x,y,z in Gw if x==0}
                    exigir(Cw<=Bw and all(u in Cw for u in mb if sum(u)<w*W-2),'pegado dilatado',w)
                    identidad_a_formal(d,HB,HG,w);stats['identidades_para_todo_a']+=1
                    for a in [1,2,7,19]:
                        I={(x,y,z) for y,z in Bw for x in range(a)}|{(x+a,y,z) for x,y,z in Gw}
                        HI,mi=revisar_ideal(I,w*W+a-3)
                        pesos={i:(a if i==p else w) for i in range(m)}
                        exigir(HI==h_rectas(pesos,lineas),'Tutte original',nombre,fraccion,w,a)
                        rec['pesos'].append(dict(w=w,a=a,monomios=len(I),maximos=len(mi),sha_h=sha256(json.dumps(sorted(HI.items())).encode()).hexdigest()))
                        stats['ideales_N']+=1;stats['monomios_N']+=len(I)
                    stats['ideales_Q']+=1;stats['monomios_Q']+=len(Gw)
                    guardar('en_curso')
                stats['casos']+=1
                print(json.dumps({k:v for k,v in rec.items() if k not in ['cadenas','rondas','pisos','maximos_G','maximos_B']}),flush=True)
        guardar('completo')
    except Exception as e:
        out['error']=repr(e);guardar('fallo');raise
    print(json.dumps(dict(stats)),flush=True)


if __name__=='__main__':main()
