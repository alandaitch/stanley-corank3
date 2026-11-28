"""Pila para triples monocromáticas o arcoíris, a partir de incidencia efectiva."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo

def cuts(parts):return list(accumulate(parts))[:-1]
def nested(row,upper,step):
    assert all(any(u<=c<=u+step for c in row) for u in upper),(row,upper,step)
def brow(k,m,pairs,B,C):
    r=k if k<m else 2*(m//2)
    use=min(pairs,r//2)
    assert r-2*use<=k-2*pairs
    return [C,2*B,C]*use+[C,B]*(r-2*use)+[2*B]*(pairs-use)+[B]*(k-2*pairs-(r-2*use))+[C]*(m-r)
def HBC(t,n,m,B,C):
    s=min(n,m);return [B+C]*t+[a for _ in range(s-t) for a in (B,C)]+[B]*(n-s)+[C]*(m-s)
def verify(w,colors,lines):
    sets=[{i for i,c in enumerate(colors) if c==v} for v in range(3)];H,BG,CG=sets;B=w[next(iter(BG))];C=w[next(iter(CG))];n=len(BG);m=len(CG)
    together={h:sum(len(L)==3 and h in L and bool(L&BG) and bool(L&CG) for L in lines) for h in H}
    order=sorted(H,key=together.get)+sorted(BG)+sorted(CG);alive=set(order);old=None;removed=0;maxs=[];steps=0
    for x in order:
        if any(alive<=L for L in lines):break
        alive.remove(x);groups={L&alive for L in lines if x in L and L&alive}
        if x in H:
            parts=HBC(together[x],n,m,B,C)
            parts+=[sum(w[i] for i in S) for S in sorted((S for S in groups if S&H),key=lambda s:(len(s),min(s)))]
        elif x in BG:
            k=len(alive&BG);pairs=sum(S<=BG and len(S)==2 for S in groups);parts=brow(k,m,pairs,B,C)
        else:parts=[sum(w[i] for i in S) for S in groups]
        assert Counter(parts)==Counter(sum(w[i] for i in S) for S in groups)
        cs=cuts(parts);assert cs
        if old is not None:nested(old,cs,w[x])
        W=sum(parts);removed+=w[x];maxs.extend((c-1,W-c-1,removed-1) for c in cs);old=cs;steps+=1
    N=sum(w);rows=Counter();height={}
    for X,Y,Z in maxs:
        assert X+Y+Z==N-3
        for x in range(X+1):
            for y in range(Y+1):height[x,y]=max(height.get((x,y),-1),Z)
    for (x,y),z in height.items():rows[x+y]+=1;rows[x+y+z+1]-=1
    h=list(accumulate(rows[d] for d in range(N-2)));assert h==hgeo(lines,w)
    return sum(h),steps
def main():
    r=Random(613270);stats=Counter()
    for _ in range(170):
        h,n,m=[r.randint(1,11) for _ in range(3)];colors=[0]*h+[1]*n+[2]*m;b,c=sorted(r.sample(range(1,8),2),reverse=True);A=r.randint(1,11);w=[A]*h+[b]*n+[c]*m
        N=len(w);tr=[];used=set();poss=list(combinations(range(N),3));r.shuffle(poss)
        for t in poss:
            e=set(combinations(t,2))
            if len({colors[i] for i in t})!=2 and e.isdisjoint(used) and r.randrange(5):tr.append(t);used|=e
        if N==3 and tr:continue
        ls=lineas_completas(N,tr);v,s=verify(w,colors,ls);stats.update(espacios=1,monomios=v,filas=s,mayoria_B=int(n>m))
    from validar_steiner_tres import plane
    for m in (3,5,7,9):
        tr=plane(m);ls=lineas_completas(3*m,tr)
        for A,b,c in ((2,5,4),(7,3,1),(1,4,3),(1,1,1)):
            v,s=verify([A]*m+[b]*m+[c]*m,[0]*m+[1]*m+[2]*m,ls);stats.update(densos=1,monomios=v,filas=s)
    for m in range(1,20):
        for k in range(1,32):
            for B,C in ((1,1),(3,2),(7,2),(8,7)):
                for p in range(k//2+1):
                    old=cuts(brow(k,m,p,B,C))
                    for q in range((k-1)//2+1):
                        new=cuts(brow(k-1,m,q,B,C));nested(old,new,B);stats['pares_de_filas']+=1
                for t in range(min(m,k+1)+1):
                    old=cuts(HBC(t,k+1,m,B,C))
                    for p in range(k//2+1):
                        new=cuts(brow(k,m,p,B,C));nested(old,new,B);stats['inicios']+=1
    print(dict(stats))
if __name__=='__main__':main()
