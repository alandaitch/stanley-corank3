"""Ensaya el pegado de muchos pesos independientes a un núcleo 8_3 certificado."""
from collections import Counter
from itertools import combinations,accumulate
from pathlib import Path
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes
from ocho_regular_aislado import corte


def comprobar(record,t,n,r,st,partial=False):
    header,*serialized=record.split(' / ');_,*rest=header.split();*raw,mark=map(int,rest)
    A=set(range(8));X=set(range(8,8+t));B=set(range(8+t,8+t+n));U=A|X|B;L=[];used=set()
    def add(line):
        line=frozenset(line);pairs=set(combinations(sorted(line),2))
        if used & pairs:return False
        used.update(pairs);L.append(line);return True
    for z in raw:assert add(k for k in A if z>>k&1)
    for i,j in combinations(range(8),2):
        if (i,j) not in used and mark>>i&1:assert add((i,j,r.choice(sorted(B))))
    T=set(r.sample(sorted(X),r.randint(0,len(X)))) if partial else X
    mixed=[(i,j) for i,j in combinations(sorted(X|A),2) if (i in T or j in T) and not ((i in A and j in X-T) or (j in A and i in X-T))];r.shuffle(mixed)
    for i,j in mixed:
        if r.randrange(4):
            bg=sorted(B);r.shuffle(bg)
            for f in bg:
                if add((i,j,f)):break
    base_size=r.randint(2,n);assert add(sorted(B)[:base_size])
    for q in sorted(X|A):
        quota=(n-len(T)-int(q in A))//2;amount=r.randrange(quota+1);pairs=list(combinations(sorted(B),2));r.shuffle(pairs)
        for u,v in pairs:
            if amount and add((q,u,v)):amount-=1
    L+=list(map(frozenset,set(combinations(sorted(U),2))-used))
    w=dict(zip(sorted(A),sorted(r.randint(2,18) for _ in A)))|{x:r.randint(2,37) for x in X}|{x:1 for x in B}
    boxes=[]
    for m in range(base_size,n):boxes=[(x,y,z+1) for x,y,z in boxes]+[(i,m-i,1) for i in range(1,m)]
    alive=set(B);anchors=sorted(T);r.shuffle(anchors);rest=sorted(X-T);r.shuffle(rest);anchors+=rest;active=[]
    symbol_rows=[list(map(int,row.split())) for row in serialized];schedule=[(x,[]) for x in anchors]+[(q,row) for q,*row in symbol_rows]
    for q,word in schedule:
        groups=[l&alive for l in L if q in l and l&alive];parts=[corte(k,w) for k in word];parts=[b-a for a,b in zip([0]+parts,parts)]
        assert sorted(parts)==sorted(sum(w[x] for x in g) for g in groups if g&A)
        tail=[len(g) for g in groups if g<=B];r.shuffle(tail);right=[]
        for x in reversed(active):
            qu=next(g for g in groups if x in g);delta=len(qu)-1
            if x in T and not delta:tail.remove(1);right.append(1)
            if x not in T:assert not delta
            right.append(w[x]+delta)
        combi=parts+tail+right;before=sum(w[x] for x in alive);assert sum(combi)==before
        cuts=list(accumulate(combi))[:-1]
        for i,j,k in boxes:assert any(i<=c<=before-j for c in cuts),(q,i,before-j,combi)
        boxes=[(x,y,z+w[q]) for x,y,z in boxes]+[(c,before-c,w[q]) for c in cuts];alive.add(q)
        if q in X:active.append(q)
        st['filas']+=1
    total=sum(w.values());values=volumeboxes(boxes,total);assert values==ranked(L,w,U)
    st.update(geometrias=1,monomios=sum(values),anclas=t,anclas_sin_reserva=len(X-T),pares_mixtos=sum(len(l)==3 and len(l&B)==1 and bool(l&X) for l in L));st['max_anclas']=max(st['max_anclas'],t)


def main():
    rows=Path(__file__).with_name('ocho_regular_fondo.cert').read_text().splitlines();r=Random(795509);st=Counter()
    for i in range(130):
        t=1+i%14;comprobar(r.choice(rows),t,t+1+i%12,r,st,partial=i%2==1)
    print(dict(st))
if __name__=='__main__':main()
