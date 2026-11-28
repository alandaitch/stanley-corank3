"""Control del argumento con los pesos mínimos usados en el enunciado general."""
from itertools import combinations
from collections import Counter
def model(m):
    P=[(0,0)]+[(i,1) for i in range(1,m+1)]+[(2*i,2) for i in range(1,m+1)]
    flats=set()
    for (x,y),(u,v) in combinations(P,2):
        flats.add(frozenset((a,b) for a,b in P if (u-x)*(b-y)==(v-y)*(a-x)))
    axial=set(P[1:m+1]);anclas=set(P[m+1:])
    rest={f for f in flats if len(f)>2}
    expect={frozenset([P[0],P[i],P[m+i]]) for i in range(1,m+1)}
    if m>2:expect|={frozenset(axial),frozenset(anclas)}
    assert rest==expect
    sums=[2*m*p for p in range(1<<m)]
    count=pairs=0
    for s in range(m):
        low={k+m*int(bool(mask>>s&1))+a for mask,k in enumerate(sums) for a in range(m-s)}
        for t in range(s+1,m):
            pairs+=1
            for mask,k in enumerate(sums):
                if (mask>>s&1)==(mask>>t&1):continue
                for p in range(m-t):
                    b=k+p+m*int(bool(mask>>t&1))
                    assert all(c not in low for c in range(b,b+t-s+1))
                    count+=1
    return pairs,count
if __name__=='__main__':
    rs=[model(m) for m in range(2,13)]
    print('Familias',len(rs),'parejas',sum(v[0] for v in rs),'cortes superiores rechazados',sum(v[1] for v in rs))
