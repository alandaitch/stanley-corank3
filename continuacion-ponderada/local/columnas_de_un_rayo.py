"""Placa para r puntos, admitiendo un tamaño grande arbitrario por secante."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from rev_pegado_masa_cinco import lines_on,seed
from recta_y_centro import check_h

def trial(rng,i):
    M=rng.randrange(3,9);r=rng.randrange(2,14);k=rng.randrange(M+2,3*M+8)
    b=list(range(k));extra=rng.randrange(4);a0=list(range(k,k+extra))
    add=list(range(k+extra,k+extra+r));p=add[-1]+1
    G=[];o=0
    while o<k:
        t=rng.choice([1,1,1,2,3]);G.append(b[o:o+t]);o+=t
    lines=[[p,*q] for q in G if len(q)>1]+[[p,*a0,*add]]
    used={pair for g in lines for pair in combinations(sorted(g),2)}
    def insert(g):
        pairs=set(combinations(sorted(g),2))
        if pairs&used:return False
        used.update(pairs);lines.append(g);return True
    for v in add:
        for _ in range(rng.randrange(3,35)):
            h=rng.choice([2,2,M]);insert([v]+rng.sample(b,h))
    for _ in range(15):insert(rng.sample(b,rng.randrange(3,6)))
    prev=b+a0
    if a0:G.append(a0)
    sub=lines_on(prev+[p],lines)
    H=max(len(q) for q in sub if p not in q)
    try:gen,_=seed(prev,prev+[p],p,[1]*p+[2],lines,rng,G,max_length=H)
    except TypeError:return Counter(semilla_pendiente=1)
    oldmarks=[(y-1,x-1) for x,y,z in gen];full=lines_on(range(p+1),lines)
    cols=[sorted([len(set(g)&set(b)) for g in full if q in g and p not in g],reverse=True) for q in add]
    assert all(sum(v)==k and set(v)<={1,2,M} for v in cols)
    cols.sort(key=lambda c:c.count(M));marks={(x,h-1) for x,c in enumerate(cols) for h in accumulate(c)}
    d={};hist=Counter()
    for x in reversed(range(r)):
        for z in reversed(range(k)):
            h=0 if (x,z) in marks else min(d.get((x+1,z),k+r),d.get((x,z+1),k+r))+1
            assert h==min(v-z for u,v in marks if u==x and v>=z);d[x,z]=h;hist[h]+=1
    assert hist==Counter(j for c in cols for t in c for j in range(t))
    vol=0
    for a in {M-1,rng.randint(M,21)}:
        W=a+p
        boxes=[(W-2-y-z,y+1,z+1) for y,z in oldmarks]+[(x+1,W-2-x-z,z+1) for x,z in marks]
        vol+=check_h(boxes,p+1,lines,[1]*p+[a])
    allparts=sorted((t for c in cols for t in c if t>1),reverse=True)
    return Counter(geometrias=1,monomios=vol,nuevo_frente_a_franjas=int(sum(allparts[::k])>r),
                   con_grande=int(M in allparts),rayo_retocado=int(bool(a0)),
                   con_8=int(8 in allparts))
if __name__=='__main__':
    rng=Random(991883);st=Counter()
    for i in range(180):st+=trial(rng,i)
    print(dict(st))
