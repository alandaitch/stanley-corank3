"""Verifica la transición de mallas incompletas desde puntos afines verdaderos."""
from itertools import product,accumulate,combinations
from random import Random
from collections import Counter
from math import comb
from perfil_simple import incidence,numerator
from rev_partes_distinguidas import polygons


def permutations_with_sum(p,g):
    out=[]
    def gen(rest,upper,used):
        if not rest:out.append(tuple(used));return
        for j in range(1,min(upper,rest)+1):gen(rest-j,j,[*used,j])
    gen(g,p,[]);return out
def matrix(a,g):
    # Construye filas por búsqueda simétrica, exigiendo diagonal positiva.
    options=[Counter(x) for x in permutations_with_sum(a,g)];rows=[]
    def rec():
        if len(rows)==a:return True
        i=len(rows)
        for c in options:
            if not c[i+1] or any(c[j+1]!=rows[j][i+1] for j in range(i)):continue
            rows.append(c)
            if rec():return True
            rows.pop()
        return False
    assert rec();return rows

def trial(q,t,rng,single):
    full=[(i,j) for i in range(t) for j in range(q)]
    small=[[] for i in range(t,q)];rand=[(i,j) for i in range(t,q) for j in range(q)]
    def line(qi):i,j=qi;return [(m,(j-i*m)%q) for m in range(q)]
    seen=Counter();rng.shuffle(rand)
    for v in rand:
        i,j=v;rs=small[i-t];cap=1 if single else q-1
        if len(rs)>=cap:continue
        if any(seen[c]>=2+single for c in line(v)):continue
        rs.append(v);seen.update(line(v))
    small=list(filter(None,small))
    if not small:return 0,0
    b=rng.randrange(1,4);a=rng.randrange(1,15);w={'p':a}|{v:b for v in full}
    temp=sorted([(j,len(row),row[j],row) for row in small for j in range(len(row))],key=lambda x:(x[0],x[1]))
    base=[rng.randrange(1,9) for i in range(q)]
    for j,l,v,row in temp:w[v]=base[j] if single or j+1<l else rng.randrange(1,13)
    prev_boxes=[];A=matrix(t-1,q)
    for i in range(t-1,0,-1):
        ls=list(A[i-1].elements())
        if i==t-1:ls.remove(i);ls.insert(0,i)
        for pos in accumulate(ls):
            x=(t-1-i)*q+pos
            for y in range(1,i*q+1):prev_boxes.append((b*x,b*y,a+b*(t*q-x-y)))
    N=a+b*t*q;old=set(full)|{'p'};former=None;last=0;count=0
    if single:
        # Orden mínimo dinámico de grupos doblemente aumentados.
        todo={row[0] for row in small};added=set();temp=[]
        while todo:
            score=lambda v:sum(sum(u in added for u in by.get(c,[]))==2 for c in line(v))
            by={c:[] for c in product(range(q),repeat=2)}
            for v in added:
                for c in line(v):by[c].append(v)
            v=min(todo,key=score);todo.remove(v);added.add(v);temp.append((0,1,v,(v,)))
    total_sets=[set([v for v in w if v!='p' and c in line(v)]) for c in product(range(q),repeat=2)]
    total_sets+=[{'p'}|{v for v in w if v!='p' and v[0]==i} for i in range(q) if any(v!='p' and v[0]==i for v in w)]
    assert sum(comb(len(L),2) for L in total_sets)==comb(len(w),2)
    for j,l,v,row in temp:
        bag=[sum(w[u] for u in L&old) for L in total_sets if v in L]
        if single:
            U=len(old)-len(full)-1;triple=sum(z==b*t+2*base[0] for z in bag[:-1])
            word=[t*b+2*base[0],t*b]*triple+[t*b+base[0]]*(U-2*triple)+[t*b]*(q-U)+[a]
        elif former is None:word=[b*t]*q+[a]
        else:
            word=next(test for i in range(len(former))
                      if sorted(test:=[s+last*(i==j) for j,s in enumerate(former)])==sorted(bag))
        assert sorted(word)==sorted(bag)
        cuts=list(accumulate(word))[:-1]
        for X,Y,Z in prev_boxes:assert any(Y<=d<=N-Z for d in cuts);count+=1
        prev_boxes=[(X+w[v],Y,Z) for X,Y,Z in prev_boxes]+[(w[v],d,N-d) for d in cuts]
        old.add(v);N+=w[v];former=word;last=w[v]
    # Volumen por áreas de las cajas, frente a bases ponderadas enumeradas directamente.
    volume=0
    for z in range(max(Z for X,Y,Z in prev_boxes)):
        height=0;rect=sorted(((X,Y) for X,Y,Z in prev_boxes if Z>z),reverse=True)
        for x,y in rect:
            if y>height:volume+=(y-height)*x;height=y
    truth=sum(w[x]*w[y]*w[z] for x,y,z in combinations(w,3)
              if not any(x in L and y in L and z in L for L in total_sets))
    assert volume==truth
    return count,volume
if __name__=='__main__':
    rng=Random(300421)
    for single in (False,True):
        wins=mon=trials=0
        for q in (3,5,7):
            for t in range(2,min(5,q)):
                for _ in range(10):
                    a,b=trial(q,t,rng,single);wins+=a;mon+=b;trials+=1
        print('Singleton',single,'espacios',trials,'ventanas',wins,'volúmenes',mon)
