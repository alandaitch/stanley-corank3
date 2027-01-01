"""Control de CUATRO por ideales explícitos. Codex (OpenAI)."""
import argparse
from collections import Counter
from itertools import combinations
from random import Random
import signal

import z3

from control_deficit import arrange, geometry, setup, staircase
from control_indep import check_ideal, hilbert, original_lines


def retain_maximum(hosts, marks, lists, P):
    donor = marks.pop()
    edges = hosts[donor][1]
    pair = next((u,v) for u,v in edges if u<3<=v)
    removed = set(lists[0]+lists[1])
    spare = {edge:j for j,(_,pairs) in enumerate(hosts) if j not in removed
             for edge in pairs if edge[0]>=3 and pair[1] not in edge}
    match = next((part for part in combinations(spare,P)
                  if len({p for edge in part for p in edge})==2*P),None)
    if match is None:
        raise LookupError
    for edge in match:
        hosts[spare[edge]][1].remove(edge)
    edges.difference_update({(u,v) for u,v in edges if u<3<=v})
    marks.insert(0,len(hosts))
    hosts.append((1,{pair,*match}))


def funding(m, B, hosts, marks, lists):
    removed=set(lists[0]+lists[1])
    mass={j:g for j,(g,_) in enumerate(hosts) if j not in removed}
    types={j:sum(u<3<=v for u,v in edges) for j,(_,edges) in enumerate(hosts)}
    charges={j:sum(u>=3 for u,v in edges) for j,(_,edges) in enumerate(hosts)}
    true={j:charges[j] for j in mass}
    free=m*(m-1)//2-sum(true.values())
    anchors=marks[:2]
    wanted=[max(charges[h],2*max(charges[j] for j in chain))
            for h,chain in zip(anchors,lists)]
    needed=sum(q-charges[h] for q,h in zip(wanted,anchors))
    if needed>free:
        return setup(m,B,hosts,marks,*lists,[0,1])
    for h,q in zip(anchors,wanted):
        true[h]=q
    for j in range(len(hosts),len(hosts)+free-needed):
        mass[j]=0
        true[j]=1
    return true,mass,types,{h:[] for h in anchors},set(),[0,0]


def aa_table(a, order, quotas, limit):
    rows = [z3.BoolVector(f"aa_{i}", len(order)) for i in range(a)]
    solver = z3.Solver()
    solver.set(timeout=limit)

    def count(bits):
        return z3.Sum([z3.If(bit, 1, 0) for bit in bits])

    for i, row in enumerate(rows):
        solver.add(count(row) == a - i - 1)
    for j, p in enumerate(order):
        solver.add(count(row[j] for row in rows) == quotas[p])
    for old, new in zip(rows, rows[1:]):
        for j in range(1, len(order)):
            delta = count(old[:j]) - count(new[:j])
            solver.add(0 <= delta, delta <= 1)
    state = solver.check()
    if state != z3.sat:
        raise ArithmeticError(f"tabla AA {state}")
    model = solver.model()
    return [{p for p, bit in zip(order, row) if z3.is_true(model.eval(bit))} for row in rows]


def deploy(rng, a, m, A, B, hosts, marks, lists, limit):
    loads, mass, types, pools, heavy, D = funding(m,B,hosts,marks,lists)
    anchors = marks[:2]
    state, order, ordinary = arrange(m, loads, set(marks), anchors, limit)
    if state != "sat":
        raise ArithmeticError(f"tabla BB {state}")

    original = [(g, {(u+(a-3)*(u>=3), v+(a-3)*(v>=3)) for u,v in edges})
                for g,edges in hosts]
    removed = set(lists[0]+lists[1])
    occupied = set().union(*(edges for _,edges in original))
    for pair in combinations(range(a),2):
        if pair in occupied or rng.randrange(3)==0:
            continue
        options = [j for j,(_,edges) in enumerate(original) if j not in removed and
                   all(set(pair).isdisjoint(edge) for edge in edges) and
                   (types.get(j)!=1 or not any(v<a for _,v in edges))]
        if options:
            original[rng.choice(options)][1].add(pair)
    quota = Counter({p:sum(v<a for _,v in original[p][1]) for p in mass if p<len(hosts)})
    ghost_count = a*(a-1)//2-sum(quota.values())
    ghosts = list(range(-1,-1-ghost_count,-1))
    quota.update(ghosts)
    left = [ghosts.pop()] if any(v<a for _,v in original[lists[0][-1]][1]) else []
    right = [ghosts.pop()] if any(v<a for _,v in original[lists[1][-1]][1]) else []
    expanded = left[:]
    for p in order:
        block = [p]+pools.get(p,[])
        expanded.extend(reversed(block) if p==anchors[1] else block)
    expanded[1:1] = ghosts
    expanded += right

    AA = aa_table(a,expanded,quota,limit)
    profiles = [[] for _ in range(a)]
    prefix = [0]*a
    nonsuffix = 0
    for p in expanded:
        t = types.get(p,0)
        empty = [i for i in range(a-1) if p not in AA[i]]
        fused = {a-1,*rng.sample(empty,t-1)} if t else set()
        nonsuffix += bool(t and fused != set(range(a-t,a)))
        B_first = bool(rng.randrange(2))
        for i in range(a):
            g = mass.get(p,0)+A*(p in AA[i])
            if p not in marks:
                profiles[i].append(g)
            elif i in fused:
                profiles[i].append(g+B)
            else:
                if i-1 in fused:
                    B_first = prefix[i-1] > prefix[i]
                profiles[i].extend((B,g) if B_first else (g,B))
        prefix = [s+int(p in row) for s,row in zip(prefix,AA)]

    for i,row in enumerate(ordinary):
        widths=[]
        for p in order:
            if p not in anchors:
                widths.append(mass[p]+B*(p in row))
                continue
            pool=[p]+pools[p]
            sequence=pool[1:]+[p] if p in heavy else pool
            used=[q for q in sequence for _ in range(sum(u>=3 for u,v in hosts[q][1]))]
            if p in row:
                q=used[i] if i<len(used) else None
                if p in heavy:
                    h=pool[1]
                    block=[mass[h]+B*(q==h),mass[p]+B*(q==p)]
                else:
                    block=[mass.get(q,0)+B]+[mass[j] for j in pool if j!=q]
            else:
                block=sorted((mass[j] for j in pool),reverse=True)
            widths.extend(reversed(block) if p==anchors[1] else block)
        profiles.append(widths)

    ideal=set()
    previous=None
    height=0
    for widths,span in zip(profiles,[A]*a+[B]*m):
        region=staircase(widths)
        assert previous is None or region<=previous
        ideal.update((x,y,z) for x,y in region for z in range(height,height+span))
        previous=region
        height+=span
    line_mass=sum(g for i,(g,_) in enumerate(hosts) if i not in removed)
    for axis,chain in enumerate(lists):
        for p in reversed(chain):
            weight,edges=original[p]
            BB=sum(u>=a for u,v in edges)
            lead=[2*A]+[A]*(a-3) if any(v<a for _,v in edges) else [A]*(a-1)
            area=staircase(lead+[A+B]+[2*B]*BB+[B]*(m-1-2*BB)+[line_mass])
            if axis==0:
                assert all((z,y) in area for x,y,z in ideal if x==0)
                ideal={(x+weight,y,z) for x,y,z in ideal}|{(x,y,z) for z,y in area for x in range(weight)}
            else:
                assert all((z,x) in area for x,y,z in ideal if y==0)
                ideal={(x,y+weight,z) for x,y,z in ideal}|{(x,y,z) for z,x in area for y in range(weight)}
            line_mass+=weight
    return ideal, original, D, nonsuffix, bool(left and right)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--casos",type=int,default=36)
    cli.add_argument("--consulta-ms",type=int,default=3500)
    cli.add_argument("--tope",type=int,default=100)
    args=cli.parse_args()
    if min(args.casos,args.consulta_ms,args.tope)<=0:
        cli.error("se requieren límites positivos")
    signal.alarm(args.tope)
    rng=Random(71242)
    totals=Counter()
    for i in range(args.casos):
        a,m=4+i%3,5+(i//3)%4
        P=(m-1)//2
        top=m>=7 and i%5 in (0,1)
        for _ in range(30):
            try:
                _,B,hosts,marks,lists=geometry(rng,m,P,P-1,0,0,top,("light","mixed","heavy")[i%3])
                if i%2:
                    retain_maximum(hosts,marks,lists,P)
                break
            except LookupError:
                continue
        else:
            raise ArithmeticError("no se completó el emparejamiento")
        A=B+rng.randrange(4)
        ideal, original, D, nonsuffix, both=deploy(rng,a,m,A,B,hosts,marks,lists,args.consulta_ms)
        n=a+m
        weights=[A]*a+[B]*m+[g for g,_ in original]
        incidence={pair:p for p,(_,edges) in enumerate(original) for pair in edges}
        expected,method=hilbert(n,weights,original_lines(n,weights,incidence))
        assert check_ideal(ideal,sum(weights)-3)==expected
        totals["ideales"]+=1
        totals["monomios"]+=len(ideal)
        totals["dos déficits"]+=all(D)
        totals["sin déficit"]+=not any(D)
        totals["máximo retenido en tipo 1"]+=bool(i%2)
        totals["dos AA de borde"]+=both
        totals["marcas sin sufijo"]+=nonsuffix
        totals[f"a={a}"]+=1
        totals[method]+=1
    print(dict(totals),flush=True)


if __name__=="__main__":
    main()
