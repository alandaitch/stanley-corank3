"""STEINER_RECTA: reimplementación de pisos periódicos y pegado completo.
Codex. Ningún humano revisó este código. No importa constructores de pilas.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
from pathlib import Path
import json,signal,time
from control_ideales import exigir,completar,revisar_ideal,h_rectas


def plano(orden,afin,dimension=2):
    def add(a,b):return a^b if orden==4 else (a+b)%orden
    def mul(a,b):
        if orden!=4:return a*b%orden
        c=0
        while b:
            if b&1:c^=a
            b>>=1;a<<=1
            if a&4:a^=7
        return c
    def inv(a):
        return next(b for b in range(1,orden) if mul(a,b)==1)
    def normal(v):
        a=next(x for x in v if x);z=inv(a)
        return tuple(mul(z,x) for x in v)
    if afin:
        puntos=list(product(range(orden),repeat=dimension));ids={v:i for i,v in enumerate(puntos)}
        direcciones=sorted({normal(v) for v in puntos if any(v)})
        lineas={tuple(sorted(ids[tuple(add(x,mul(t,d)) for x,d in zip(p,v))] for t in range(orden))) for p in puntos for v in direcciones}
    else:
        puntos=sorted({normal(v) for v in product(range(orden),repeat=dimension+1) if any(v)});ids={v:i for i,v in enumerate(puntos)}
        lineas=set()
        for p,v in combinations(puntos,2):
            L={ids[normal(tuple(add(mul(a,x),mul(b,y)) for x,y in zip(p,v)))] for a,b in product(range(orden),repeat=2) if a or b}
            lineas.add(tuple(sorted(L)))
    lineas=completar(len(puntos),sorted(lineas))
    exigir(len(set(map(len,lineas)))==1,'no Steiner')
    return len(puntos),lineas


def escalera(comp):
    M=sum(comp);l=0;E=set()
    for a in comp[:-1]:
        l+=a;E.update((x,y) for x in range(l) for y in range(M-l))
    return E


def periodo(q,repetir=None,completo=True,especial=False):
    if especial:return [q-1,q-1]+list(range(q-2,(q+1)//2-1,-1))+[None]*(q-(2+(q-2)-((q+1)//2)+1))
    seq=[]
    for e in range(q-1,0,-1):
        seq.append(e)
        if e==repetir:seq.append(e)
    return seq+[None]*(q-len(seq))


def programas(q,t,b):
    R=(t-2)*(t-3)//2;d=t-q-1;X=b-(q+2)*t+2*q+1;D=b-3*t+2
    if not R:return [],dict(R=R,d=d,X=X,D=D)
    rep=[]
    if not d:
        for v in range(2,q-1):
            if v>q-v:continue
            rep += [v]*((q-2)//2 if v==q-v else q-2)
        exigir(len(rep)<=R,'repeticiones proyectivas')
        rep += [q-1]*(R-len(rep))
        seqs=[periodo(q,v) for v in rep]
    elif q==2:
        abiertos=D//2+1;exigir(0<=abiertos<=2*R,'q2')
        seqs=[]
        for _ in range(R):
            a=min(2,abiertos);abiertos-=a;seqs.append([1]*a+[None]*(2-a))
    elif D>=2*R:
        delta=D-2*R
        for v in range(2,q-1):
            if v>q-v:continue
            rep += [v]*(delta//2 if v==q-v else delta)
        rep += [q-1]*(delta+1)
        exigir(len(rep)==R-X+1 and len(rep)<=R,'repeticiones generales',q,t,b)
        seqs=[periodo(q,v) for v in rep]+[periodo(q)]*(R-len(rep))
    elif D%2==0:
        seqs=[periodo(q)]*(D//2)+[[q-1]+[None]*(q-1)]+[[None]*q]*(R-D//2-1)
    else:
        exigir(q%2==1,'paridad')
        seqs=[periodo(q)]*((D-1)//2)+[periodo(q,especial=True)]+[[None]*q]*(R-(D-1)//2-1)
    exigir(len(seqs)==R and all(len(s)==q for s in seqs),'cantidad de periodos')
    return seqs,dict(R=R,d=d,X=X,D=D)


def nucleo(n,N,L,p):
    q=len(L)-1;t=(n-1)//q;b=len(N);Q=set(range(n))-set(L)-{p};W=len(Q)
    LQ=[tuple(x for x in F if x in Q) for F in N if len(set(F)&Q)>=2]
    cuenta=Counter(e for F in LQ for e in combinations(F,2));exigir(len(cuenta)==W*(W-1)//2 and all(v==1 for v in cuenta.values()),'incidencias Q')
    K=q if t==q+1 else q+1;k=W-K
    Bpcomp=[q-1]*(q+1)+[q]*(t-q-1);BLcomp=[q-1]+[q]*(t-2)
    exigir(sum(Bpcomp)==sum(BLcomp)==W,'masas paredes')
    cortes=[];a=0
    for c in Bpcomp[:-1]:a+=c;cortes.append(a)
    seqs,meta=programas(q,t,b);mapa={};it=iter(seqs)
    for bloque in range(t-3):
        for per in range(t-3-bloque):mapa[bloque,per]=next(it)
    pisos=[]
    for s in range(1,k+1):
        delta=next(a for a in cortes if a>=s)-s
        comp=[a for a in [delta,q-1-delta] if a]
        t0,j=divmod(s,q);completos=t-2-t0-int(j>0)
        fase=(s-1)%q;per=(s-1)//q
        for bloque in range(completos):
            e=mapa[bloque,per][fase]
            comp += [q] if e is None else [e,q-e]
        if j:comp.append(q-j)
        exigir(sum(comp)==W-s and len(comp)>=2,'masa piso',s,comp)
        pisos.append(comp)
    partes=Counter(a for comp in pisos for a in comp)
    for mu in range(2,max(map(len,LQ))+1):
        exigir(partes[mu]==sum(len(F)>mu for F in LQ)-int(K>mu),'conteo de partes',q,t,mu,partes[mu])
    G=set();ant=None
    for z,comp in enumerate(pisos):
        E=escalera(comp);exigir(ant is None or E<=ant,'pisos no anidados',z,comp)
        G.update((x,y,z) for x,y in E);ant=E
    Bp={(y,z) for z,y in escalera(Bpcomp)};BL=escalera(BLcomp)
    exigir({(y,z) for x,y,z in G}<=Bp,'proyeccion Bp')
    exigir({(x,y) for x,y,z in G}<=BL,'proyeccion BL')
    HG,mg=revisar_ideal(G,W-3);exigir(HG==h_rectas({i:1 for i in Q},LQ),'h Q')
    return G,Bp,Q,LQ,W,q,t,dict(pisos=pisos,programas=seqs,meta=meta,Bp=Bpcomp,BL=BLcomp,K=K,k=k)


def dilatar(G,w):
    r=len(next(iter(G)))
    return {tuple(w*a+b for a,b in zip(u,v)) for u in G for v in product(range(w),repeat=r)}


def restringir(N,S):return [tuple(x for x in F if x in S) for F in N if len(set(F)&S)>=2]


def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument('--salida',type=Path,required=True);ap.add_argument('--tope-total',type=int,default=90)
    args=ap.parse_args();exigir(args.tope_total>0,'tope');signal.alarm(args.tope_total);inicio=time.monotonic();stats=Counter();registros=[]
    aqui=Path(__file__).parent
    out=dict(revision_humana=False,sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),
       sha_dependencia=sha256((aqui/'control_ideales.py').read_bytes()).hexdigest(),
       sha_nota=sha256((aqui/'STEINER_RECTA.md').read_bytes()).hexdigest(),registros=registros)
    def guardar(estado):
        out.update(estado=estado,segundos=round(time.monotonic()-inicio,3),estadisticas=dict(stats))
        args.salida.parent.mkdir(parents=True,exist_ok=True);tmp=args.salida.with_suffix('.tmp');tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    try:
        perfiles=[(a,b,2) for a,b in [(2,False),(3,False),(4,False),(5,False),(3,True),(4,True),(5,True)]]+[(4,True,3),(4,False,3)]
        for orden,afin,dimension in perfiles:
            n,N=plano(orden,afin,dimension);L=N[0];p=next(x for x in range(n) if x not in L)
            G,Bp,Q,LQ,W,q,t,testigo=nucleo(n,N,L,p)
            for w in ([1,2] if dimension==2 else [1]):
                pesos={i:w for i in Q};a=2 if w==1 else 1
                Gw=dilatar(G,w);Bw=dilatar(Bp,w)
                HG,mg=revisar_ideal(Gw,w*W-3);exigir(HG==h_rectas(pesos,LQ),'Q dilatado')
                P=[tuple(x for x in F if x in Q) for F in N if p in F and set(F)&Q]
                HB,mb=revisar_ideal(Bw,w*W-2);exigir(HB==h_rectas(pesos,P,2),'h pared p')
                I={(x+a,y,z) for x,y,z in Gw}|{(x,y,z) for y,z in Bw for x in range(a)}
                pesos[p]=a;actual=set(Q)|{p}
                HI,mi=revisar_ideal(I,sum(pesos.values())-3);exigir(HI==h_rectas(pesos,restringir(N,actual)),'h Q+p')
                BL=escalera([a+(q-1)*w]+[q*w]*(t-2))
                exigir({(x,y) for x,y,z in I}<=BL,'proyeccion posterior a p')
                sobreL={v:[1,3,2][i%3] for i,v in enumerate(L)};masaL=0
                for v in reversed(L):
                    comp=([masaL] if masaL else [])+[a+(q-1)*w]+[q*w]*(t-2)
                    E=escalera(comp);exigir({(x,y) for x,y,z in I}<=E,'pared de L no contiene')
                    av=sobreL[v];I={(x,y,z+av) for x,y,z in I}|{(x,y,z) for x,y in E for z in range(av)}
                    pesos[v]=av;actual.add(v);masaL+=av
                    HI,mi=revisar_ideal(I,sum(pesos.values())-3)
                    exigir(HI==h_rectas(pesos,restringir(N,actual)),'h insercion L',v)
                rec=dict(plano=('AG' if afin else 'PG')+'('+str(dimension)+','+str(orden)+')',dimension=dimension,n=n,q=q,t=t,w=w,a_p=a,
                         L=list(L),p=p,pesos_L=sobreL,monomios_Q=len(Gw),monomios_N=len(I),maximos_N=len(mi),testigo=testigo)
                registros.append(rec);stats['ideales_N']+=1;stats['monomios_N']+=len(I);stats['monomios_Q']+=len(Gw);stats['inserciones_L']+=len(L)
                guardar('en_curso');print(json.dumps({k:v for k,v in rec.items() if k!='testigo'}),flush=True)
        guardar('completo')
    except Exception as e:out['error']=repr(e);guardar('fallo');raise
    print(json.dumps(dict(stats)),flush=True)


if __name__=='__main__':main()
