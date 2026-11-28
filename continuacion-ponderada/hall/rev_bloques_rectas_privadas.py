"""Chequea por las tres anchuras los pegados de bloques sobre rectas designadas."""
from functools import partial
from itertools import combinations,accumulate
from collections import Counter
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from obstaculo_peso import witness
from dos_pesos_mixtos import lineas_completas
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def caso(r,ix,st):
    n=r.choice([2,5,7,10,12,15]);F=set(range(n));b=r.randrange(1,4)
    bloques=[];lin=[];used=set();q=n;pair=ix%4!=0;col=ix%5==0
    def add(L):
        if len(L)<3:return True
        ps=set(combinations(sorted(L),2))
        if not ps.isdisjoint(used):return False
        used.update(ps);lin.append(L);return True
    if col:add(F)
    for _ in range(r.randrange(2,7)):
        D=set(range(q,q+r.randint(1,5)));q+=len(D)
        G=set(r.sample(sorted(F),r.randrange(0,min(5,n)+1)))
        while not add(G|D):G.remove(r.choice(sorted(G)))
        bloques.append((D,G))
    if pair:
        for D,G in bloques:
            for z in D:
                a=list(F-G);r.shuffle(a)
                for i,j in zip(a[::2],a[1::2]):add({z,i,j})
    if not col:
        for _ in range(n):
            if n>=3:add(set(r.sample(range(n),r.randint(3,min(6,n)))))
    L=lineas_completas(q,lin)
    w={i:(b if i<n else r.randint(b if pair else 1,4*b+4)) for i in range(q)}
    alive=set(F);N=n*b
    boxes=[]
    if not any(line>=F for line in L):
        sizes=tuple(sorted((len(l&F) for l in L if len(l&F)>=2),reverse=True))
        _,rows=witness(n,sizes)
        for j,word in enumerate(rows,1):
            boxes.extend((b*v,b*(n-j-v),b*j) for v in list(accumulate(word))[:-1])
    prev=[];oldcuts=None;probados=0
    for D,G in sorted(bloques,key=lambda t:-len(t[1])):
        here=[]
        for z in sorted(D):
            true=[l&alive for l in L if z in l and l&alive]
            h=sum(w[i] for i in here);mids=[len(t)*b for t in true if t<=F and not t&G];r.shuffle(mids)
            parts=[w[i] for i in prev]+([len(G)*b+h] if len(G)*b+h else [])+mids
            assert sorted(parts)==sorted(sum(w[i] for i in t) for t in true)
            cuts=list(accumulate(parts))[:-1];u=w[z]
            if boxes:
                assert all(any(x<=j<=N-zz for j in cuts) for x,y,zz in boxes)
            if oldcuts is not None:
                for v in oldcuts:assert any(v<=j<=v+up for j in cuts)
            boxes=[(x,y+u,zz) for x,y,zz in boxes]+[(j,u,N-j) for j in cuts]
            alive.add(z);N+=u;here.append(z);up=u;oldcuts=cuts;probados+=1
        prev+=here
    assert boxes
    hh=volumeboxes(boxes,N);assert hh==ranked(L,w,alive)
    st.update(geometrias=1,semillas_colineales=col,rectas_designadas=len(bloques),puntos=probados,monomios=sum(hh))
def main():
    r=Random(371771);st=Counter()
    for i in range(160):caso(r,i,st)
    print(dict(st))
if __name__=='__main__':main()
