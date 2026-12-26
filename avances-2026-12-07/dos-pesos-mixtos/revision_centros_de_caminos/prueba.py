"""Caminos de aristas incididas y control de todas las cotas centradas."""
from collections import Counter
from itertools import accumulate, product
from random import Random


def minimum(path,weights):
    sums=list(accumulate((weights[v] for v in path),initial=0))
    assert sums[-1]==0
    i=min(range(len(sums)),key=sums.__getitem__)
    return path[i:]+path[:i],max(sums)-min(sums)


def inspect(sign,E,unit,stat):
    n=len(sign)
    graph=[[] for _ in range(n)]
    values=[0]*n
    for i,(u,v,w) in enumerate(E):
        assert sign[u]+sign[v]==0 and 0<=w<=unit
        graph[u].append(i)
        graph[v].append(i)
        values[u]+=sign[u]*w
        values[v]+=sign[v]*w
    r=0
    cut=set()
    for x,J in enumerate(graph):
        if len(J)>=3:
            j=max(J,key=lambda i:E[i][2])
            extra=abs(values[x])-E[j][2]
            r=max(r,extra)
            cut.update((x,i) for i in J if i!=j)
    if r>unit:return False
    stat["grafos"]+=1
    stat["r cero"]+=not r
    stat["r interior"]+=0<r<unit
    S=list(sign)
    edges=[]
    for i,(u,v,w) in enumerate(E):
        if (u,i) in cut and (v,i) in cut:
            stat["doble corte"]+=1
            continue
        if (u,i) in cut:
            S.append(S[u])
            u=len(S)-1
            values.append(0)
        if (v,i) in cut:
            S.append(S[v])
            v=len(S)-1
            values.append(0)
        edges.append((u,v,w))
    # Recorridos por índices de aristas para admitir aristas paralelas.
    m=len(S)
    adj=[[] for _ in S]
    tail=values.copy()
    for j,(u,v,w) in enumerate(edges):
        for a,b in ((u,v),(v,u)):
            adj[a].append((j,b))
            tail[a]-=S[a]*w
    assert all(len(J)<=2 for J in adj)
    assert all(abs(d)<=r and (not d or len(adj[i])==1) for i,d in enumerate(tail))
    assert sum(tail)==0
    seen=set()
    closed=[]
    open_paths=[]
    for start in sorted(range(m),key=lambda i:len(adj[i])):
        if start in seen:continue
        path=[start]
        v=start
        prev=None
        while v not in seen:
            seen.add(v)
            moves=[(i,x) for i,x in adj[v] if i!=prev]
            if not moves:break
            prev,v=moves[-1]
            path.append(v)
        if len(path)>1 and path[-1]==path[0]:
            path.pop()
            assert all(not tail[v] for v in path)
            seq,span=minimum(path,values)
            assert span<=2*unit
            closed.extend(seq)
            stat["ciclos"]+=1
        elif len(path)==1:
            assert values[v]==0
            closed.append(v)
        else:
            assert len(adj[path[0]])==len(adj[path[-1]])==1
            assert sum(values[v] for v in path)==tail[path[0]]+tail[path[-1]]
            open_paths.append(path)
    # Puntos medios en unidades de media arista.
    used={-1:0,0:0,1:0}
    events=[]
    for path in open_paths:
        d=tail[path[0]]+tail[path[-1]]
        kind=(d>0)-(d<0)
        events.append((2*used[kind]+abs(d),kind,path))
        used[kind]+=abs(d)
    assert used[1]==used[-1]
    line=[]
    carried=0
    before=None
    for when,kind,path in sorted(events):
        if when and when==before:stat["empates de centros"]+=1
        before=when
        a,b=tail[path[0]],tail[path[-1]]
        assert abs(2*carried+a+b)<=2*r
        assert abs(carried)<=2*r
        if abs(carried+a)>r:
            path=path[::-1]
            stat["giros necesarios en esta lectura"]+=1
        anchor=carried+tail[path[0]]
        assert abs(anchor)<=r
        for v in path[:-1]:
            carried+=values[v]
            assert abs(carried-anchor)<=unit
        carried+=values[path[-1]]
        assert abs(carried)<=2*r
        line.extend(path)
        stat["caminos"]+=1
    assert carried==0
    piece,diff=minimum(line,values)
    assert diff<=2*(unit+r)
    real=[v for v in piece+closed if v<n]
    assert sorted(real)==list(range(n))
    assert all(0<=v<=2*(unit+r) for v in accumulate(values[i] for i in real))
    return True


def exhaustive(u,v,h):
    stat=Counter()
    P=[(i,u+j) for i,j in product(range(u),range(v))]
    for t in product(range(h+1),repeat=len(P)):
        E=[(a,b,w) for (a,b),w in zip(P,t) if w]
        inspect([1]*u+[-1]*v,E,h,stat)
    print(u,v,h,sorted(stat.items()),flush=True)


def random_tests():
    R=Random(538)
    stat=Counter()
    for _ in range(2048):
        u,v=R.randint(1,20),R.randint(1,20)
        h=R.randint(2,200)
        W=[(R.randrange(u),u+R.randrange(v),R.randint(0,h)) for _ in range(R.randint(0,3*(u+v)))]
        M=[[] for _ in range(u+v)]
        for a,b,w in W:
            M[a].append(w)
            M[b].append(w)
        unit=max([h]+[sum(p)-max(p) for p in M if len(p)>=3])
        assert inspect([1]*u+[-1]*v,W,unit,stat)
    print("Con paralelas y ceros",sorted(stat.items()),flush=True)


if __name__=="__main__":
    exhaustive(2,3,4)
    exhaustive(3,3,2)
    random_tests()
