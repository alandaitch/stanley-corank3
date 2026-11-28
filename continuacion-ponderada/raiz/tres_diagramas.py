"""Busca certificados estables usando tres diagramas completos de distancia.

El dominio depende solamente de los pesos exteriores. Un timeout se informa como unknown.
"""
import json
from collections import Counter
from itertools import accumulate, combinations, product
from pathlib import Path

import z3


def completas(m, largas):
    libres=set(combinations(range(m),2))
    rectas=[]
    for L in largas:
        L=frozenset(L)
        pares=set(combinations(sorted(L),2))
        assert pares<=libres and len(L)<m
        libres-=pares
        rectas.append(L)
    return rectas+[frozenset(pair) for pair in sorted(libres)]


def escalera(partes):
    W=sum(partes)
    return {(x,y) for s in list(accumulate(partes))[:-1]
            for x in range(W-s) for y in range(s)}


def datos(rectas,p,w):
    grupos=[sum(w[q] for q in L if q!=p) for L in rectas if p in L]
    W=sum(grupos)
    assert W==sum(w)-w[p]
    E=escalera(grupos)
    low=Counter(x+y for x,y in E)
    hist=Counter()
    for L in rectas:
        if p in L:
            continue
        partes=[w[q] for q in sorted(L)];v=sum(partes)
        hist.update(v-2-x-y for x,y in escalera(partes))
    assert len(E)==sum(hist.values())
    return W,low,hist


def iguales(solver, atoms, count):
    if atoms:
        solver.add(z3.PbEq([(atom,1) for atom in atoms],count))
    else:
        solver.add(count==0)


def buscar(rectas,p,w,tiempo=6000,modos=3):
    W,low,hist=datos(rectas,p,w);D=W-2
    sitios=[(i,j) for i in range(D+1) for j in range(D+1-i)]
    box={};marks={};layers={}
    s=z3.Solver()
    s.set(timeout=tiempo)
    for r in range(3):
        for i,j in sorted(sitios,key=sum,reverse=True):
            key=r,i,j
            box[key]=z3.Bool(f'e_{r}_{i}_{j}')
            marks[key]=z3.Bool(f'u_{r}_{i}_{j}')
            if r>=modos:s.add(z3.Not(box[key]))
            nb=[(r,a,b) for a,b in ((i+1,j),(i,j+1)) if a+b<=D]
            for n in nb:s.add(z3.Implies(box[n],box[key]))
            s.add(z3.Implies(marks[key],box[key]))
            s.add(z3.Implies(box[key],z3.Or(marks[key],*[box[n] for n in nb])))
            layers[key,0]=box[key]
            for d in range(1,max(hist)+2):
                val=z3.Bool(f'd_{r}_{i}_{j}_{d}')
                conds=[z3.Or(z3.Not(box[n]),layers[n,d-1]) for n in nb]
                s.add(val==z3.And(box[key],z3.Not(marks[key]),*conds))
                layers[key,d]=val
    for d in range(max(hist)+2):
        iguales(s,[layers[key,d] for key in box],sum(v for k,v in hist.items() if k>=d))
    count=0
    for degree in range(D+1):
        cells=[]
        for x in range(degree+1):
            for y in range(degree+1-x):
                z=degree-x-y
                flags=[box[0,y,z],box[1,x,z],box[2,x,y]]
                cells.append(z3.Or(*flags))
                if degree==D:s.add(z3.AtMost(*flags,1))
        count+=low[degree]
        iguales(s,cells,count)
    sizes=[z3.Sum(*[z3.If(box[r,i,j],1,0) for i,j in sitios]) for r in range(3)]
    s.add(sizes[0]>=sizes[1],sizes[1]>=sizes[2])
    ans=str(s.check())
    if ans!='sat':return ans,None
    model=s.model()
    U=[[(i,j) for i,j in sitios if z3.is_true(model.eval(marks[r,i,j]))] for r in range(3)]
    verificar(U,W,low,hist)
    return ans,U


def verificar(U,W,low,hist):
    E=[{(a,b) for i,j in us for a in range(i+1) for b in range(j+1)} for us in U]
    actual=Counter()
    for er,us in zip(E,U):
        actual.update(min(i-a+j-b for i,j in us if i>=a and j>=b) for a,b in er)
    assert actual==hist
    for d in range(2*W+1):
        cn=0
        for x in range(d+1):
            for y in range(d+1-x):
                z=d-x-y
                n=((y,z) in E[0])+((x,z) in E[1])+((x,y) in E[2])
                assert d<W-2 or n<=1
                cn+=(n>0)
        assert cn==sum(c for j,c in low.items() if j<=d)


def run():
    fan=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    ejemplos=[('tres exteriores en cuatro puntos',4,[],[5,2,3,1]),
              ('dos rectas concurrentes',5,[{0,1,2},{0,3,4}],[6,1,2,2,1]),
              ('tres rayos y tres triples',7,[{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,4,5}],[5,1,2,1,2,1,2]),
              ('Fano simple',7,fan,[1]*7)]
    for titulo,m,largas,w in ejemplos:
        lines=completas(m,largas);status,U=buscar(lines,0,w,tiempo=15000)
        print(json.dumps(dict(nombre=titulo,pesos=w,estado=status,marcas=U),ensure_ascii=False),flush=True)

if __name__=='__main__':run()
