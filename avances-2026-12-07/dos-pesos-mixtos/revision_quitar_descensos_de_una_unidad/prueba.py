"""Verificación independiente de QDU1. Coordenadas positivas."""
from collections import Counter
from itertools import combinations
from random import Random

rng = Random(32026)
total_cells = total_moves = simultaneous = 0


def process(e, positions, parallel):
    # Posiciones numeradas de uno a e-1.
    original = tuple(sorted(positions))
    assert all(0 < i < e for i in original)
    pending = {i: j for j, i in enumerate(original)}
    plan = []
    while pending:
        if parallel:
            chosen = {i for i in pending if i-1 not in pending}
        else:
            chosen = {min(pending)}
        assert len({v for i in chosen for v in (i, i+1)}) == 2*len(chosen)
        updated = {}
        for i, label in pending.items():
            new = i - int(i in chosen)
            if new:
                assert new not in updated
                updated[new] = label
        plan.append(chosen)
        pending = updated
        if parallel:
            for pos, label in pending.items():
                assert pos <= original[label]+label-len(plan)
    assert sum(map(len, plan)) == sum(original)
    if plan:
        assert plan[-1] == {1}
        if parallel:
            assert len(plan) <= original[-1]+len(original)-1
    return plan


def geometry(e, b):
    sizes = []
    while sum(sizes) < e:
        sizes.append(rng.randint(1, min(4, e-sum(sizes))))
    ext = list(range(1, e+1))
    ray = [None]+[i for i, g in enumerate(sizes) for _ in range(g)]
    pairs = {(i,j) for i,j in combinations(ext, 2) if ray[i] != ray[j]}
    expected_steps = len(pairs)
    lines = []
    while pairs:
        unused = sorted(ext)
        groups = []
        no_center = rng.choice([False,True])
        for i, j in rng.sample(sorted(pairs), len(pairs)):
            if i not in unused or j not in unused:
                continue
            group = [i,j]
            for v in unused:
                if rng.randrange(3) == 0 and all(tuple(sorted((u,v))) in pairs for u in group):
                    group.append(v)
            for v in group:
                unused.remove(v)
            pairs.difference_update(combinations(sorted(group),2))
            groups.append(len(group))
            if no_center:
                break
        if no_center:
            lines.append((0,groups))
        else:
            lines.append((rng.randint(1,2*b+2),groups+[1]*len(unused)))
    rng.shuffle(lines)
    return sizes, expected_steps, lines


def test(e, b, parallel):
    global total_cells, total_moves, simultaneous
    rays, target_steps, lists = geometry(e, b)
    q = Counter()
    marks = set()
    tip = [0]*e
    D = 0
    increments = 0

    def account(u, groups):
        nonlocal D
        D += u
        for h in groups:
            weights = [b]*h + ([u] if u else [])
            for j in range(sum(weights)-1):
                q[j] += (len(weights)-1)*(j+1)-sum(max(0,j+1-d) for d in weights)

    def add(heights, skip):
        for i, h in enumerate(heights,1):
            if h:
                tip[i-1] += h
                if i not in skip:
                    marks.add((b*i,tip[i-1]))

    for _ in range(rng.randint(1,4)):
        u = rng.randint(1,2*b)
        account(u,[1]*e)
        add([u]*e,set())
    for u, groups in lists:
        assert min(tip)==max(tip)==D
        account(u,groups)
        v = sorted([i for h in groups for i in range(h)],reverse=True)
        v.extend([0]*(e-len(v)))
        add([u+b*i for i in v],set())
        pos = [i for i in range(1,e) if v[i-1]>v[i]]
        for step in process(e,pos,parallel):
            total_moves += 1
            simultaneous += int(len(step)>1)
            increments += len(step)
            c = rng.choice([b,b+1,2*b+3])
            account(c,[1]*e)
            add([c-b*(i in step) for i in range(1,e+1)],step)
            assert all(0<=x-y<=b for x,y in zip(tip,tip[1:]))
    assert min(tip)==max(tip)==D and increments==target_steps
    for i,v in enumerate([e-sum(rays[:r+1]) for r,g in enumerate(rays) for _ in range(g)],1):
        for _ in range(v):
            tip[i-1] += b
            marks.add((b*i,tip[i-1]))
    # Edades óptimas exactas, sin la asignación propuesta por QDU.
    actual = Counter()
    right = []
    for x in range(e*b,0,-1):
        top = tip[(x-1)//b]
        col = [10**10]*(top+2)
        for y in reversed(range(1,top+1)):
            if (x,y) in marks:
                col[y]=0
            else:
                col[y]=1+min(col[y+1],right[y] if y<len(right) else 10**10)
            actual[col[y]] += 1
        right = col
        total_cells += top
    assert actual==q


if __name__ == "__main__":
    cases = 0
    for e in range(1,15):
        for mask in range(1 << (e-1)):
            process(e,[i for i in range(1,e) if mask & (1<<(i-1))],True)
            cases += 1
    print("Listas de descensos simultáneos", cases)
    n = 0
    for e in range(1,11):
        for b in range(1,6):
            for mode in (True,False):
                for _ in range(4):
                    test(e,b,mode)
                    n += 1
    print("Tableros", n, "celdas", total_cells)
    print("Pasos de nivelación", total_moves, "múltiples", simultaneous)
