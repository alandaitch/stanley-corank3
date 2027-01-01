"""Comprobación auxiliar de Períodos con triples."""
from collections import Counter, deque
from itertools import product
import sys
import z3


def ages(seeds,step):
    distances = {x:0 for x in seeds}
    wave = deque(distances)
    while wave:
        p = wave.popleft()
        for q in step(*p):
            if q not in distances:
                distances[q] = 1+distances[p]
                wave.append(q)
    counts = Counter(distances.values())
    return distances, [counts[i] for i in range(max(counts)+1)]


def corner(p,q,r,s,t):
    u,v=t-r,s-p
    d=p*r-(p-u)*(r-v)
    # Residuo de la adjunta que identifica la clase módulo la retícula.
    a,b=(r,r-v),(p-u,p)
    def step(x,y):
        for i,j in (a,b):
            yield (x-i)%d,(y-j)%d
    D,H=ages([(0,0)],step)
    assert len(D)==d and H[:3]==[1,2,3]
    lhs=Counter()
    for i,k in enumerate(H):
        lhs[i]+=k
        lhs[i+1]-=2*k
        lhs[i+2]+=k
    rhs=Counter([0,s,t])
    rhs.subtract([p,q,r])
    assert lhs==rhs
    return H


def seven():
    seeds=[(2,0),(6,1),(2,3),(5,4),(8,4),(3,7),(7,7)]
    def step(i,j):
        yield (i-1)%9,j
        yield (i-2*(j==0))%9,(j-1)%8
    D,H=ages(seeds,step)
    assert len(D)==72 and H==[7,14,21,18,12]
    for j in range(8):
        print(''.join(str(D[i,j]) for i in range(9)))
    return H


def triangle(a,b):
    h=a*((b+a-1)//a)
    n=h+b
    m=2*a*b
    # Proyectar cada celda al tiempo y la posición de la construcción.
    starts=[(u,v) for u in range(0,h+1,a) for v in range(m)
            if (v%a==0 if u==0 else v%b==0 if u==h else
                v%(2*b)<=h-u and (v%(2*b))%a==0)]
    def step(u,v):
        yield (u+1)%n,v
        yield (u+1)%n,(v-1)%m
    D,H=ages(starts,step)
    assert len(D)==n*m and len(H)<=b+a-1
    assert H[:a]==[H[0]*(j+1) for j in range(a)]
    assert H[2*a-1:b]==[a*(2*b+h+1+j) for j in range(2*a-1,b)]
    return H


def solve(b,S):
    w=[z3.Real('w%d'%i) for i in range(b+2)]
    def value(H):
        assert H[:3]==[H[0],2*H[0],3*H[0]] and len(H)<=b+2
        return sum(x*y for x,y in zip(w,H))
    solver=z3.SolverFor('QF_LRA')
    solver.add(w[1]==0,w[2]==0)
    solver.add(z3.Or([v!=0 for v in w]))
    solver.add(value([1,2]+[3]*(b-2)+[2,1])==0)
    solver.add(value([1,2,3,2,1])<=0,value(S)<=0)
    for k in range(2,b+1):
        solver.add(value(corner(3,k+1,k+1,k+2,k+3))<=0)
        solver.add(value(corner(3,k+1,k+2,k+3,k+3))<=0)
    if b>=4:
        solver.add(value(corner(4,b,b+2,b+3,b+3))<=0)
    if b>=5:
        solver.add(value(corner(5,b,b,b+2,b+3))<=0)
    if b>=6:
        solver.add(value(corner(6,b,b,b+3,b+3))<=0)
    if b>=7:
        solver.add(value(triangle(3,b))<=0)
    assert solver.check()==z3.unsat


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    print("Python",sys.version.split()[0],"Z3",z3.get_version_string())
    count=0
    for p,q,r in product(range(3,10),repeat=3):
        limit=max(p,q,r)
        for s in range(limit+1,p+q+r-limit):
            corner(p,q,r,s,p+q+r-s)
            count+=1
    print('Diagramas',count)
    S=seven()
    need=0
    for a in range(2,10):
        for b in range(2*a,39):
            triangle(a,b)
            need+=1
    print('Triángulos',need)
    for b in range(3,41):
        solve(b,S)
    print('Separación racional comprobada para b de 3 a 40.')


if __name__=='__main__':
    main()
