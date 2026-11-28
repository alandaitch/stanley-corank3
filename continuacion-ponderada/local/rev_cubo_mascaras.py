"""Valida los certificados de Hall sin SAT ni rutinas del generador."""
from pathlib import Path
from itertools import product
from math import comb
from collections import Counter
import sys
def layer(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def child(u):
    return [(u[0]+1,u[1],u[2]),(u[0],u[1]+1,u[2]),(u[0],u[1],u[2]+1)]
def model(m,k):
    top=layer(m-3)
    index={u:i for i,u in enumerate(top)};D=m-3
    req={}
    for side in range(k):
        masks=set()
        for start in ([0] if k==2 else range(3)):
            cur=0;s=0;masks.add((s,cur))
            for b in range(start,D+1,3):
                cell=[(0,D-b,b),(D-b,0,b),(b,D-b,0)][side]
                s+=1;cur|=1<<index[cell];masks.add((s,cur))
        if not req:req={r:s for s,r in masks}
        else:
            bigger={}
            for (x,v),(s,r) in product(req.items(),masks):
                key=x|r;bigger[key]=min(bigger.get(key,10**6),v+s)
            req=bigger
    sons=[sum(1<<index[v] for v in child(u)) for u in layer(D-1)]
    ids={u:i for i,u in enumerate(layer(D-1))}
    gs=[sum(1<<ids[v] for v in child(u)) for u in layer(D-2)]
    return top,req,sons,gs

def verify(file):
    prev=None;seen=set();stats=Counter()
    for text in file.read_text().splitlines():
        a=text.split();m,k,q,t,count=map(int,a[:5]);R=[int(x,16) for x in a[5:]]
        assert len(R)==count and len(set(R))==count
        assert (m,k,q) not in seen;seen.add((m,k,q))
        assert t==m*(m-1)//6-2*q and q<=m*((m-1)//3)//4
        if prev!=(m,k):top,V,sons,gs=model(m,k);prev=(m,k)
        # Cada R elimina 3q+t máximos y exactamente q sitios en el piso anterior.
        for H in R:
            assert H.bit_length()<=len(top) and H.bit_count()==3*q+t
            mid=0;shadow=0
            for j,u in enumerate(sons):
                if H&u==u:mid|=1<<j;shadow|=u
            assert mid.bit_count()==q and shadow.bit_count()<=3*q
            assert all(mid&c!=c for c in gs)
        # Emparejamos cada requisito con una máscara que lo contiene.
        for f,raw in V.items():
            if raw>t:continue
            used=next((H for H in R if H&f==f),None)
            assert used is not None,(m,k,q,t,f)
            # Retener los q sombreros completos y las celdas prescritas deja a lo sumo 3q+raw.
            # Cualquier cantidad entre ese número y 3q+t se elige dentro de used.
            assert f.bit_count()<=raw
            stats['paredes_cubiertas']+=1
        stats['tableros']+=count;stats['filas_certificado']+=1
    for m,k in {v[:2] for v in seen}:
        assert {q for x,y,q in seen if x==m and y==k}==set(range(m*((m-1)//3)//4+1))
    print(file.name,dict(stats), 'm',sorted({m for m,k,q in seen}),flush=True)
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]/'hall'
    for name in ['paredes_dos_pequeno.cert','paredes_tres_pequeno.cert']:verify(root/name)
