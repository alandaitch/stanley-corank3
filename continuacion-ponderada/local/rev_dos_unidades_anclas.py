"""Dos unidades junto a anclas de masas libres, verificando las proyecciones completas."""
from itertools import accumulate,combinations
from random import Random
from collections import Counter,defaultdict
from recta_y_centro import check_h

def validate(Z, rows, pairrow, generic, weights, st):
    # Los dos elementos unitarios vienen después de las anclas.
    U={len(Z),len(Z)+1}
    edges=[];adj=defaultdict(list);last=max(weights)+1
    for i,partners in enumerate(rows):
        ends={j for j,u in partners}
        if len(ends)==1:
            ends.add(last);last+=1
        u,v=sorted(ends);edges.append((u,v))
        adj[u].append((v,i));adj[v].append((u,i))
    assert all(1<=len(adj[v])<=2 for v in adj)
    comps=[];seen=set()
    for v in sorted(adj):
        if v in seen:continue
        comp={v};todo=[v]
        while todo:
            x=todo.pop()
            for y,i in adj[x]:
                if y not in comp:comp.add(y);todo.append(y)
        seen|=comp
        ends=[x for x in comp if len(adj[x])==1]
        x=(ends or sorted(comp))[0];route=[];taken=set()
        while x not in route:
            route.append(x)
            nexts=[(y,i) for y,i in adj[x] if i not in taken]
            if not nexts:break
            x,i=nexts[0];taken.add(i)
        assert len(route)==len(comp)
        if not ends:route=[route[0]]+[route[(j+1)//2] if j%2 else route[-j//2] for j in range(1,len(route))]
        pos={v:i for i,v in enumerate(route)}
        erows=sorted(taken,key=lambda i:sorted(pos[x] for x in edges[i]))
        comps.append((route,erows))
        st['ciclos' if not ends else 'caminos']+=1
    order=[];centers=[];cuts=[]
    for word,rs in comps:
        if order:cuts.append(len(order))
        order+=word;centers+=rs
    for k in cuts:order[k],order[k-1]=order[k-1],order[k]
    order.extend(x for x in Z if x not in order)
    centers.reverse()
    A0=len(Z)+2
    ids=list(range(A0,A0+len(rows)+int(pairrow)+generic))
    lns=[ids];matrices=[]
    for i,r in enumerate(rows):lns.extend((ids[i],j,u) for j,u in r)
    if pairrow:lns.append([ids[len(rows)],*U])
    for i in centers:
        partners=dict(rows[i]);orphan=U-set(partners.values())
        fake=next((x for x in edges[i] if x not in Z),None)
        if fake is not None:partners[fake]=orphan.pop()
        gr=[]
        for v in order:
            g=([v] if v in Z else [])+([partners[v]] if v in partners else [])
            if g:gr.append(g)
        matrices.append((ids[i],gr))
    if pairrow:
        pos=min((order.index(x) for x in edges[centers[-1]]),default=0) if centers else 0
        gr=[]
        for j,v in enumerate(order):
            if v in Z:gr.append([v])
            if pos==j:gr.append(sorted(U))
        if not order:gr=[sorted(U)]
        matrices.append((ids[len(rows)],gr))
    gr=[[s] for g in matrices[-1][1] for s in g] if matrices else [[v] for v in [*Z,*sorted(U)]]
    matrices.extend((x,gr) for x in ids[len(rows)+int(pairrow):])
    assert matrices
    V=sum(weights[x] for x in [*Z,*U]);N=V
    singles=[v for g in matrices[0][1] for v in g]
    prefix=list(accumulate(weights[j] for j in singles))[:-1]
    boxes=[(x,y-x,V-y) for x,y in combinations(prefix,2)]
    for q,gs in matrices:
        assert sorted(v for g in gs for v in g)==list(range(A0))
        cs=list(accumulate(sum(weights[s] for s in g) for g in gs))
        if N==V:cs.pop()
        for x,y,z in boxes:assert any(x<=u<=N-z for u in cs)
        h=weights[q];boxes=[(x,h+y,z) for x,y,z in boxes]+[(c,h,N-c) for c in cs];N+=h
    st['monomios']+=check_h(boxes,len(weights),lns,[weights[j] for j in range(len(weights))])
    st['geometrias']+=1;st['doblete_final']+=pairrow

def run(rng,st):
    for i in range(120):
        nz=rng.randint(2,11);Z=list(range(nz));U=[nz,nz+1]
        f=Z[:];g=Z[:];rng.shuffle(f);rng.shuffle(g);rows=[]
        for v,w in zip(f,g):
            if v!=w and rng.randrange(4):
                rows.append([(v,U[0]),(w,U[1])])
            else:
                rows.append([(v,U[0])])
                if rng.randrange(4):rows.append([(w,U[1])])
        pair=i%2==0;nG=rng.randrange(3);n=nz+2+len(rows)+pair+nG
        weights={j:(1 if j in U else rng.randint(1,8)) for j in range(n)}
        validate(Z,rows,pair,nG,weights,st)
if __name__=='__main__':
    st=Counter();run(Random(543112),st);print(dict(st))
