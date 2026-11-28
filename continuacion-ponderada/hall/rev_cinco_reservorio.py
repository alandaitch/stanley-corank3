"""Audita las plantillas, el guardián de cada esquina y todas las columnas retenidas."""
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo


def shape(record,reserve):
    base=record['b'];word=record['palabra'];m=record['insercion'];end=m+reserve
    word=word[:m]+[base]*reserve+word[m:]
    plan={};b=record['b']
    def add(i,j,typ,category):
        assert 0<=i<j-1<len(word)-1 and (i,j) not in plan
        plan[i,j]=(tuple(sorted(typ)),category)
    def shift(i):return i if i<m else i+reserve
    for typ,i,j in record['sitios']:add(shift(i),shift(j),typ,'principal')
    for i,s in enumerate(word):
        if s==b:continue
        step=1 if i<m else -1
        aligned=i
        if word[i+step]<b:
            assert s<b and word[i-step]==b;aligned-=step
        targets=list(range(m+1,end,2)) if i<m else list(range(end-2,m-1,-2))
        for j in targets:add(min(aligned,j),max(aligned,j),(s,b,b),'orilla')
    for i in range(m,end,2):
        for j in range(i+2,end):add(i,j,(b,b,b),'centro')
    return word,plan


def symbolic(word,plan):
    for (i,j),(typ,_) in plan.items():
        lo=min(word[i+1],word[j-1])
        assert tuple(sorted((word[i],lo,word[j])))==typ
        assert j==i+2 or any((h,k) not in plan and x==lo for h,k,x in
                              ((i+1,j,word[i+1]),(i,j-1,word[j-1])))


def exact_counts(word,masses,plan,requested,expected=None):
    n=len(word);w=[masses[i] for i in word];P=[0]
    for v in w:P.append(P[-1]+v)
    Y={};lost=Counter()
    # Longitud de la mejor caja retenida con extremos dentro de [i,j].
    for gap in range(2,n):
        for i in range(n-gap):
            j=i+gap;length=P[j]-P[i+1]
            pos=(i,j)
            if pos in requested:
                keep=max(Y.get((i+1,j),0),Y.get((i,j-1),0))
                typ,cat=plan[pos];q=length-keep
                assert sorted((w[i],w[j],q))==sorted(masses[x] for x in typ)
                lost[typ]+=1
            else:keep=length
            Y[pos]=keep
    if expected is not None:
        ls,declared=expected;assert lost==declared
        # Suma los paralelepípedos de la descomposición en columnas, por diferencias terceras.
        nu=Counter()
        for (i,j),height in Y.items():
            offset=P[i]+P[-1]-P[j+1]
            factors=[w[i],w[j],height]
            for mask in range(8):
                nu[offset+sum(v for bit,v in enumerate(factors) if mask&(1<<bit))]+=(-1)**mask.bit_count()
        h=[nu[d] for d in range(P[-1]-2)]
        for _ in range(3):
            for d in range(1,len(h)):h[d]+=h[d-1]
        assert h==hgeo(ls,w)
        return sum(h)
    return 0


def real(rng,record,reserve,st):
    w,plan=shape(record,reserve);b=record['b'];V=set(range(len(w)))
    special={v:w.index(v) for v in set(w)-{b}}
    F={i for i in V if w[i]==b};lines=[];pairs=set();types=Counter()
    def put(tri):
        ez=set(combinations(sorted(tri),2))
        if pairs&ez:return False
        pairs.update(ez);lines.append(tri);types[tuple(sorted(w[x] for x in tri))]+=1;return True
    for t in record['triples']:assert put([special[x] for x in t])
    opts=list(combinations(special.values(),2));rng.shuffle(opts)
    for p,q in opts:
        vals=list(F);rng.shuffle(vals)
        if rng.randrange(7):any(put((p,q,k)) for k in vals)
    for e in special.values():
        dis=list(combinations(F,2));rng.shuffle(dis);s=0
        for x,y in dis:
            if s==reserve//2:break
            s+=put((e,x,y))
    fs=list(combinations(F,3));rng.shuffle(fs)
    for tri in fs:
        if types[b,b,b]<(reserve-1)**2//4 and rng.random()<.4:put(tri)
    slots={}
    for pos,(t,cat) in plan.items():slots.setdefault(t,[]).append(pos)
    delete=set()
    for t,c in types.items():delete.update(rng.sample(slots[t],c))
    ms=sorted(rng.sample(range(1,12),6))
    st['monomios']+=exact_counts(w,ms,plan,delete,(lineas_completas(len(w),lines),types))
    st['incidencias']+=1;st['triples_bbb']+=types[b,b,b]
    st['triples_ebb']+=sum(v for t,v in types.items() if t.count(b)==2)


def main():
    rec=json.loads((Path(__file__).resolve().parents[1]/'raiz'/'cinco_reservorio.json').read_text())
    expected=set()
    for b in range(6):
        tr=list(combinations(sorted(set(range(6))-{b}),3))
        expected.update((b,(t,)) for t in tr)
        expected.update((b,(t,u)) for t,u in combinations(tr,2) if len(set(t)&set(u))==1)
    found=set();st=Counter();rng=Random(628920)
    for row in rec:
        b=row['b'];ts=tuple(sorted(tuple(sorted(t)) for t in row['triples']))
        assert (b,ts) not in found;found.add((b,ts));st[len(ts)]+=1
        ww=row['palabra'];g=ww.count(b)
        assert sorted(x for x in ww if x!=b)==sorted(set(range(6))-{b})
        st['guardas_maximas']=max(g,st['guardas_maximas'])
        forbidden=set(p for t in ts for p in combinations(t,2))
        req=set(ts)|{tuple(sorted((b,*p))) for p in combinations(sorted(set(range(6))-{b}),2) if p not in forbidden}
        assert req=={tuple(t) for t,i,j in row['sitios']} and len(req)==len(row['sitios'])
        for k in [0,1,2,3,4,5,14,15]:
            word,plan=shape(row,k);symbolic(word,plan)
            exact_counts(word,[1,3,9,27,81,243],plan,set(plan))
            st['sitios_controlados']+=len(plan)
        real(rng,row,9,st)
    assert expected==found
    print(dict(st))
if __name__=='__main__':main()
