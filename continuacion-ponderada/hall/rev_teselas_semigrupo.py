"""Subdivide rayos de diseños transversales; calcula todas las distancias globales."""
from itertools import combinations,accumulate
from collections import Counter
from random import Random
def pieces(n,s,r):
    possible=[(a,(n-a*s)//(s+1)) for a in range(n//s+1) if (n-a*s)%(s+1)==0];x,y=r.choice(possible);v=[s]*x+[s+1]*y;r.shuffle(v);return v
def case(s,q,r):
    # Se usan s+1 grupos y el transversal afín de orden primo q.
    seen=set()
    for a in range(q):
        for m in range(q):
            for x,y in combinations([(i,(a+i*m)%q) for i in range(s+1)],2):assert (x,y) not in seen;seen.add((x,y))
    parts=[pieces(q,s,r) for _ in range(s+1)];big={s:[],s+1:[]};tiles=[]
    for i,j in combinations(range(s+1),2):
        yy=i*q
        for h in parts[i]:
            xx=(s-j)*q
            for w in parts[j]:
                t=(xx,yy,w,h);tiles.append(t)
                if w==h:big[w].append(t)
                xx+=w
            yy+=h
    spec={}
    for c,ws in big.items():
        r.shuffle(ws);n=len(ws);den=s+1 if c==s else s
        assert 2*n%den==0;t=2*n//den
        if c==s:
            for _ in range(t//2):spec[ws.pop()]=('right',0)
            if t%2:spec[ws.pop()]=('right_half',c//2)
        else:
            for x in range(c-1):
                for _ in range(t//2):spec[ws.pop()]=('extra',x)
            if t%2:
                for x in range((c-1)//2):spec[ws.pop()]=('extra',x)
    marks=set();sites=set()
    for cell in tiles:
        X,Y,w,h=cell;role,x=spec.get(cell,('normal',0))
        for i in range(w):
            for j in range(h):
                p=(X+i,Y+j);sites.add(p)
                if i==w-1 or (j==h-1 and (role in ('normal','extra') or (role=='right_half' and i>=x))) or (role=='extra' and not j and i==x):marks.add(p)
    dist={}
    for x,y in sorted(sites,key=sum,reverse=True):
        dist[x,y]=0 if (x,y) in marks else 1+min(dist[z] for z in ((x+1,y),(x,y+1)) if z in sites)
    assert Counter(dist.values())=={j:(s-j)*q*q for j in range(s)}
    return len(sites),int(any(w!=h for _,_,w,h in tiles))
def main():
    r=Random(42585);a=Counter()
    for s in (2,3,4,5):
        for q in (5,7,11,13,17,19,23,29,31):
            if q<s+1 or not any((q-i*s)%(s+1)==0 for i in range(q//s+1)):continue
            for _ in range(2):
                n,m=case(s,q,r);a.update(disenos=1,sitios=n,tableros_mixtos=m)
    print(dict(a))
if __name__=='__main__':main()
