"""Instancia testigos paramétricos sobre núcleos de ocho puntos y contracciones reales."""
import gzip,json
from ast import literal_eval
from collections import defaultdict,Counter
from functools import cache
from itertools import accumulate,combinations
from pathlib import Path
from random import Random
from perfil_simple import incidence
from recta_y_centro import check_h
from exteriores_en_dos_listas import cuts,splits
from realizabilidad_ocho import geometries,lines_for_type

K=8
ROOT=Path(__file__).parent
TABLE=defaultdict(list)
with gzip.open(ROOT/'ocho_exteriores_testigos.jsonl.gz','rt') as f:
    for ln in f:
        d=json.loads(ln);TABLE[tuple(d['Q'])].append(d)

def assign(Q,types):
    demands=sorted((lines_for_type(Q,p) for p in types),key=len)
    active=sorted(types,key=lambda p:len(lines_for_type(Q,p)))
    @cache
    def fill(i,used):
        if i==len(demands):return ()
        for B in demands[i]:
            if used&B:continue
            x=fill(i+1,used|B)
            if x is not None:return (B,*x)
    occ=fill(0,0)
    return None if occ is None else (active,occ)

def choose(d,types):
    remaining=list(range(len(types)));seen=[]
    for raw in d.get('cast',[]):
        p=tuple(raw);i=next((i for i in remaining if types[i]==p),None)
        if i is None:return None
        remaining.remove(i);seen.append(i)
    remaining.sort(key=lambda i:len(types[i]))
    heads=tuple(d['a']),tuple(d['b'])
    def assign(i,a,b):
        if i>=len(remaining):return a,b
        j=remaining[i];p=types[j]
        if splits(p,types[a[-1]] if a else heads[0]):
            sol=assign(i+1,a+[j],b)
            if sol is not None:return sol
        if splits(p,types[b[-1]] if b else heads[1]):return assign(i+1,a,b+[j])
    order=assign(0,[],[])
    return None if order is None else (seen,*order)
def test(rng,k,Q,types,occ):
    b=rng.randrange(1,6);ap=[rng.randrange(1,15) for _ in types];lookup=tuple(sorted((l.bit_count() for l in Q if l.bit_count()>2),reverse=True))
    opts=TABLE[lookup][:]
    # Priorizar testigos con alturas que realmente crecen al cambiar de piso.
    def grow(d):
        rows=d.get('rows') or []
        return any(any(x<y for x,y in zip([-z-1 for z in r if z<0],[-z-1 for z in s if z<0])) for r,s in zip(rows,rows[1:]))
    rng.shuffle(opts);opts.sort(key=grow,reverse=True)
    for d in opts:
        path=choose(d,types)
        if path is not None:break
    else:raise ValueError((lookup,types))
    seeded,stream0,stream1=path;N=k*b+sum(ap[p] for p in seeded)
    if seeded:
        boxes=[]
        for s,word in enumerate(d['rows'],1):
            marks=iter(seeded);weighted=[v*b if v>0 else ap[next(marks)]+(-1-v)*b for v in word]
            assert all(w>0 for w in weighted) and sum(weighted)==N-s*b
            cuts_s=list(accumulate(weighted))[:-1]
            if s>1:assert all(v in prev or v+b in prev for v in cuts_s)
            prev=set(cuts_s);boxes.extend((v,N-s*b-v,s*b) for v in cuts_s)
    else:boxes=[tuple(b*q for q in box) for box in d['generators']]
    seq=[stream0[::-1],stream1[::-1]];old=[tuple(d['A']),tuple(d['B'])];windows=0
    while any(seq):
        j=rng.choice([i for i,s in enumerate(seq) if s]);p=seq[j].pop()
        C=next(cc for cc in cuts(types[p]) if set(old[j])<=set(cc));old[j]=C
        ab=[x*b for x in C]+([k*b] if N>k*b else []);new=[];axis=1-j
        for v in boxes:
            assert any(v[2]<=c and v[j]<=N-c for c in ab);windows+=1
            v=list(v);v[axis]+=ap[p];new.append(tuple(v))
        for c in ab:
            v=[N-c,N-c,c];v[axis]=ap[p];new.append(tuple(v))
        boxes=new;N+=ap[p]
    lines=[]
    for i,L in enumerate(Q):
        v=[j for j in range(k) if L>>j&1]+[k+p for p,B in enumerate(occ) if B>>i&1]
        if len(v)>2:lines.append(v)
    lines.append(list(range(k,k+len(types))))
    return windows,check_h(boxes,k+len(types),lines,[b]*k+ap),bool(grow(d))
def main():
    rng=Random(209300);wins=mon=real=inc=0
    # Núcleos de incidencia genuinos e inventarios que requirieron permutar las alturas.
    for dt,longlines,ncase in [(4,3,8),(4,4,12),(4,5,9)]:
        lookup=(dt,)+(3,)*longlines
        attempts=[r for r in TABLE[lookup] if 'cast' in r and
                  any(any(x<y for x,y in zip([-u-1 for u in a if u<0],[-u-1 for u in b if u<0]))
                      for a,b in zip(r['rows'],r['rows'][1:]))]
        rng.shuffle(attempts)
        for record in attempts[:ncase]:
            cast=[tuple(p) for p in record['cast']];heads=[tuple(record['a']),tuple(record['b'])]
            base=[p for p in cast+heads if p[0]>=2]
            for Q in geometries(lookup):
                assigned=assign(Q,base)
                if assigned is None:continue
                types,occ=assigned
                types=types+[(1,)*8];occ=(*occ,0)
                for trial in range(2):
                    a,b,c=test(rng,8,Q,types,occ);wins+=a;mon+=b;inc+=c;real+=1
                break
    # Sumar configuraciones heterogéneas adicionales con una o dos líneas largas aleatorias.
    for _ in range(70):
        n=8;pts=list(range(8));rng.shuffle(pts);L=[pts[:rng.randint(3,6)]]
        if rng.randrange(2) and len(L[0])<6:L.append([L[0][0],*pts[len(L[0]):len(L[0])+2]])
        Q=tuple(sum(1<<i for i in line) for line in incidence(8,L));slots=[[] for i in range(rng.randint(2,13))]
        for j,G in enumerate(Q):
            av=[s for s,z in enumerate(slots) if not any(Q[a]&G for a in z)]
            if av and rng.randrange(4):slots[rng.choice(av)].append(j)
        occ=[sum(1<<j for j in z) for z in slots]
        types=[]
        for z in slots:
            t=[Q[j].bit_count() for j in z];types.append(tuple(sorted(t+[1]*(8-sum(t)),reverse=True)))
        a,b,c=test(rng,8,Q,types,occ);wins+=a;mon+=b;inc+=c;real+=1
    print('Geometrías y pesos',real,'con perfiles distinguidos no monótonos',inc,'ventanas',wins,'monomios',mon)
if __name__=='__main__':main()
