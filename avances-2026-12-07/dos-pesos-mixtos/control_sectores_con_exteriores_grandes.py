"""Ensayos de SEG por recurrencia en el tablero."""
from collections import Counter
from random import Random
from control_tapas_entre_grupos import lists, pairs, Board


stats = Counter()
rng = Random(301220266)


class Test(Board):
    def __init__(self, b, c):
        super().__init__(b)
        self.c = c
        self.h = sum(w>c for w in b)
        self.hi = b[self.h-1] if self.h else c+2

    def use(self, mark=True):
        self.layers += 1
        self.ordinary(rng.choice([self.c, self.c, self.hi]), mark)

    def bridge(self, goal):
        assert goal[0] == self.order[0] == 0
        b = self.b
        for i in goal[1:]:
            j = self.order.index(i)
            if j == self.e-1:
                continue
            levels = [0]
            base = self.top
            while self.top-base < b[i]:
                self.use(False)
                if self.top-base < b[i]:
                    levels.append(self.top-base)
            for z in levels:
                x = 0
                y = self.top-z
                for k in self.order[:j]:
                    x += b[k]
                    self.mark(x, y)
                x += z
                if z:
                    self.mark(x, y)
                for k in self.order[j+1:]:
                    x += b[k]
                    self.mark(x, y)
            self.mark(self.K, self.top)
            self.order.append(self.order.pop(j))
            stats["rotaciones"] += 1
        assert self.order == goal

    def prepare(self, d, gs, last):
        pos = sorted(set(self.order)-set(sum(gs, [])))
        groups = [g[:] for g in gs]+[[v] for v in pos]
        rng.shuffle(groups)
        sectors = [[] for _ in range(1 if last else max(self.h, 1))]
        for g in groups:
            assert pairs(g) <= self.left
            self.left -= pairs(g)
            self.line([self.b[i] for i in g]+([d] if d else []))
            rng.shuffle(g)
            heavy = [t for t in g if t < len(sectors)]
            assert len(heavy) <= 1
            sectors[heavy[0] if heavy else rng.randrange(len(sectors))].append(g)
        for i, sector in enumerate(sectors):
            sector.sort(key=lambda g: i not in g)
            sector[0].sort(key=lambda t: t != i)
        return sectors

    def build(self, d, sectors, last):
        b = self.b
        flat = [sum(sector, []) for sector in sectors]
        goal = sum(flat, [])
        self.bridge(goal)
        if not last:
            self.use()
        self.top += d
        x = 0
        H = {}
        left = []
        for sector in sectors:
            left.append(x)
            for j, g in enumerate(sector):
                for pos, i in enumerate(g):
                    x += b[i]
                    H[i] = sum(b[k] for k in g[pos+1:])
                    if d+H[i]:
                        self.mark(x, self.top+H[i])
                    for k in sum(sector[j+1:], []):
                        H[i] += b[k]
                        self.mark(x, self.top+H[i])
                        stats["tapas"] += 1
        if last:
            self.profile = [self.top+H[i] for i in goal for _ in range(b[i])]
            return
        stats["sectores"] += len(sectors)
        catalog = []
        for order in flat:
            moves = []
            for r in range(1, len(order)):
                for j in reversed(range(r)):
                    seq = order[:j+1]+[order[r]]+order[j+1:r]+order[r+1:]
                    moves.append((seq, seq[j], seq[j+1]))
            catalog.append(moves)
        for step in range(max(map(len, catalog))):
            self.use(False)
            for k, moves in enumerate(catalog):
                x = left[k]
                if step < len(moves):
                    seq, moving, pivot = moves[step]
                    assert H[moving] == H[pivot]+b[pivot]
                    H[moving] = H[pivot]
                else:
                    moving = None
                    seq = flat[k]
                for v in seq:
                    x += b[v]
                    if v != moving:
                        self.mark(x, self.top+H[v])
        assert not any(H.values())
        self.use()
        stats["listas previas"] += 1

    def run(self):
        L = lists(self.e)
        normal = []
        end = (0, [])
        for d, gs in L:
            if any(sum(i < self.h for i in g)>=2 for g in gs):
                if not end[1] and self.c != 7:
                    end = (d, gs)
            else:
                normal.append((d, gs))
        if end[1]:
            stats["excepcionales"] += 1
        plan = [(d, self.prepare(d,g,False), False) for d,g in normal]
        plan.append((end[0], self.prepare(*end,True),True))
        self.order = sum(sum(plan[0][1], []), [])
        for d in [1, 17]:
            self.ordinary(d)
        for args in plan:
            self.build(*args)
        P = self.e*(self.e-1)//2
        R = sum((w+self.c-1)//self.c for w in self.b[1:])
        assert self.layers <= P*(2+P+R)
        for i,j in self.left:
            self.line([self.b[i], self.b[j]])
        ages = [10**9]*(max(self.profile)+2)
        q = Counter()
        for x in reversed(range(1,self.K+1)):
            marks = set(self.marks[x])
            assert len(marks)==len(self.marks[x])
            assert all(0 < y <= self.profile[x-1] for y in marks)
            for y in reversed(range(1,self.profile[x-1]+1)):
                ages[y] = 0 if y in marks else 1+min(ages[y+1], ages[y])
                assert ages[y] < 10**9
                q[ages[y]] += 1
        for j,t in q.items():
            self.want[j] -= t
            self.want[j+1] += 2*t
            self.want[j+2] -= t
        assert not any(self.want.values())
        stats["tableros"] += 1
        stats["celdas"] += sum(self.profile)


if __name__ == "__main__":
    for e in range(3, 10):
        for h in range(2, min(5, e)+1):
            for c in (1, 2, 4, 7):
                b = sorted([rng.randint(1, c)+(c+2 if i<h else 0)
                            for i in range(e)], reverse=True)
                Test(b, c).run()
    print(dict(stats))
