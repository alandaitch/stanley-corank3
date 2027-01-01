"""Control independiente de DEFICIT con ideales explícitos y Tutte por rectas.

Codex (OpenAI). Ningún humano revisó el código.
"""
import argparse
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import signal
import sys

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "virtual-extension"))
from control_indep import check_ideal, original_lines


def geometry(rng, m, P, Q, b, second_b, high, mode):
    A, B = rng.choice([(1,2),(2,2),(3,2),(5,2),(2,3)])
    ordinary = list(range(3,m+3))
    left = set(combinations(ordinary,2))
    hosts = []

    def add(pairs, weight, p):
        used = {i for pair in pairs for i in pair}
        candidates = sorted(pair for pair in left if used.isdisjoint(pair))
        rng.shuffle(candidates)
        match = next((set(trial) for trial in combinations(candidates,p)
                      if len({i for pair in trial for i in pair}) == 2*p), None)
        if match is None:
            raise LookupError
        left.difference_update(match)
        hosts.append((weight, set(pairs) | match))
        return len(hosts)-1

    E = add([(0,3)],rng.randint(1,3),P)
    F = add([(2,4),(0,1)],rng.randint(1,3),Q)
    upper = [E]
    if high:
        upper.append(add([(0,5),(1,2)],rng.randint(1,3),P))
    kept = []
    for i,p in enumerate(ordinary):
        q = ordinary[(i+1)%m]
        exception = 2 if q == 3 or (high and q == 5) else 0
        kept.append(add([(1,p),(exception,q)],1,b if i==0 else second_b if i==1 else 0))

    while left:
        pool = sorted(left)
        rng.shuffle(pool)
        match, used = set(), set()
        target = rng.randint(1,m//2)
        for pair in pool:
            if used.isdisjoint(pair):
                used.update(pair)
                match.add(pair)
            if len(match) == target:
                break
        left.difference_update(match)
        weight = 1 if mode == "light" else B+rng.randrange(3) if mode == "heavy" else rng.randint(1,B+2)
        hosts.append((weight,match))

    occupied = set().union(*(edges for _,edges in hosts))
    for pair in set(combinations(range(3),2)) - occupied:
        eligible = [i for i,(_,edges) in enumerate(hosts)
                    if i not in upper+[F] and all(set(pair).isdisjoint(edge) for edge in edges)]
        if eligible and rng.randrange(2):
            hosts[rng.choice(eligible)][1].add(pair)
    if mode == "mixed":
        hosts.append((B+1,set()))
    return A,B,hosts,kept,(upper,[F])


def arrange(m, loads, marks, anchors, timeout):
    """Resuelve simultáneamente orden, incidencias de tabla y entrelazado."""
    ids = sorted(p for p in loads if loads[p] or p in marks)
    inert = sorted(set(loads)-set(ids))
    n = len(ids)
    slot = z3.IntVector("position",n)
    use = [z3.BoolVector(f"row_{i}",n) for i in range(m)]
    solver = z3.Solver()
    solver.set(timeout=timeout)
    solver.add(z3.Distinct(*slot),slot[0]==anchors[0],slot[-1]==anchors[1])

    def count(terms):
        return z3.Sum([z3.If(term,1,0) for term in terms])

    groups = {}
    for p in ids:
        if p not in anchors:
            groups.setdefault((loads[p],p in marks),[]).append(p)
    for i,symbol in enumerate(slot):
        solver.add(z3.Or(*(symbol==p for p in ids)))
        occurrences = count(row[i] for row in use)
        for p in ids:
            solver.add(z3.Implies(symbol==p,occurrences==loads[p]))
        for group in groups.values():
            for a,b in zip(group,group[1:]):
                solver.add(z3.Implies(symbol==b,z3.Or(*(earlier==a for earlier in slot[:i]))))
    for i,row in enumerate(use):
        solver.add(count(row)==m-1-i)
    prescribed = [z3.Or(*(symbol==p for p in marks)) for symbol in slot]
    for before,after in zip([prescribed]+use,use):
        for cut in range(1,n):
            delta = count(before[:cut])-count(after[:cut])
            solver.add(delta>=0,delta<=1)
    status = solver.check()
    if status != z3.sat:
        return str(status),None,None
    model = solver.model()
    order = [model.eval(x).as_long() for x in slot]
    table = [{p for p,flag in zip(order,row) if z3.is_true(model.eval(flag))} for row in use]
    return str(status),order[:1]+inert+order[1:],table


def setup(m, B, hosts, marks, left, right, moves):
    """Escoge los pools según cargas originales, en ambas orientaciones."""
    loads = {i:sum(p>=3 for p,q in edges) for i,(_,edges) in enumerate(hosts)}
    types = {i:sum(p<3<=q for p,q in edges) for i,(_,edges) in enumerate(hosts)}
    walls = left+right
    retained = set(loads)-set(walls)
    old = {p:loads[p] for p in retained}
    masses = {p:hosts[p][0] for p in retained}
    targets = [2*max(loads[p] for p in side) for side in (left,right)]
    anchors = marks[:2]
    free = comb(m,2)-sum(old.values())
    requests = [max(0,goal-old[h]) for goal,h in zip(targets,anchors)]
    caps = [max(0,goal//2-old[h]) for goal,h in zip(targets,anchors)]
    deficit = sum(requests)-free
    assert 0<deficit<=sum(caps)
    first = min(caps[0],max(int(deficit>=2 and caps[1]>0),deficit-caps[1]))
    shortages = [first,deficit-first]
    assert 0<=shortages[1]<=caps[1]
    reserves = [request-gap for request,gap in zip(requests,shortages)]
    pools, heavy = {},set()
    moves = sorted(moves,key=lambda side: shortages[side]==0)
    for rank,side in enumerate(moves):
        h = anchors[side]
        gap = shortages[side]
        pools[h] = []
        if gap:
            eligible = sorted(p for p in old if types[p]==0 and old[p]>0)
            choice = next((p for p in eligible if masses[p]>=B),None)
            trigger = gap+(rank==0)
            if choice is not None:
                pools[h] = [choice]
                heavy.add(h)
            else:
                for p in eligible:
                    pools[h].append(p)
                    if sum(old[x] for x in pools[h])>=trigger:
                        break
                assert sum(old[x] for x in pools[h])>=trigger
        donors = sum(old[p] for p in pools[h])
        attached = old[h]+donors
        for p in pools[h]:
            del old[p]
        actual = attached if h in heavy else max(attached,targets[side])
        spent = actual-attached
        assert 0<=spent<=reserves[side]
        free -= spent
        old[h] = actual
    for i in range(free):
        old[len(hosts)+i]=1
        masses[len(hosts)+i]=0
    assert sum(old.values())==comb(m,2)
    return old,masses,types,pools,heavy,shortages


def staircase(widths):
    left = 0
    remain = sum(widths)
    wall = set()
    for width in widths:
        remain -= width
        wall.update((x,y) for x in range(left,left+width) for y in range(remain))
        left += width
    return wall


def base_ideal(A, B, hosts, order, table, marks, lists, masses, types, pools, heavy):
    anchors = marks[:2]
    marks = set(marks)
    occupied_aa = [i for i,(_,edges) in enumerate(hosts) if any(q<3 for _,q in edges)]
    extra = [-3,-2,-1]
    left_pad = [] if lists[0][-1] not in occupied_aa else [extra.pop()]
    right_pad = [] if lists[1][-1] not in occupied_aa else [extra.pop()]
    dropped = sum(i not in order and all(i not in group for group in pools.values()) for i in occupied_aa)
    remaining = extra[:3-len(occupied_aa)+dropped-len(left_pad)-len(right_pad)]
    expanded = left_pad[:]
    for p in order:
        block = [p]+pools.get(p,[])
        expanded.extend(reversed(block) if p==anchors[1] else block)
    expanded += remaining+right_pad
    aa_positions = [p for p in expanded if p<0 or p in occupied_aa]
    assert len(aa_positions)==3
    aa_rows = dict(zip(aa_positions,(0,1,0)))
    profiles = []
    for s in range(3):
        widths = []
        for p in expanded:
            g = masses.get(p,0)+A*(aa_rows.get(p)==s)
            if p in marks:
                if s>=3-types[p]:
                    widths.append(g+B)
                else:
                    widths.extend((g,B) if p==anchors[1] else (B,g))
            else:
                widths.append(g)
        profiles.append(widths)

    for s,active in enumerate(table):
        widths = []
        for p in order:
            if p not in anchors:
                widths.append(masses[p]+B*(p in active))
                continue
            pool = [p]+pools.get(p,[])
            actual = [j for j in (pool[1:]+[p] if p in heavy else pool)
                      for _ in range(sum(u>=3 for u,v in hosts[j][1]))]
            if p in active:
                choice = actual[s] if s<len(actual) else None
                if p in heavy:
                    c = pool[1]
                    block = [masses[c]+B*(choice==c),masses[p]+B*(choice==p)]
                else:
                    block = [masses.get(choice,0)+B]+[masses[j] for j in pool if j!=choice]
            else:
                block = sorted((masses[j] for j in pool),reverse=True)
            widths.extend(reversed(block) if p==anchors[1] else block)
        profiles.append(widths)
    result, prev, start = set(),None,0
    for span,widths in zip([A]*3+[B]*len(table),profiles):
        wall = staircase(widths)
        assert prev is None or wall<=prev, ("losas",span,widths)
        result.update((x,y,z) for x,y in wall for z in range(start,start+span))
        prev,start = wall,start+span
    return result


def join_walls(ideal, A, B, m, hosts, lists):
    mass = sum(g for i,(g,_) in enumerate(hosts) if i not in set(lists[0]+lists[1]))
    for axis,chain in enumerate(lists):
        for p in reversed(chain):
            g,edges = hosts[p]
            p_bb = sum(u>=3 for u,v in edges)
            lead = [2*A,A+B] if any(v<3 for _,v in edges) else [A,A,A+B]
            wall = staircase(lead+[2*B]*p_bb+[B]*(m-1-2*p_bb)+[mass])
            assert all((z,y if axis==0 else x) in wall for x,y,z in ideal
                       if (x if axis==0 else y)==0), ("proyección",axis,p)
            if axis==0:
                ideal = {(x+g,y,z) for x,y,z in ideal} | {(x,y,z) for z,y in wall for x in range(g)}
            else:
                ideal = {(x,y+g,z) for x,y,z in ideal} | {(x,y,z) for z,x in wall for y in range(g)}
            mass += g
    return ideal


def tutte_h(m, A, B, hosts):
    weights = [A]*3+[B]*m+[g for g,_ in hosts]
    lookup = {pair:i for i,(_,edges) in enumerate(hosts) for pair in edges}
    assert len(lookup)==sum(len(edges) for _,edges in hosts)
    lines = original_lines(m+3,weights,lookup)
    membership = Counter(p for line in lines for p in line)
    masses = [sum(weights[p] for p in line) for line in lines]
    h = Counter()
    total = sum(weights)
    for s in range(3,total+1):
        n = comb(total,s)-sum(comb(g,s) for g in masses)
        n += sum((membership[i]-1)*comb(g,s) for i,g in enumerate(weights))
        for k in range(s-2):
            h[total-s+k] += n*(-1)**k*comb(s-3,k)
    return +h,total-3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--casos",type=int,default=36)
    parser.add_argument("--consulta-ms",type=int,default=2500)
    parser.add_argument("--tope",type=int,default=100)
    args = parser.parse_args()
    if min(args.tope,args.casos,args.consulta_ms)<=0:
        parser.error("se requieren límites positivos")
    signal.alarm(args.tope)
    rng = Random(20261207)
    stats = Counter()
    attempts = 0
    while attempts<5*args.casos and stats["intentados"]<args.casos:
        i = stats["intentados"]
        m = [3,5,6,7,8][i%5]
        P = (m-1)//2
        Q = P-1
        b = 0 if m==3 or i%2 else 1
        b2 = min(b,max(0,Q-1))
        high = m>=7 and i%3==1
        if high:
            b = b2 = 0
        mode = ("light","mixed","heavy")[(i//2)%3]
        attempts += 1
        try:
            A,B,hosts,marks,lists = geometry(rng,m,P,Q,b,b2,high,mode)
        except LookupError:
            continue
        moves = [i%2,1-i%2] if Q else [0,1]
        loads,masses,types,pools,heavy,D = setup(m,B,hosts,marks,*lists,moves)
        stats["intentados"]+=1
        state,order,table = arrange(m,loads,set(marks),marks[:2],args.consulta_ms)
        if state != "sat":
            if state == "unsat":
                raise ArithmeticError((m,P,Q,D,loads))
            stats[state]+=1
            print({"m":m,"déficits":D,"cargas":loads,"estado":state},flush=True)
            continue
        ideal = base_ideal(A,B,hosts,order,table,marks,lists,masses,types,pools,heavy)
        ideal = join_walls(ideal,A,B,m,hosts,lists)
        h,degree = tutte_h(m,A,B,hosts)
        assert check_ideal(ideal,degree)==h, ("h",m,P,Q,D)
        stats["ideales"]+=1
        stats["monomios"]+=len(ideal)
        stats["dos_déficits"]+=all(d>0 for d in D)
        stats["un_déficit"]+=sum(d>0 for d in D)==1
        stats["dos_donantes_pesados"]+=len(heavy)==2
        stats["algún_donante_pesado"]+=bool(heavy)
        stats["todos_donantes_livianos"]+=not heavy
        stats["A_mayor_B"]+=A>B
        stats["ambos_extremos_con_carga_real"]+=b>0 and b2>0
        stats["AA_en_ambas_paredes"]+=high
        stats[f"m={m}"]+=1
        print({"m":m,"A":A,"B":B,"déficits":D,"donantes_pesados":len(heavy),"monomios":len(ideal)},flush=True)
    print(dict(stats),flush=True)
    if stats["intentados"]!=args.casos or stats["ideales"]!=args.casos:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
