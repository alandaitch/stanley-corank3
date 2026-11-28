"""Une la reducción acumulada con rayos heterogéneos y reemplazos reales por pares."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from columnas_transversales import matrix

def check(groups,lines,n,d,st):
    a=n-1;A=matrix(a,d);quota=Counter()
    for l in lines:quota.update(range(2,len(l)))
    supply=Counter({j:d*d for j in range(2,n)})
    assert all(sum(c for j,c in quota.items() if j>=i)<=sum(c for j,c in supply.items() if j>=i) for i in range(2,n))
    wanted=sorted(quota.elements(),reverse=True);positions=[]
    for i,vec in enumerate(A,1):
        at=0
        for j,count in enumerate(vec,1):
            for _ in range(count):
                positions.append((j,i,at));at+=j
        assert at==d
    cuts={};hi=Counter();marked=set();partial=0;skip=0
    # Priman los segmentos largos; los cortos sobrantes reciben sólo unidades.
    need=0
    for j,i,at in sorted(positions,reverse=True):
        span=i*d;choose=[]
        while len(choose)<span and need<len(wanted):
            assert wanted[need]<=j
            choose.append(wanted[need]);need+=1
        choose.extend([1]*(span-len(choose)));choose.sort()
        if len(set(choose))>1:partial+=1
        for y,L in enumerate(choose):
            cuts[i,at,y]=set(range(at,at+j-L))|{at+j-1}
    assert need==len(wanted)
    dims=list(map(len,groups));height=0;prev=[];actual=Counter()
    for i,g in enumerate(dims):
        pieces=[(j,p) for j,k,p in positions if k==i]
        for x in reversed(range(g)):
            now=[0]*height
            for y in reversed(range(height)):
                always=i==0 or i>a or x<g-d or y<height-i*d
                if not always:
                    xx=x-(g-d);yy=y-(height-i*d)
                    j,at=next((j,p) for j,p in pieces if p<=xx<p+j)
                    always=xx in cuts[i,at,yy]
                if not always:
                    north=now[y+1] if y+1<height else 10**6;east=prev[y] if y<len(prev) else 10**6
                    now[y]=1+min(north,east)
                actual[now[y]]+=1
            prev=now
        height+=g
    goal=Counter()
    for l in lines:goal.update({j:len(l)-1-j for j in range(len(l)-1)})
    assert actual==goal
    st.update(geometrias=1,intervalos_recortados=partial,celdas=sum(actual.values()),rayos_desiguales=len(set(dims))>1,
              mas_de_d2_rectas_no_ordinarias=sum(len(l)>2 for l in lines)>d*d)

def main():
    rng=Random(814);st=Counter()
    for q,n in ((5,4),(7,6),(11,7),(13,9),(17,11),(19,12),(23,13)):
        for trial in range(5):
            gs=[list(range(i*q,(i+1)*q)) for i in range(n)]
            groups=[];ix=n*q
            for i,row in enumerate(gs):
                extra=rng.randint(0,2);groups.append(row+list(range(ix,ix+extra)));ix+=extra
            ext=[];used=set()
            for g in groups:used.update(combinations(g,2))
            for u,v in product(range(q),repeat=2):
                block=[i*q+(u*i+v)%q for i in range(n)]
                # Algunas transversales pagan varias triples sobre un mismo bloque.
                rng.shuffle(block)
                if trial%2==0:parts=[block] if rng.random()<.55 else [block[:3]]
                else:parts=[block[j:j+3] for j in range(0,n-2,3)]
                for p in parts:
                    p.sort();ext.append(p)
                    for pair in combinations(p,2):assert pair not in used;used.add(pair)
            for p in combinations(range(ix),2):
                if p not in used:ext.append(p)
            # Los nuevos índices pueden desordenar pares de grupos, nunca dentro de un grupo.
            check(groups,ext,n,q,st)
    print(dict(st))
if __name__=='__main__':main()
