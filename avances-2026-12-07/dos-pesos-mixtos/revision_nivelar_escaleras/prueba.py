"""Lectura independiente de NDE1. Balances por T y por edades."""
from random import Random
from collections import Counter
from itertools import product, combinations

rng = Random(301226)
steps = cells = wide = 0


def T(weights):
    q = Counter()
    for j in range(sum(weights)-1):
        q[j] = (len(weights)-1)*(j+1) - sum(max(0,j+1-k) for k in weights)
    return q


class Tape:
    def __init__(self, b, full):
        self.W = sum(b)
        self.top = [0]*self.W
        self.tag = [0]*self.W
        self.marks = set()
        self.q = Counter()
        self.b = b
        self.full = full
        self.D = 0

    def layer(self, blocks):
        global steps
        right = 0
        steps += 1
        for width, increment in blocks:
            left = right
            right += width
            top = self.top[right-1]+increment
            if top > self.top[right-1] and self.full:
                self.marks.add((right,top))
            for x in range(left,right):
                assert self.top[x] <= top
                assert self.tag[x] <= top+right
                if x:
                    assert self.top[x-1] >= top
                    assert self.tag[x-1] <= top+right
                self.top[x] = top
                self.tag[x] = top+right
        assert right==self.W

    def simple(self, h):
        self.D += h
        if self.full:
            for x in self.b:
                self.q.update(T([x,h]))

    def common(self, order, h):
        self.simple(h)
        self.layer([(x,h) for x in order])

    def section(self, F, groups, d):
        global wide
        rest = [x for g in groups for x in g]
        order = F+rest
        bmax = max(self.b)
        assert sorted(self.b)==sorted(order)
        self.common(order,bmax)
        self.D += d
        if self.full:
            self.q.update(T(F+([d] if d else [])))
            if d:
                for g in groups:
                    self.q.update(T([d,sum(g)]))
        new = [(w,d+sum(F[i+1:])) for i,w in enumerate(F)]
        new += [(sum(g),d) for g in groups]
        self.layer(new)
        for r in range(1,len(F)):
            perm = list(F)
            for j in reversed(range(r)):
                h = bmax
                if (r,j)==(1,0):
                    h = max([h]+[sum(g)-max(g) for g in groups])
                    wide += int(h>bmax)
                tail = perm[j+2:]+rest
                blocks = perm[:j] + [perm[j]+perm[j+1]] + tail
                self.simple(h)
                self.layer([(w,h) for w in blocks])
                perm[j],perm[j+1] = perm[j+1],perm[j]
        self.common(order,bmax)
        assert set(self.top)=={self.D}

    def close(self, order):
        global cells
        for j in reversed(range(1,len(order))):
            self.layer([(x,order[j] if i<j else 0) for i,x in enumerate(order)])
        assert self.top == [self.D+sum(order[i+1:]) for i,x in enumerate(order) for _ in range(x)]
        actual = Counter()
        right = []
        for x in reversed(range(self.W)):
            column = [10**8]*(self.top[x]+1)
            age = 10**8
            for y in reversed(range(1,self.top[x]+1)):
                if (x+1,y) in self.marks:
                    age = 0
                else:
                    age = 1+min(age,right[y] if y<len(right) else 10**8)
                actual[age] += 1
                column[y] = age
                cells += 1
            right = column
        assert actual == self.q


def full_case(e):
    b = [rng.randint(1,7) for _ in range(e)]
    board = Tape(b,True)
    board.common(b,1)
    board.common(b,2)
    free = set(combinations(range(e),2))
    todo = []
    if e>=5:
        d = rng.randrange(1,12)
        g = [0,1]
        rest = list(range(2,e))
        free.difference_update(combinations(g,2))
        free.difference_update(combinations(rest,2))
        todo.append((b[:2],[sorted(b[2:],reverse=True)],d))
        if len(rest)>2:
            todo.append((b[2:],[[w] for w in b[:2]],0))
        else:
            board.q.update(T(b[2:]))
    elif rng.randrange(2):
        todo.append((b,[],0))
        free.clear()
    for i,j in sorted(free):
        if rng.randrange(2):
            todo.append(([b[i],b[j]],[[b[k]] for k in range(e) if k not in (i,j)],rng.randrange(1,5)))
        else:
            board.q.update(T([b[i],b[j]]))
    rng.shuffle(todo)
    order = b
    for line, other, u in todo:
        board.section(line,other,u)
        order = line+[w for g in other for w in g]
    board.close(order)


if __name__=="__main__":
    n = 0
    for size in range(2,7):
        for word in product(range(1,5),repeat=size):
            Tape(list(word),False).section(list(word),[],0)
            n += 1
    print("Listas completas de anchos", n)
    for _ in range(14):
        for e in range(2,10):
            full_case(e)
    print("Tableros completos",14*8,"celdas",cells)
    print("Capas de todas las pruebas",steps,"con reserva superior al peso máximo",wide)
