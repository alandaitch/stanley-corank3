"""Comprueba dos paredes ponderadas con componentes alternas y privados pesados."""
from itertools import accumulate
from random import Random


def construir(rng, sizes):
    groups=[]
    weights=[]
    edges=[]
    components=[]
    for num,closed in sizes:
        ids=list(range(len(groups),len(groups)+num))
        groups.extend([] for _ in ids)
        es=[]
        for j in range(num if closed else num-1):
            g,h=ids[j],ids[(j+1)%num]
            u,v=len(weights),len(weights)+1
            groups[g].append(u);groups[h].append(v)
            weights.extend(rng.choices(range(1,11),k=2))
            es.append((g,h,u,v))
            edges.append((u,v))
        for g in ids:
            for j in range(rng.randint(1,3)):
                groups[g].append(len(weights));weights.append(rng.randint(1,100))
        components.append((ids,es))
    return groups,weights,edges,components


def auditar(groups,weights,edges,components):
    entire=[]
    word=[]
    p_groups=[]
    inverse={u:v for x,y in edges for u,v in ((x,y),(y,x))}
    for ids,es in components:
        if not es:
            entire.append((0,list(groups[ids[0]]),[ids[0]],[[u] for u in groups[ids[0]]]))
            continue
        g,h,u,v=max(es,key=lambda e:max(weights[e[2]],weights[e[3]]))
        direction=1
        if weights[v]>weights[u]:u,v,g,h,direction=v,u,h,g,-1
        k=ids.index(h)
        order=[ids[(k+direction*j)%len(ids)] for j in range(len(ids))]
        assert order[-1]==g
        pts=[]
        for j,q in enumerate(order):
            previous=order[j-1]
            nxt=order[(j+1)%len(order)]
            left=v if j==0 else next((w for w in groups[q] if w not in (u,v) and inverse.get(w) in groups[previous]),None)
            right=u if j+1==len(order) else next((w for w in groups[q] if w not in (u,v) and inverse.get(w) in groups[nxt]),None)
            if left is not None:pts.append(left)
            pts.extend(w for w in groups[q] if w not in (left,right))
            if right is not None:pts.append(right)
        assert pts[0]==v and pts[-1]==u
        qgroups=[[v,u]]
        i=1
        while i<len(pts)-1:
            x=pts[i]
            if x in inverse:
                assert inverse[x]==pts[i+1]
                qgroups.append(pts[i:i+2]);i+=2
            else:qgroups.append([x]);i+=1
        entire.append((weights[u],pts,order,qgroups))
    q_groups=[]
    for _,pts,order,part in sorted(entire,key=lambda s:s[0]):
        word+=pts;p_groups.extend(groups[q] for q in order);q_groups+=part
    W=sum(weights)
    pref=list(accumulate(weights[u] for u in word))
    p=list(accumulate(sum(weights[x] for x in G) for G in p_groups))[:-1]
    q=list(accumulate(sum(weights[x] for x in G) for G in q_groups))[:-1]
    active=[{word.index(x) for x in G} for G in p_groups if len(G)>=3]
    boxes=0
    for i in range(len(word)-2):
        for j in range(i+1,len(word)-1):
            if any(i in G and j+1 in G for G in active):continue
            assert any(pref[i]<=v<=pref[j] for v in p)
            assert any(pref[i]<=v<=pref[i]+W-pref[j] for v in q)
            boxes+=1
    return boxes


if __name__ == '__main__':
    rng=Random(777)
    boxes=0
    for n in range(180):
        sizes=[(rng.randint(2,7),rng.choice([True,False])) for j in range(rng.randint(1,3))]
        if rng.randrange(2):sizes.append((1,False))
        boxes+=auditar(*construir(rng,sizes))
    print('espacios',180,'cajas',boxes,'ventanas verificadas',2*boxes)
