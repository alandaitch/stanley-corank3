"""Franjas con cambios reales de orden y lotes finales. Codex.
Ningún humano revisó este código. Núcleo T por control_subsistema.pila;
armado central, juntas y control monomial por implementación independiente.
"""
from pathlib import Path
from collections import Counter
from itertools import combinations,product
from hashlib import sha256
import argparse,json,signal,time
from control_subsistema import pila
from control_ideales import exigir,revisar_ideal,h_rectas


def altura(pesos,orden):
    A=sum(pesos.values());g=[]
    for p in orden:A-=pesos[p];g.extend([A]*pesos[p])
    return g


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--salida',type=Path,required=True);ap.add_argument('--tope-total',type=int,default=60)
    args=ap.parse_args();signal.alarm(args.tope_total);ini=time.monotonic();stats=Counter();registros=[]
    L=[frozenset(F) for F in sorted({tuple(sorted((x,y,x^y))) for x,y in combinations(range(1,16),2)})]
    casos=[({8,9,10,12,15},3,[1,1,2,2,4,5,6]),({8,10,11,13,14,15},3,[2,2,2,2,4,5,6]),({8,9,10,12,15},4,[1,2,3,3,5,6,7])]
    out=dict(revision_humana=False,sha_codigo=sha256(Path(__file__).read_bytes()).hexdigest(),registros=registros)
    def guardar(estado):
        out.update(estado=estado,segundos=round(time.monotonic()-ini,3),estadisticas=dict(stats));args.salida.parent.mkdir(parents=True,exist_ok=True)
        tmp=args.salida.with_suffix('.tmp');tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');tmp.replace(args.salida)
    try:
        for Q,w,ws in casos:
            datos=dict(zip(range(1,8),ws));T={p:datos[p] for p in [5,1,6,2,7,3,4]};GT,target=pila(T,L);A=sum(ws);W=w*len(Q)
            exigir(GT,'núcleo T vacío')
            exigir(all(y<altura(T,target)[z] for x,y,z in GT),'cara T final')
            m={p:sum(len(F&Q)==2 for F in L if p in F) for p in T}
            pares=min(m.values());sueltos=len(Q)-2*max(m.values())
            clases=[w]*sueltos+[2*w]*pares;C=W-sum(clases)
            pequeños=sorted((p for p in T if T[p]<w),key=lambda p:(m[p],-target.index(p)))
            grandes=[p for p in target if T[p]>=w]
            orden=pequeños+grandes;inicial=orden[:];ordenes=[orden[:]];lotes=[]
            restantes=pequeños[:];procesados=set(grandes)
            for d in clases:
                lote=[];suma=0
                while restantes and suma+T[restantes[-1]]<=d:
                    p=restantes.pop();lote.append(p);suma+=T[p]
                procesados.update(lote)
                nuevo=restantes+[p for p in target if p in procesados]
                g0=altura(T,orden);g1=altura(T,nuevo)
                exigir(all(b<=a+d for a,b in zip(g0,g1)),'junta de lote',d,orden,nuevo)
                lotes.append(dict(d=d,puntos=lote,masa=suma,cambio=nuevo!=orden))
                orden=nuevo;ordenes.append(orden[:])
            exigir(not restantes and orden==target,'no llega al orden final')
            exigir(sum(b['cambio'] for b in lotes)>=2,'no hay dos cambios reales')
            perfiles={}
            for p in T:
                npares=m[p]-pares;nsueltos=len(Q)-2*m[p]-sueltos
                comp=[2*w]*npares+[w]*nsueltos+clases
                perfiles[p]=altura(dict(enumerate(comp)),list(range(len(comp))))
                exigir(len(perfiles[p])==W,'perfil W')
            central=set();g=altura(T,inicial);s=0
            for p in inicial:
                for z in range(s,s+T[p]):
                    central.update((x,y,z) for x in range(C) for y in range(perfiles[p][x]+g[z]))
                s+=T[p]
            x=C
            for j,d in enumerate(clases):
                g=altura(T,ordenes[j+1]);h=W-x-d
                central.update((xx,y,z) for xx in range(x,x+d) for z in range(A) for y in range(h+g[z]))
                x+=d
            GQ={(w*x+dx,w*y+dy,w*z+dz) for x in range(len(Q)-2) for y in range(len(Q)-2-x) for z in range(len(Q)-2-x-y) for dx,dy,dz in product(range(w),repeat=3)}
            exigir(all(z<A or False for x,y,z in central),'central z')
            I=central|{(x+W,y,z) for x,y,z in GT}|{(x,y,z+A) for x,y,z in GQ}
            pesos=T|dict.fromkeys(Q,w);N=[tuple(sorted(F&set(pesos))) for F in L if len(F&set(pesos))>=2]
            exigir(all(not(len(F&set(T))>=2 and F&Q) for F in L),'T no cerrado')
            h,mi=revisar_ideal(I,A+W-3);exigir(h==h_rectas(pesos,N),'Tutte final')
            registros.append(dict(w=w,Q=sorted(Q),pesos_T=T,m=m,orden_inicial=inicial,orden_final=target,ordenes=ordenes,lotes=lotes,
                                  monomios=len(I),maximos=len(mi),monomios_GT=len(GT),monomios_GQ=len(GQ)))
            stats['ideales']+=1;stats['monomios']+=len(I);stats['cambios_reales']+=sum(b['cambio'] for b in lotes)
            guardar('en_curso');print(json.dumps(registros[-1]),flush=True)
        guardar('completo')
    except Exception as e:out['error']=repr(e);guardar('fallo');raise


if __name__=='__main__':main()
