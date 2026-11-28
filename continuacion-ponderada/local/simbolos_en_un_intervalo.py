"""Construye las bandas de arcos cíclicos y busca obstrucciones a palabras comunes."""
from collections import Counter
from itertools import accumulate, permutations
from random import Random
from recta_y_centro import check_h

def windows(n,l,rot):
    word=[(rot+(i+1)//2 if i%2 else rot-i//2)%n for i in range(n)]
    arcs=[{(i+j)%n for j in range(l)} for i in range(n)]
    profiles=[tuple(accumulate(v in e for v in word)) for e in arcs]
    rows=sorted(range(n),key=profiles.__getitem__,reverse=True)
    for i,j in zip(rows,rows[1:]):
        assert all(0<=x-y<=1 for x,y in zip(profiles[i],profiles[j]))
    assert set(word[-l:])==arcs[rows[-1]]
    return word,rows

def test(n,l,rng,st,genuine):
    b=[rng.randrange(1,16) for _ in range(n)]
    if n<3*l:
        b[rng.randrange(n)]=max(b)+1
    A=[rng.choice((1,2,3,7,12)) for _ in range(n)]
    C=[2]*l+[1]*(n-l)
    word,rows=windows(n,l,b.index(max(b)))
    if not genuine:return
    # Símbolo de (fila i, columna j) igual a j-i.
    W=[];cuts=[]
    for i in rows:
        s=[b[j]+C[(j-i)%n] for j in word]
        cuts.append(list(accumulate(s)))
    native=[(u-1,z-1) for u in accumulate(sorted(b,reverse=True)) for z in accumulate(C)]
    assert all(min(t-z-1 for t in cuts[-1] if t>z)<=u+1 for u,z in native)
    total=0;marks=set()
    for i,cs in zip(rows,cuts):
        total+=A[i];marks.update((total-1,v-1) for v in cs)
    marks.update((total+y,z) for y,z in native)
    p=3*n;ls=[[p,*range(t*n,(t+1)*n)] for t in range(3)]
    ls.extend((i,n+j,2*n+((j-i)%n)) for i in range(n) for j in range(n))
    ws=A+b+C+[rng.choice((1,2,4,9))]
    st['monomios']+=check_h([(sum(ws)-x-z-2,x+1,z+1) for x,z in marks],p+1,ls,ws)
    st['geometrias']+=1

def obstruction():
    edges=[{(i+t)%6 for t in (0,1,3)} for i in range(6)]
    for order in permutations(range(6)):
        sig=sorted((tuple(accumulate(j in e for j in order)) for e in edges),reverse=True)
        assert any(any(v<w for v,w in zip(s,t)) for s,t in zip(sig,sig[1:]))
    return 720

def one_exception(n,rng,st):
    b=sorted([rng.randint(1,15) for _ in range(n)],reverse=True);d=rng.randint(2,20)
    a=[rng.randint(1,7)]+[max(1,x-y)+rng.randrange(5) for x,y in zip(b,b[1:])]
    c=[d]+[1]*(n-1)
    cuts=[list(accumulate([b[i]+d]+[t+1 for j,t in enumerate(b) if i!=j])) for i in range(n)]
    assert all(all(0<=x-y<=a[i+1] for x,y in zip(*cuts[i:i+2])) for i in range(n-1))
    native=[(y-1,z-1) for y in accumulate(b) for z in accumulate(c)]
    assert all(min(t-z-1 for t in cuts[-1] if t>z)<=y+1 for y,z in native)
    total=0;marks=set()
    for i,cs in enumerate(cuts):
        total+=a[i];marks.update((total-1,z-1) for z in cs)
    marks.update((total+y,z) for y,z in native)
    p=3*n;ls=[[p,*range(t*n,(t+1)*n)] for t in range(3)]
    ls.extend((i,n+j,2*n+((j-i)%n)) for i in range(n) for j in range(n))
    w=a+b+c+[rng.randrange(1,9)]
    st['monomios_por_salto']+=check_h([(sum(w)-x-z-2,x+1,z+1) for x,z in marks],p+1,ls,w)
    st['peso_libre_singular']+=1

if __name__=='__main__':
    r=Random(67749);st=Counter()
    for n in range(3,45):
        for l in range(1,n):
            test(n,l,r,st,n<=11)
            st['camaras_de_intervalo']+=1
        if n<=11:
            for _ in range(6):one_exception(n,r,st)
    st['palabras_obstruidas']=obstruction()
    print(dict(st))
