"""Relleno por componentes. El control compara todas las series con búsqueda directa."""
from collections import defaultdict
from functools import cache
from itertools import product
from random import Random


@cache
def layer(l):
    return frozenset((x, y, l-x-y) for x in range(l+1) for y in range(l-x+1))


def le(u, v):
    return all(x <= y for x, y in zip(u, v))


def add(v, i):
    return tuple(x+(j == i) for j, x in enumerate(v))


def down(top):
    return {u for t in top for u in product(*(range(x+1) for x in t))}


class Tree:
    def __init__(self, L, word, G):
        self.L = L
        self.G = G
        assert all(word.count(i) == L+1 for i in range(3))
        row = [[t for t, x in enumerate(word) if x == i] for i in range(3)]
        X = set().union(*(layer(l) for l in range(L+1)))
        self.s = {u: max(range(3), key=lambda i: row[i][u[i]]) for u in X}
        self.Y = X-{self.move(v) for v in X}
        self.Z = self.Y & layer(L)
        self.F = X-layer(L)-G
        self.P = {self.move(v) for v in G}
        self.I = {v: frozenset(t for t in self.Z if le(v, t)) for v in self.Y}
        self.b = tuple(word[:L].count(i) for i in range(3))
        self.arms = [sorted((t for t in self.Z if t[i] < self.b[i]),
                            key=lambda t: -t[i]) for i in range(3)]
        self.neighbors = defaultdict(set)
        for v, pair in self.I.items():
            if sum(v) == L-1:
                x, y = pair
                self.neighbors[x].add(y)
                self.neighbors[y].add(x)

    def move(self, v):
        return add(v, self.s[v])

    def connected(self, S):
        return sum(len(S & self.neighbors[x]) for x in S) == 2*(len(S)-1)

    def solve(self, strong, target=None):
        """Devuelve una selección por perfil, opcionalmente limitada al objetivo."""
        L, G, Y, I = self.L, self.G, self.Y, self.I
        limit = tuple(range(1, L+2)) if target is None else target
        zero = (0,)*(L+1)
        ban = {t for t in self.Z if any(le(self.move(v), t) for v in self.F)}
        needs, implications, special = [], [], []
        for v in self.F & (self.P | Y):
            cand = [add(v, i) for i in range(3) if i != self.s[v]]
            if strong:
                cand = [u for u in cand if self.s[u] == self.s[v]]
            if v in Y:
                if not cand:
                    ban.update(I[v])
                elif len(cand) == 1:
                    S = I[cand[0]]
                    z, = I[v]-S
                    implications.append((S, z))
            elif not self.P.intersection(cand):
                U = set().union(*(I[t] for t in cand if t in Y))
                if not U:
                    return {}
                if self.connected(U):
                    needs.append(U)
                else:
                    special.append(U)

        @cache
        def cost(S):
            if not S:
                return zero
            if any(U <= S for U in needs):
                return None
            if any(U <= S and z not in S for U, z in implications):
                return None
            r = [0]*(L+1)
            for v in Y-G:
                if I[v] <= S:
                    r[sum(v)] += 1
            return tuple(r) if le(r, limit) else None

        b, arms = self.b, self.arms
        fixed = [b]+[arm[0] for arm in arms if arm]
        assert all(U <= set(fixed) for U in special)
        results = {}
        for bits in product(range(2), repeat=len(fixed)):
            yes = {u for u, bit in zip(fixed, bits) if bit}
            if ban & yes or any(not yes.intersection(U) for U in special):
                continue
            no = ban | (set(fixed)-yes)
            opts = []
            for arm in arms:
                if b in yes:
                    opts.append([-1])
                elif not arm or arm[0] in yes:
                    opts.append([0])
                else:
                    opts.append(range(1, len(arm)+1))
            for ends in product(*opts):
                S = set() if b in yes else {b}
                pick = set(yes)
                for arm, h in zip(arms, ends):
                    if h >= 0:
                        S.update(arm[:h])
                        if h < len(arm):
                            pick.add(arm[h])
                if pick & no:
                    continue
                first = cost(frozenset(S))
                if first is None:
                    continue
                states = {first: pick}
                for arm, h in zip(arms, ends):
                    by = defaultdict(dict)
                    by[h] = states
                    for prev in range(h, len(arm)):
                        for nxt in range(prev+1, len(arm)+1):
                            if nxt < len(arm) and arm[nxt] in no:
                                continue
                            gap = frozenset(arm[prev+1:nxt])
                            if gap & yes:
                                continue
                            diff = cost(gap)
                            if diff is None:
                                continue
                            for counts, marks in by[prev].items():
                                new = tuple(map(int.__add__, counts, diff))
                                if le(new, limit):
                                    by[nxt][new] = marks | set(arm[nxt:nxt+1])
                    states = by[len(arm)]
                for counts, marks in states.items():
                    if marks and (target is None or counts == target):
                        results[counts] = marks
        return results

    def direct(self):
        weak, both = set(), set()
        Z = sorted(self.Z)
        for mask in range(1, 1 << len(Z)):
            V = {t for k, t in enumerate(Z) if mask >> k & 1}
            top = V | (self.P & layer(self.L))
            J = down(top)
            if J-self.Y != self.P:
                continue
            loss = tuple(len((self.Y-J) & layer(l)) for l in range(self.L+1))
            weak.add(loss)
            next_ideal = down({self.move(t) for t in top})
            if all(self.move(v) in next_ideal for v in J):
                both.add(loss)
        return weak, both


def check():
    rng = Random(329)
    for L in range(1, 10):
        total = [0]*4
        for _ in range(45):
            word = list(range(3))*(L+1)
            rng.shuffle(word)
            top = [v for v in sorted(layer(L-1)) if rng.randrange(4)]
            G = down(top or [max(layer(L-1))])
            T = Tree(L, word, G)
            for strong, profiles in enumerate(T.direct()):
                dp = T.solve(strong)
                assert set(dp) == profiles
                for goal, marks in dp.items():
                    J = down(marks | (T.P & layer(L)))
                    assert J-T.Y == T.P
                    assert goal == tuple(len((T.Y-J) & layer(l)) for l in range(L+1))
                    if strong:
                        nxt = down({T.move(t) for t in J & layer(L)})
                        assert all(T.move(v) in nxt for v in J)
                if profiles:
                    t = min(profiles)
                    assert t in T.solve(strong, t)
                total[strong] += bool(profiles)
                total[strong+2] += len(profiles)
        print('L =', L, 'instancias con éxito y perfiles, paso e inflado =', *total)


if __name__ == '__main__':
    check()
