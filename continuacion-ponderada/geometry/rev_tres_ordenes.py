"""Control del cálculo de cortes por apertura con matchings reales."""
from random import Random
from itertools import combinations,accumulate

def main():
    R=Random(898);passed=boxes=0
    for _ in range(3500):
        n=R.randrange(5,25);w=R.choices(range(1,13),k=n);w[0]=R.randrange(12,25);w[-1]=R.randrange(12,25)
        A=[];used=set();i=0
        while i<n-1:
            if R.randrange(2):A.append((i,i+1));used.add((i,i+1));i+=1
            i+=1
        rows=[A]
        for j in (1,2):
            g=[];free=list(range(n));R.shuffle(free)
            while len(free)>1 and R.randrange(5):
                u,v=sorted((free.pop(),free.pop()))
                if (u,v) not in used:g.append((u,v));used.add((u,v))
            rows.append(g)
        def wall(pairs,v,rev=False):
            order=list(range(n))[::-1] if rev else list(range(n));q={u:i for i,u in enumerate(order)}
            groups=[tuple(sorted(p,key=q.get)) for p in pairs]+[(u,) for u in order if all(u not in p for p in pairs)]
            groups.sort(key=lambda g:q[g[0]]);groupsum=[sum(w[u] for u in g) for g in groups]
            for k in range(1,n-1):
                active=[g for g in groups if q[g[0]]<k];ahead=sum(w[u] for g in active for u in g if q[u]>=k)
                if v is not None and ahead>v:return None
                if v is not None:assert len(active)<len(groups)
                assert sum(groupsum[:len(active)])==sum(w[u] for u in order[:k])+ahead
            return list(accumulate(groupsum))[:-1]
        H=wall(rows[0],None);B=wall(rows[1],w[-1]);C=wall(rows[2],w[0],True)
        if B is None or C is None:continue
        P=[0]+list(accumulate(w));W=P[-1]
        for i,j in combinations(range(1,n),2):
            x,y,z=P[i],P[j]-P[i],W-P[j]
            assert any(x<=c<=W-z for c in H) and any(x<=c<=W-y for c in B) and any(z<=c<=W-y for c in C);boxes+=1
        passed+=1
    print('geometrías que satisfacen las cargas',passed,'cajas del núcleo',boxes)
if __name__=='__main__':main()
