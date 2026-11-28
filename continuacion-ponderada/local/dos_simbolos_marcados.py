"""Dos símbolos dobles en una red latina. Verifica cada ventana y cada h-vector."""
from collections import Counter, defaultdict
from itertools import accumulate
from random import Random
from recta_y_centro import check_h

def folded(edges, weights):
    adj = defaultdict(list)
    for i,(u,v) in enumerate(edges):
        adj[u].append((i,v))
        adj[v].append((i,u))
    assert all(len(z)==2 for z in adj.values())
    cycles = []
    used = set()
    # La última arista toca el mínimo y lo tiene de extremo penúltimo.
    target = min(adj, key=weights.__getitem__)
    target_edge = adj[target][0][0]
    for i,(u,v) in enumerate(edges):
        if i in used:
            continue
        cycle = [u]
        edge_ids = []
        while True:
            used.add(i)
            edge_ids.append(i)
            if v == cycle[0]:
                break
            cycle.append(v)
            i,v = next((j,t) for j,t in adj[v] if j != i)
        if target_edge in edge_ids:
            idx=edge_ids.index(target_edge)
            # Colocar el mínimo como penúltimo vértice según orden plegado.
            seq = None
            for backwards in (False,True):
                orient = cycle[::-1] if backwards else cycle
                for j in range(len(orient)):
                    rot=orient[j:]+orient[:j]
                    order=rot[:1]
                    for t in range(1,len(rot)):
                        order.append(rot[(t+1)//2] if t%2 else rot[-t//2])
                    if order[-2]==target and set(order[-2:])==set(edges[target_edge]):
                        seq=order
                        break
                if seq is not None:
                    break
            assert seq is not None
            last=True
        else:
            seq=cycle[:1]
            for t in range(1,len(cycle)):
                seq.append(cycle[(t+1)//2] if t%2 else cycle[-t//2])
            last=False
        pos={v:j for j,v in enumerate(seq)}
        rows=sorted(edge_ids,key=lambda i:sorted(pos[v] for v in edges[i]))
        cycles.append((last,seq,rows))
    cycles.sort(key=lambda item:item[0])
    word=[]; rows=[]; boundaries=[]
    for _,verts,parts in cycles:
        if word:
            boundaries.append(len(word))
        word+=verts
        rows+=parts
    for i in boundaries:
        word[i-1],word[i]=word[i],word[i-1]
    return word,rows,len(cycles)

def sample(rng,n,kind,heavier):
    # Cambiamos intercalados del cuadrado cíclico cuando existen.
    table=[[(i+j)%n for j in range(n)] for i in range(n)]
    for _ in range(2*n*n):
        i,k=rng.sample(range(n),2);j=rng.randrange(n);l=table[i].index(table[k][j])
        if table[k][l]==table[i][j]:
            table[i][j],table[k][j]=table[k][j],table[i][j]
            table[i][l],table[k][l]=table[k][l],table[i][l]
    assert all(len(set(row))==n for row in table)
    assert all(len({row[j] for row in table})==n for j in range(n))
    syms=rng.sample(range(n),2);d=rng.randrange(2,6) if heavier else 2
    c=[d if j in syms else 1 for j in range(n)]
    if kind==0:
        b=[rng.randint(1,9)]*n
    elif kind==1:
        b=[1]*n;b[rng.randrange(n)]=rng.randint(2,12)
    else:
        b=[rng.randint(1,8) for _ in range(n)]
    if heavier:
        # Forma de umbral sin hipótesis sobre los valores individuales de B.
        b=[v+2*d for v in b]
    wa=[rng.randint(d-1,10) for _ in range(n)]
    E=[tuple(table[i].index(t) for t in syms) for i in range(n)]
    order,rows,cc=folded(E,b)
    # En la última componente de dos vértices el intercambio fronterizo puede
    # dejar un vértice anterior en la penúltima posición global.
    equal=len(set(b))==1
    labels=[]
    for i in rows:
        if equal:
            labels.append([b[0]+d]+[b[0]+1]*(n-2)+[b[0]+d])
        else:
            labels.append([b[j]+c[table[i][j]] for j in order])
    cuts=[list(accumulate(z)) for z in labels]
    for i in range(1,n):
        assert all(any(z<=t<=z+wa[rows[i]] for t in cuts[i-1]) for z in cuts[i])
    wc=[d,d]+[1]*(n-2);yb=sorted(b,reverse=True)
    native={(y-1,z-1) for y in accumulate(yb) for z in accumulate(wc)}
    for y,z in native:
        assert min(t-1-z for t in cuts[-1] if t>z)<=y+1,(n,kind,b,c,E,order,rows,labels[-1],y,z)
    offset=0;marked=set()
    for i,cut in zip(rows,cuts):
        offset+=wa[i];marked.update((offset-1,t-1) for t in cut)
    marked|={(x+offset,z) for x,z in native}
    p=3*n
    ls=[[p,*range(k*n,(k+1)*n)] for k in range(3)]
    ls.extend((i,n+j,2*n+table[i][j]) for i in range(n) for j in range(n))
    w=wa+b+c+[rng.choice((1,2,7,13))]
    W=sum(w)
    total=check_h([(W-x-z-2,x+1,z+1) for x,z in marked],p+1,ls,w)
    return Counter(cuadrados=1,multiciclo=cc>1,igual_B=equal,tercero_grande=d>2,
                   cuadrados_con_intercalados=int(any(table[i][j]!=(i+j)%n for i in range(n) for j in range(n))),
                   monomios=total)

if __name__=='__main__':
    rng=Random(5507311);stats=Counter()
    for i in range(120):
        stats+=sample(rng,3+i%7,i%3,i%4==0)
    print(dict(stats))
