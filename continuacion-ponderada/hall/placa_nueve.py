"""Certificados universales para placas de altura nueve."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import json
import sys
from placas_ordenes_verticales import nativas,cubre

F=nativas(9);A=(3,3,3);B=(1,4,4)
ROOT=Path(__file__).resolve().parent

def perfil(cortes,este=(20,)*9):
    arriba=20;dist=[]
    for j in range(9,0,-1):
        arriba=0 if j in cortes else 1+min(arriba,este[j-1])
        dist.append(arriba)
    return tuple(reversed(dist))


def vecinos(izq,der):
    return all(x<=1+y for x,y in zip(izq,der))


def puentes():
    hist=Counter(i for p in (A,B) for j in p for i in range(j))
    for n in range(1,6):
        for c in combinations(range(1,9),n-1):
            der=c+(9,);d=perfil(der)
            if max(d)>=4:continue
            restante=hist.copy();restante.subtract(d)
            for z in combinations(range(1,9),5-n):
                izq=z+(9,);e=perfil(izq,d)
                if Counter(e)==restante:yield izq,der,e,d


def hallar(P,puente=None):
    import z3
    S=z3.Solver();R={p:z3.Int('p'+str(i)) for i,p in enumerate(P)}
    for i in R.values():S.add(i!=0)
    S.add(z3.Distinct(*R.values()))
    X={}
    for número,p in enumerate(P):
        X[p]=[z3.Bool(f'a{número}_{j}') for j in range(len(F[p]))]
        S.add(z3.PbEq([(v,1) for v in X[p]],1))
        if puente:
            a,b,l,r=puente
            for cuts,var in zip(F[p],X[p]):
                d=perfil(cuts)
                if not vecinos(d,l):S.add(z3.Implies(var,R[p]>0))
                if not vecinos(r,d):S.add(z3.Implies(var,R[p]<0))
    if puente:S.add((R[A]>0)!=(R[B]>0))
    for p,q in combinations(P,2):
        for i,cp in enumerate(F[p]):
            for j,cq in enumerate(F[q]):
                pq=cubre(cp,cq);qp=cubre(cq,cp)
                if pq and qp:continue
                dis=[z3.Not(X[p][i]),z3.Not(X[q][j])]
                if puente:dis.append((R[p]>0)!=(R[q]>0))
                if pq or qp:dis.append(R[p]<R[q] if pq else R[q]<R[p])
                S.add(z3.Or(*dis))
    if S.check()!=z3.sat:return None
    model=S.model();es=[]
    for p in sorted(P,key=lambda p:model[R[p]].as_long()):
        es.append((model[R[p]].as_long(),next(c for c,x in zip(F[p],X[p]) if z3.is_true(model[x]))))
    return dict(izquierda=[c for i,c in es if i<0],derecha=[c for i,c in es if i>0],puente=puente[:2] if puente else None)


def main():
    doc={}
    for omit in (A,B):
        aux=hallar([p for p in F if p!=omit])
        print('omitido',omit,'solución',aux is not None,flush=True)
        if aux is None:return
        doc[str(omit)]=aux
    for i,v in enumerate(puentes()):
        aux=hallar(list(F),v)
        if aux:
            print('puente',i,v[:2],flush=True);doc['ambos']=aux
            (ROOT/'placa_nueve.json').write_text(json.dumps(doc));break
        if i%10==9:print('rechazados',i+1,flush=True)
    else:print('sin puente')
if __name__=='__main__':main()
