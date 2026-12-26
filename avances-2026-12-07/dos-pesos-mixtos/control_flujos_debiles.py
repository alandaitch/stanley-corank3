"""Superposición, contracción y ventanas débiles por flujo máximo. Python y NetworkX."""

from collections import Counter
from itertools import combinations_with_replacement, combinations, product
import networkx as nx


def profile(M,E):
    A = Counter(x for x in M.values() if x)
    A.subtract(d for i,j,d in E if d)
    return A


def verify(M,E,B):
    n = sum(d for i,d in B[0])
    assert min(M.values())>=0
    assert all(0<=d<=min(M[i],M[j]) for i,j,d in E)
    assert all(sum(d for i,d in H)==n for H in B)
    for k in (1,2):
        assert sum(x**k for x in M.values())-sum(d**k for i,j,d in E)==n**k
    for H in B:
        G = nx.DiGraph()
        for i,m in M.items():
            G.add_edge(i,'b',capacity=m)
        for z,(i,j,d) in enumerate(E+[(v,v,g) for v,g in H]):
            G.add_edge('a',('e',z),capacity=d)
            for end in (i,j):
                G.add_edge(('e',z),end,capacity=d)
        if nx.maximum_flow_value(G,'a','b') != sum(M.values()):
            return False
    return True


def collapse(M,E,B,op):
    old = profile(M,E)
    E = [(i,j,d) for i,j,d in E if d]
    B = [[(i,d) for i,d in H if d] for H in B]
    G = nx.Graph([(i,j) for i,j,d in E])
    G.add_edges_from((i,'*') for H in B for i,d in H)
    component = set(nx.node_connected_component(G,'*'))
    M = {i:m for i,m in M.items() if i in component}
    E = [(i,j,d) for i,j,d in E if i in component]
    count = 0
    while True:
        assert all(i!=j for i,j,d in E)
        assert profile(M,E)==old
        possible = [(k,i,j) for k,(u,v,d) in enumerate(E) for i,j in ((u,v),(v,u)) if d==M[i]]
        if not possible:
            assert verify(M,E,B)
            return count
        z,v,w = op(possible)
        del E[z]
        del M[v]
        sub = lambda i: w if i==v else i
        E = [(sub(i),sub(j),d) for i,j,d in E]
        B = [[(sub(i),d) for i,d in H] for H in B]
        count += 1


def stress(M,E,B):
    # Subdivisiones en serie y componentes cerradas con perfil nulo.
    M,E,B = dict(M),list(E),[list(H) for H in B]
    i,j,d = E.pop(0)
    x = len(M)
    for u in range(3):
        M[x+u] = d
        E.append((i,x+u,d))
        i = x+u
    E.append((i,j,d))
    x += 3
    M.update({x:7,x+1:3,x+2:3,x+3:0})
    E.extend([(j,x,0),(x,x,7),(x+1,x+2,3),(x+2,x+1,3),(x+3,j,0)])
    B[0].append((x+3,0))
    return M,E,B


def rows(points,R,phi,a):
    M,E,B = {},[],[[],[],[]]
    F = []
    for j,row in enumerate(R):
        u = a[points[j+1]]
        G = [sum(a[q] for q in block) for block in row]
        nodes = list(range(len(M),len(M)+len(G)))
        F.append(nodes)
        for i,v in enumerate(nodes):
            M[v] = G[i]+u
            if i:
                E.append((nodes[i-1],v,u))
        if j:
            for v,h,k in zip(F[-2],phi[j-1],phi[j-1][1:]):
                for l in range(h,k):
                    E.append((v,nodes[l],G[l]))
        B[0].append((nodes[-1],u if j else M[0]))
        B[2].append((nodes[0],u if j else M[0]))
    B[1] = [(v,g+u*(v==nodes[-1])) for v,g in zip(nodes,G)]
    return M,E,B


def insertion():
    points = [1,2,3,4]
    R = [[(1,)],[(1,),(2,)],[(1,),(2,),(3,)]]
    phi = [(0,2),(0,1,3)]
    for k in range(1,5):
        a = {q:int(q<=k) for q in points}
        M,E,B = rows(points[:3],R[:2],phi[:1],a)
        # Tres salidas del color 2. Al subdividir pasan a las tres caras nuevas.
        B[1] = [(1,a[1]),(2,a[2]),(2,a[3])]
        assert verify(M,E,B)
        for r,(i,d) in enumerate(B[1],1):
            v = 2+r
            M[v] = d+a[4]
            E.append((i,v,d))
        E.extend([(3,4,a[4]),(4,5,a[4])])
        B[0].append((5,a[4]))
        B[1] = [(3,a[1]),(4,a[2]),(5,a[3]),(5,a[4])]
        B[2].append((3,a[4]))
        assert verify(M,E,B)
        A = Counter(sum(a[p] for p in line) for line in combinations(points,2))
        A.subtract(list(a.values())*2)
        A.pop(0,None)
        assert profile(M,E)==A
    print("Inserción de la cuarta letra uniforme en cuatro capas")


def fano():
    points = list(range(7,0,-1))
    R = []
    for p in points[1:]:
        R.append(sorted({tuple(sorted({q,p^q}&set(range(p+1,8)))) for q in range(p+1,8)}))
    assert R==[[(7,)],[(6,),(7,)],[(5,),(6,),(7,)],[(4,7),(5,6)],
               [(3,),(4,6),(5,7)],[(2,3),(4,5),(6,7)]]
    R[3].reverse()
    R[4][1:] = R[4][:0:-1]
    R[5][1:] = R[5][:0:-1]
    maps = [(0,2),(0,1,3),(0,1,1,2),(0,2,3),(0,1,2,3)]
    lines = {tuple(sorted([p,q,p^q])) for p,q in combinations(points,2)}
    total = Counter()
    for delta in product(range(2),repeat=7):
        if not any(delta):
            continue
        a = {p:sum(delta[p-1:]) for p in points}
        M,E,B = rows(points,R,maps,a)
        assert verify(M,E,B)
        target = Counter(sum(a[p] for p in L) for L in lines)
        target.subtract(list(a.values())*2)
        target.pop(0,None)
        assert profile(M,E)==target
        total['capas y sumas'] += 1
        for G in ((M,E,B),stress(M,E,B)):
            assert verify(*G)
            assert profile(G[0],G[1])==target
            for op in (min,max):
                total['contracciones'] += collapse(*G,op)
    print("Fano",sorted(total.items()))
    all_maps = [[(0,)+v+(len(B),)
                for v in combinations_with_replacement(range(len(B)+1),len(A)-1)]
                for A,B in zip(R,R[1:])]
    stats = Counter()
    for phi in product(*all_maps):
        ok = True
        for k in range(1,8):
            a = {p:int(p<=k) for p in points}
            M,E,B = rows(points,R,phi,a)
            windows = True
            for j,(old,new,F) in enumerate(zip(R,R[1:],phi)):
                Y = [0]+[sum(a[q] for block in old[:i] for q in block) for i in range(1,len(old)+1)]
                Z = [sum(a[q] for block in new[:l] for q in block) for l in F]
                windows &= all(0<=z-y<=a[points[j+1]] for y,z in zip(Y,Z))
            possible = all(0<=d<=min(M[i],M[j]) for i,j,d in E) and verify(M,E,B)
            assert windows==possible
            stats['capa y mapa'] += 1
            stats['admisibles'] += int(possible)
            ok &= possible
        stats['mapas'] += 1
        stats['todas las capas'] += int(ok)
    print("Ventanas",sorted(stats.items()))


if __name__=="__main__":
    print("NetworkX",nx.__version__)
    insertion()
    fano()
