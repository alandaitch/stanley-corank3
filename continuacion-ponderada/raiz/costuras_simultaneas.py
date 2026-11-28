"""Busca caminos separados y verifica sus certificados ponderados sobre espacios genuinos."""
from collections import Counter
from itertools import accumulate, combinations
from pathlib import Path
from random import Random
import sys

from costuras_livianas import floors
from tablero_rayos import allocate
from una_clase_doble import affine, finish

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'local'))
from recta_y_centro import check_h


def find_paths(rows, goals, strong, limit, rng):
    """Prueba rutas completas de cada marca. Las marcas previas reservan partes enteras."""
    pos = [[i for i, h in enumerate(row) for _ in range(h)] for row in rows]
    ends = [set(list(accumulate(row))[:-1]) for row in rows]
    order = sorted(range(len(goals)), key=lambda i: (-strong[i], -len(goals[i])))
    used = [set() for _ in rows]
    found = [None] * len(goals)
    budget = limit

    def mark(m):
        if m == len(order):
            return True
        i = order[m]
        allowed = sorted(goals[i])
        ids = {size: j for j, size in enumerate(allowed)}
        counts = tuple(goals[i][size] for size in allowed)

        def visit(s, v, remaining, track):
            nonlocal budget
            budget -= 1
            if budget < 0:
                return False
            g = pos[s][v]
            size = rows[s][g]
            j = ids.get(size)
            if g in used[s] or j is None or remaining[j] == 0:
                return False
            rem = remaining[:j] + (remaining[j] - 1,) + remaining[j + 1:]
            used[s].add(g)
            track.append(v)
            if s + 1 == len(pos):
                found[i] = tuple(track)
                if mark(m + 1):
                    return True
            else:
                steps = [v, v - 1]
                if rng.randrange(2):
                    steps.reverse()
                for w in steps:
                    if not 0 <= w < len(pos[s + 1]):
                        continue
                    if strong[i] and v in ends[s + 1]:
                        if (v if w == v else v + 1) not in ends[s]:
                            continue
                    if visit(s + 1, w, rem, track):
                        return True
            track.pop()
            used[s].remove(g)
            return False

        starts = list(range(len(pos[0])))
        rng.shuffle(starts)
        return any(visit(0, v, counts, []) for v in starts if budget > 0)

    return found if mark(0) else None


def certificate(n, lines, base, marks, strong, rng):
    k = n - len(base)
    second = [len(line) for line in lines if line != base]
    needs = [sum(max(h-i-1, 0) for h in second) for i in range(1, max(second)-1)]
    outcome, _, _, chains = allocate([k]*len(base) + list(range(k-1, 0, -1)), needs)
    if outcome != 'ok':
        return
    goals = [Counter(j for line in lines if line != base and p in line
                     for j in range(1, len(line))) for p in marks]
    for _ in range(5):
        rows = floors(chains, n, k, rng)
        if rows is None:
            continue
        paths = find_paths(rows, goals, strong, 14000, rng)
        if paths:
            return rows, paths


def verify(n, lines, rows, paths, strong, marks, rng):
    b = rng.randrange(2, 5)
    weights = [b]*n
    for i, p in enumerate(marks):
        weights[p] = rng.randint(b+2, 11) if strong[i] else rng.randrange(1,b)
    boxes = []
    prior = []
    single = multiple = 0
    for s, row in enumerate(rows):
        breaks = list(accumulate(row))
        parts = [size*b for size in row]
        occupied = set()
        for p, path in zip(marks, paths):
            j = next(j for j, u in enumerate(breaks) if u > path[s])
            assert j not in occupied
            occupied.add(j)
            parts[j] += weights[p]-b
        cuts = list(accumulate(parts))[:-1]
        assert min(parts)>0
        if s:
            for v in cuts:
                witnesses = sum(v <= w <= v+b for w in prior)
                assert witnesses>=1
                if witnesses==1: single += 1
                else: multiple += 1
        prior=cuts
        boxes.extend((v, sum(parts)-v, (s+1)*b) for v in cuts)
    return check_h(boxes,n,[line for line in lines if len(line)>2],weights),single,multiple


def main():
    rng=Random(572913)
    result=Counter()
    for i in range(170):
        if i%4==0:
            q=rng.choice([3,5]);N=q*q;n=rng.randint(5, min(14,N))
            pts=rng.sample(range(N),n);index={v:j for j,v in enumerate(pts)}
            lines=[frozenset(index[v] for v in g if v in index) for g in affine(q)]
            lines=[g for g in lines if len(g)>1]
            if max(map(len,lines))==n:continue
        else:
            n=rng.randint(6,15);long=[];used=set()
            for _ in range(3*n):
                g=sorted(rng.sample(range(n),rng.randint(3,min(7,n-1))))
                edges=set(combinations(g,2))
                if not edges&used:used|=edges;long.append(g)
            lines=[frozenset(g) for g in finish(n,long)]
        counts=Counter(tuple(sorted((a,b))) for line in lines for a,b in combinations(line,2))
        assert len(counts)==n*(n-1)//2 and set(counts.values())=={1}
        base=max(lines,key=len)
        marks=rng.sample(sorted(base),min(2+i%2,len(base)))
        strong=[j<i%(len(marks)+1) for j in range(len(marks))]
        sol=certificate(n,lines,base,marks,strong,rng)
        result['ensayados']+=1
        if sol is None:result['sin_testigo_en_presupuesto']+=1;continue
        rows,paths=sol
        mon,one,two=verify(n,lines,rows,paths,strong,marks,rng)
        result['con_certificado']+=1;result['marcas_'+str(len(marks))]+=1
        result['mezcla_de_livianos_y_fuertes']+=0<sum(strong)<len(marks)
        result['monomios']+=mon;result['ventanas']+=one+two
    print(dict(result))


if __name__=='__main__':
    main()
