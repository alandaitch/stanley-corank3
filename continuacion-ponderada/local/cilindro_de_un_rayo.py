"""Cilindros de orientaciones distintas sobre geometrías apuntadas verdaderas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from rev_pegado_masa_cinco import seed,rank,lines_on
from recta_y_centro import check_h

def case(rng,i):
    k=rng.randrange(6,19);r=1 if i%3==0 else rng.randrange(2,16)
    carry=(rng.randrange(1,5) if i%2 else 0);p=k+r+carry;B=list(range(k));oldA=list(range(k,k+carry));A=list(range(k+carry,p));rays=[];j=0
    while j<k:
        w=rng.randint(1,min(3,k-j));rays.append(B[j:j+w]);j+=w
    ls=[g+[p] for g in rays]+[A+oldA+[p]]
    used={tuple(sorted(e)) for g in ls for e in combinations(g,2)}
    for a in A:
        avail=B[:];rng.shuffle(avail)
        while len(avail)>1:
            u=avail.pop();target=rng.choice([1,1,1,1,2,3,4,5,6]);new=[u]
            for v in avail[:]:
                if len(new)==target:break
                if all(tuple(sorted((v,t))) not in used for t in new):new.append(v);avail.remove(v)
            if len(new)>1:
                ls.append([a]+new);used.update(tuple(sorted(e)) for e in combinations([a]+new,2))
    for j in range(15):
        g=rng.sample(B,rng.randrange(3,6));e={tuple(sorted(x)) for x in combinations(g,2)}
        if not e&used:ls.append(g);used|=e
    if rank(B,ls)<3:return None
    full=lines_on(range(p+1),ls)
    lengths=sorted((len(set(g)&set(B)) for g in full if p not in g and set(g)&set(A)),reverse=True)
    assert sum(lengths)==r*k
    non=[v for v in lengths if v>1]
    if r>1 and sum(non[::k])>r:return None
    mark=set()
    if r==1:
        for j in accumulate(lengths):mark.add((0,j-1))
    else:
        left=0
        for j in range(0,len(non),k):
            pack=non[j:j+k];width=pack[0]
            for z,v in enumerate(sorted(pack+[1]*(k-len(pack)))):
                mark.add((left+width-1,z))
                mark.update((x,z) for x in range(left,left+width-v))
            left+=width
        mark.update((x,z) for x in range(left,r) for z in B)
        assert all((r-1,z) in mark for z in B)
    distances=Counter(min(u+v-x-z for u,v in mark if u>=x and v>=z) for x in range(r) for z in B)
    want=Counter(h for t in lengths for h in range(t));assert want==distances
    proj=[1]*(p+1);proj[p]=2
    core=B+oldA; ray=([*rays,oldA] if oldA else rays)
    g0,_=seed(core,core+[p],p,proj,ls,rng,ray,max_length=6)
    marks_b={(y-1,x-1) for x,y,z in g0}
    assert all(z<k for y,z in marks_b)
    mon=0
    for a in [max(1,lengths[0]-1) if r==1 else 1,rng.randint(7,16)]:
        W=k+r+carry
        boxes=[(a+W-2-y-z,y+1,z+1) for y,z in marks_b]+[(x+1,a+W-2-x-z,z+1) for x,z in mark]
        mon+=check_h(boxes,p+1,ls,[1]*p+[a])
    return Counter(geometrias=1,monomios=mon,distancias=r*k,rayo_individual=int(r==1),con_secantes_largas=int(lengths[0]>=4),rayo_previo=int(carry>0))
if __name__=='__main__':
    rng=Random(842913);st=Counter()
    for i in range(260):
        res=case(rng,i)
        if res:st.update(res)
    print(dict(st));assert st['con_secantes_largas']>10
