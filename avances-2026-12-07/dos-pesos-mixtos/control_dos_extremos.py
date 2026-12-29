"""Comprobación independiente de las excepciones con una recta de dos puntos."""
from itertools import combinations
from collections import Counter


class V(tuple):
    def __add__(self,w):
        return V(x+y for x,y in zip(self,w))
    def __sub__(self,w):
        return V(x-y for x,y in zip(self,w))


zero = V([0]*5)
P,Q,U,J,T = [V(int(i==j) for i in range(5)) for j in range(5)]


def least(points):
    # Variables de base positivas. Se exige un mínimo válido en todo el ortante.
    ans = V(min(col) for col in zip(*points))
    assert ans in points
    return ans


def control(use_z,variant):
    Z = T if use_z else zero
    R = U+J+Z
    a = (P,Q,R-J,J,J+Z)
    n = sum(a,zero)
    lines = [(0,1),(0,2,3),(1,2,4),(0,4),(1,3),(3,4)]
    assert sorted(e for l in lines for e in combinations(l,2))==list(combinations(range(5),2))
    delta = J if variant else R-J
    sites = [(P,Q,R+Z+J),(P,Q+R,Z+J),(P+delta,Q+R+Z-delta,J),(P+R+Z,Q,J)]
    assert len(set(sites))==4
    assert all(sum(p,zero)==n and all(min(x)>=0 and x!=zero for x in p) for p in sites)
    A = Counter()
    for k in range(1,5):
        for S in combinations(sites,k):
            box = [least(v) for v in zip(*S)]
            for m in range(4):
                for face in combinations(box,m):
                    A[sum(face,zero)] += (-1)**(k+m+1)
    B = Counter({zero:1,n:-4})
    for l in lines:
        B[n-sum((a[i] for i in l),zero)] -= 1
    for i,v in enumerate(a):
        B[n-v] += sum(i in l for l in lines)-1
    assert A==B
    # Filas en orden decreciente. Se verifica también la dominación.
    rows = [[0],[1],[1,2,3]] if use_z else [[0],[1,2,3]]
    b = [R,Z,J] if use_z else [R,J]
    life = []
    used = []
    for j,row in enumerate(rows):
        M = n-sum(b[j:],zero)
        assert all(i in row or any(
            all(min(sites[k][r]-p[r])>=0 for r in range(2)) for k in row)
                   for i,p in enumerate(sites) if min(p[2]-(n-M))>=0)
        x = zero
        last_y = M
        for i in row:
            xx,yy,zz = sites[i]
            assert min(xx-x)>=0 and xx!=x and min(last_y-yy)>=0 and yy!=last_y
            assert min(zz-(n-M))>=0
            used.append((M-x-yy,b[j]))
            x,last_y = xx,yy
        used.append((M-x,b[j]))
    for i in range(4):
        life.append(sum((b[j] for j,row in enumerate(rows) if i in row),zero))
    paths = [(),(R,),((Z,R) if use_z else (R,)),((J,Z) if use_z else (J,)),(J,),(J,),(J,),(),(),()]
    target = [P+Q,P,Q,P,Q,J+Z,R-J,J+Z,J,J]
    sources = [sum((a[i] for i in l),zero) for l in lines]+life
    predicted = []
    for v,path,t in zip(sources,paths,target):
        for step in path:
            v = v-step
            predicted.append((v,step))
        assert v==t
    assert Counter(used)==Counter(predicted)
    print('Z positivo',use_z,'primer modelo',variant,'alturas',len(b),'flechas',len(used))


if __name__=='__main__':
    assert __debug__
    for use_z,variant in [(False,True),(False,False),(True,False)]:
        control(use_z,variant)
