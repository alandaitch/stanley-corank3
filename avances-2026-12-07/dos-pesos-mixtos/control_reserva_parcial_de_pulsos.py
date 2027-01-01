"""Control por edades de todas las zonas de RPP1."""
import control_pulsos_en_la_tira as pet
from collections import Counter

counts = Counter()


def pulse(s, width, j, sign):
    for t in range(2*s):
        marks = [t in (0,s)]*width
        marks[j] = t in (s-1,s)
        for i in range(1,j+1):
            if sign>0:
                marks[j-i] = t in (2*s-i,2*s-1)
            else:
                marks[j-i] = t in (s-1-i,s) or (i==1 and t==s-1)
        yield marks


def ordinary(width, h):
    for t in range(h):
        yield [not t]*width


def row(weights, t):
    return [t==0 and i==w-1 for w in weights for i in range(w)]


def control(c, active, passive):
    weights = active+passive
    b = max(weights)
    a = max(c,b)-1
    W,P,K = sum(active),sum(passive),sum(weights)
    V,m = W-c,W//c
    assert active[0]==1 and W==m*c and m>=2
    assert b<=c+1 or V>=b
    board, q, exceptional, free = pet.setup(weights)
    for u, groups in exceptional:
        board.islands([sum(weights[i] for i in g) for g in groups], u)
    for group in free:
        board.islands([sum(weights[i] for i in group)], 0)

    def gamma(j):
        return (len(exceptional)*sum(max(0, w-j-1) for w in weights)
                + sum(max(0, weights[i]-j-1) for g in free for i in g))

    def ceiling(x):
        return ((x+W-1)//W)*W

    high = [j for j in range(c,b-1) for _ in range(P+2*K+gamma(j))]
    M = ceiling(1+2*len(high)) if high else 0
    beta,T = V*M,M*(b*c+c*(c-1)//2)
    extra = K*(len(exceptional)+len(free))+3*a
    lam = max(beta,ceiling((extra+c-1)//c))
    f = lam*c-extra
    Z = K*lam+beta*(c-1)//2
    assert f>=0 and Z%W==0
    plus,minus = [],[]
    for j in range(c-1,0,-1):
        diff = Z-beta*(c-1-j)-gamma(j)-(P+2*K)*(j<a)
        (plus if diff>0 else minus).extend([j]*abs(diff))
    H = 2*(1+len(plus)+len(minus))
    R = ceiling(beta+lam+Z+H*W+T)
    pet.add_simple(q,weights,c,R)
    for _ in range(f):
        board.regular(1)
    for t in range(a):
        board.step([True]*W+[not t]*P)

    def lower():
        for j in plus:
            yield from pulse(c,W,j,1)
        yield from ordinary(W,c)
        for j in minus:
            yield from pulse(c,W,j,-1)
        yield from ordinary(W,c)

    for t,marks in enumerate(lower()):
        board.step(marks+row(passive,t%c))
    assert t+1==H*c
    board.regular(a)

    def higher():
        for _ in range(M-2*len(high)):
            yield from ordinary(V,b)
        for j in high:
            yield from pulse(b,V,j,-1)
        for h in range(b+1,b+c):
            for _ in range(M):
                yield from ordinary(V,h)

    n = 0
    for t,marks in enumerate(higher()):
        board.step(row(passive,t%c)+row([c],0)+marks)
        n += 1
    assert n==T and T%c==0
    remaining = [R]*len(active)+[lam]*len(passive)
    remaining[0] -= Z+H*W+T
    remaining[weights.index(b)] -= beta
    J = 0
    for w,z in zip(weights,remaining):
        assert z>=0 and z%m==0
        for _ in range(z//m):
            for t in range(w):
                board.step(row(passive,J%c)+row([c]*m,t))
                J += 1
    assert H*c+T+J==(R-lam)*c
    board.regular(a)
    for h in (1,30):
        pet.add_simple(q,weights,h)
        board.rectangles(weights,h)
    assert q==board.q
    counts.update(tableros=1,altos=len(high),bajos=len(plus)+len(minus),
                  sin_divisibilidad=int(K%c!=0))


if __name__ == "__main__":
    for args in [(2,[1,3],[1]),(2,[1,2,1],[3,2]),(3,[1,2,3],[2,2]),
                 (4,[1,3,2,2],[5]),(3,[1,4,1],[2,3]),(2,[1,4,1],[1]),
                 (2,[1,3,2],[4]),(2,[1,2,3],[4,1])]:
        control(*args)
    print(dict(counts))
    print("Celdas",pet.cells)
