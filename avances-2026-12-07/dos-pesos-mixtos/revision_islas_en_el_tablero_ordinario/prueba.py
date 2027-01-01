"""Control independiente de ITO1. Python 3.10+."""
from collections import Counter
from itertools import combinations,combinations_with_replacement


def steps(segments):
    w=sum(segments)
    h=[]
    for r in segments:
        w-=r
        h.extend([w]*r)
    return h


def prefix(a,U):
    # Se excluyen las parejas internas de cada intervalo extremo.
    c=2*a
    heights=steps([c,*U,c])
    xends=(a-1,c-1)+tuple(c+sum(U[:i])-1 for i in range(1,len(U)+1))
    yends=(a-1,c-1)+tuple(c+sum(U[-i:])-1 for i in range(1,len(U)+1))
    marks={(x,y) for x in xends for y in yends if y<heights[x]}
    for x,y in marks:
        assert min(x,y)>=a-1
    hist=Counter()
    for i,h in enumerate(heights):
        for j in range(h):
            d=min(x+y-i-j for x,y in marks if x>=i and y>=j)
            assert 0<=d<=2*a-2
            hist[d]+=1
    for j in range(1,a):
        def r(v):return max(0,j+1-v)
        expected=4*sum(r(u) for u in U)
        expected+=sum(r(u)+r(v)-r(u+v) for u,v in combinations(U,2))
        assert (j+1)*hist[0]-hist[j]==expected


def example(a,t,k):
    # t rectas largas disjuntas y pares para el resto.
    s=3*a+2
    R=s+5
    M=R+2*a+7
    size=[(M+8)//a+i+k for i in range(t)]
    points=[a]*sum(size)+[1,a-1,2*a+1,a-1]+[a]*(4+k)
    if k:
        points[0]=1
    indices=[]
    offset=0
    for b in size:
        indices.append(list(range(offset,offset+b)))
        offset+=b
    long=[sum(points[x] for x in L) for L in indices]
    f=Counter()
    lines=Counter()
    forbidden=set()
    for L,w in zip(indices,long):
        assert w>M
        f.update(L)
        lines[w]+=1
        forbidden.update(combinations(L,2))
    for x,y in combinations(range(len(points)),2):
        if (x,y) not in forbidden:
            f.update((x,y))
            lines[points[x]+points[y]]+=1

    n=sum(points)
    G=n-a
    # h_r se obtiene por 1-m más la suma de tamaños menos uno.
    T=1-len(points)+sum(f.values())-sum(lines.values())
    assert sum(z*max(0,w-s) for w,z in lines.items())<=n-s
    widths=[w-R-(w-R)%a for w in long[:-1]]
    S=G-(long[-1]-a)-sum(widths)
    small=[points[x] for x in range(len(points)) if x not in indices[-1]]
    special=next(g for h in range(a) for g in combinations(small,h) if (S-sum(g))%a==0)
    rays=[*special]+[a]*((S-sum(special)+sum(widths))//a)+[long[-1]-a]
    assert sum(rays)==G
    col=steps(rays)
    # Desarrollo del numerador de (4) en grados crecientes.
    diff=lines.copy()
    diff[0]+=T
    diff[a]+=len(rays)-1
    for x,w in enumerate(points):
        diff[w]-=f[x]-1
    for g in rays:
        diff[a+g]-=1
    v=Counter()
    for i in range(n+1):
        v[i]=diff[i]+2*v[i-1]-v[i-2]
    assert sum(v.values())==sum(col)
    assert all(v[j]==0 for j in (n,n-1,n-2))
    # Islas definidas por sus columnas, sin fórmula previa de distancias.
    base={}
    cuts=S
    pairs=[]
    for w,d in zip(long,widths):
        for x in range(cuts,cuts+d):
            base[x]=G-cuts-w
        pairs.append((w,w-d))
        cuts+=d
    assert cuts==len([h for h in col if h])
    marks={(x,col[x]-1) for x in base if col[x+1]<col[x]}
    dist={}
    for x in reversed(range(S,cuts)):
        for y in reversed(range(base[x],col[x])):
            for i,j in ((x+1,y),(x,y+1)):
                if j<col[i]:
                    assert (i,j) in dist
            dist[x,y]=0 if (x,y) in marks else 1+min(
                 dist.get((x+1,y),n),dist.get((x,y+1),n))
    islands=Counter(dist.values())
    z=v.copy()
    z.subtract(islands)
    for j in range(n+1):
        def ramp(w):return max(0,w-j-1)
        if j>=a-1:
            assert islands[j]==sum(ramp(w)-ramp(u) for w,u in pairs)
        else:
            loss=sum((f[i]-1)*max(0,j+1-x) for i,x in enumerate(points))
            loss-=sum(frequency*max(0,j+1-x) for x,frequency in lines.items())
            assert (j+1)*z[0]-z[j]==loss
        if j>=2*a-1:
            goal=sum(cnt*ramp(x) for x,cnt in lines.items() if x<=M)
            goal+=sum(ramp(u) for w,u in pairs)
            goal-=sum((f[i]-1)*ramp(x) for i,x in enumerate(points))
            goal-=sum(ramp(a+g) for g in special)
            assert z[j]==goal
        assert z[j]>=0
    return len(dist),sum(col)


if __name__=='__main__':
    data=[example(a,t,k) for a in range(2,7) for t in (2,3,4,5) for k in (0,1)]
    print("Ejemplos",len(data),"área de islas y tableros",tuple(map(sum,zip(*data))))
    count=0
    for a in range(2,9):
        for r in range(min(a,4)):
            for u in combinations_with_replacement(range(1,a),r):
                prefix(a,u)
                count+=1
    print("Prefijos",count)
