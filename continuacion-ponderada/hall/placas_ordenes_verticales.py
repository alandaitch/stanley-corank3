"""Busca una realización nativa por tipo, válida para cualquier subconjunto."""
from functools import cache
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local/solver'))


@cache
def nativas(k):
    if k==0:return {():[()]}
    sol={}
    for a in range(1,min(k,4)+1):
        for particion,permisos in nativas(k-a).items():
            p=tuple(sorted((a,*particion)))
            for c in permisos:
                sol.setdefault(p,[]).append(tuple([a,*[a+x for x in c]]))
    return sol


def cubre(izquierda,derecha):
    izq=set(izquierda)
    return all(x in izq or x+1 in izq for x in derecha)


def buscar(k):
    import z3
    S=z3.Solver();familias=nativas(k);objetivos=list(familias)
    rank={p:z3.Int('r'+'_'.join(map(str,p))) for p in objetivos}
    S.add(z3.Distinct(*rank.values()))
    elegido={}
    for z,p in enumerate(objetivos):
        elegido[p]=[z3.Bool(f'{z}_{i}') for i in range(len(familias[p]))]
        S.add(z3.PbEq([(var,1) for var in elegido[p]],1))
    for p,q in combinations(objetivos,2):
        for i,cp in enumerate(familias[p]):
            for j,cq in enumerate(familias[q]):
                pq=cubre(cp,cq);qp=cubre(cq,cp)
                if pq and qp:continue
                dis=[z3.Not(elegido[p][i]),z3.Not(elegido[q][j])]
                if pq or qp:dis.append(rank[p]<rank[q] if pq else rank[q]<rank[p])
                S.add(z3.Or(*dis))
    result=S.check()
    if result!=z3.sat:return str(result),None
    sol=S.model()
    P=sorted(objetivos,key=lambda p:sol.eval(rank[p],model_completion=True).as_long())
    cert=[familias[p][next(i for i,v in enumerate(elegido[p]) if z3.is_true(sol[v]))] for p in P]
    assert all(cubre(a,b) for a,b in combinations(cert,2))
    return 'sat',cert

if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        estado,cert=buscar(k);print(k,estado,cert,flush=True)
