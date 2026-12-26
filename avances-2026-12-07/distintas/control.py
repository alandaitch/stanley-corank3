"""Comprueba las pilas virtuales y el vector h por las incidencias originales.

Codex (OpenAI). Ningún humano revisó el código.
"""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import signal
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root / "revision-gp"))
sys.path.insert(0,str(root / "virtual-extension"))
sys.path.insert(0,str(root / "virtual-tres"))
from control_indep import check_ideal, hilbert, original_lines
from control_livianos import build_ideal, unicolor
from control_deficit import arrange


def geometry(rng, m, mode, B):
    """Cada anfitrión original es un emparejamiento, incluidos los de pared."""
    hosts = []

    def vacant(weight):
        hosts.append((weight,set()))
        return len(hosts)-1

    for p in range(m):
        vacant(rng.randint(1,2*B) if mode=="peel" else (1 if mode!="heavy" else rng.randint(1,3*B)))
    if mode=="double":
        for i in range(m):
            hosts[i] = (B+int(i==0),{(0,3+i)})
        for p in (1,2):
            for i in range(m-p):
                place = vacant(B+int(i==0))
                hosts[place][1].add((p,3+i))
    elif mode in ("peel","compact"):
        for i in range(m):
            hosts[i][1].add((0,3+i))
        for i in range(m-1):
            p = vacant(1)
            hosts[p][1].update(((1,3+i),(2,3+(i+1)%m)))
        # Asegura una pareja BB en dos puntos de la familia X, sin repetirla.
        for i in (0,1):
            pair = tuple(sorted((3+(i+1)%m,3+(i+2)%m)))
            hosts[i][1].add(pair)
    else:
        shift = rng.sample(range(m),min(3,m))
        for pivot,s in enumerate(shift):
            for i in range(m):
                if rng.random()<0.69:
                    hosts[(i+s)%m][1].add((pivot,3+i))

    def add_pair(pair):
        good = [i for i,(_,edges) in enumerate(hosts)
                if all(set(pair).isdisjoint(edge) for edge in edges)]
        if rng.randrange(7)==0:
            return
        if good and rng.randrange(4):
            pos = rng.choice(good)
        else:
            pos = vacant(1 if mode=="compact" else rng.randint(1,2*B))
        hosts[pos][1].add(pair)

    for pair in combinations(range(3),2):
        if mode=="double" and pair in ((0,2),(1,2)):
            continue
        if mode!="peel" or pair!=(1,2):
            add_pair(pair)
    initial = set().union(*(e for _,e in hosts))
    for pair in combinations(range(3,m+3),2):
        if pair not in initial:
            add_pair(pair)
    if len(hosts)==1:
        vacant(1)
    return hosts


def compact(hosts):
    replacement = [(g,{pair for pair in edges if pair[0]>=3}) for g,edges in hosts]
    for weight in sorted({g for g,_ in hosts}):
        ids = [i for i,(g,_) in enumerate(hosts) if g==weight]
        aa = [pair for i in ids for pair in hosts[i][1] if pair[1]<3]
        mix = [[pair for i in ids for pair in hosts[i][1] if pair[0]==p and pair[1]>=3]
               for p in range(3)]
        n = len(ids)
        for r in range(n+1):
            inside = max(0,len(aa)-(n-r))
            choice = next((s for s in combinations(aa,inside)
                           if all(len(mix[p])<=r-sum(p in pair for pair in s) for p in range(3))),None)
            if choice is not None:
                break
        forbidden = dict(zip(ids,choice))
        for i,pair in list(forbidden.items())+list(zip(ids[r:],set(aa)-set(choice))):
            replacement[i][1].add(pair)
        for p,edges in enumerate(mix):
            suitable = [i for i in ids[:r] if p not in forbidden.get(i,())]
            for i,pair in zip(suitable,edges):
                replacement[i][1].add(pair)
    return replacement


def anchored_base(rng, m, B, weights, hosts, mode, timeout):
    true_loads = {i:sum(p>=3 for p,q in edges) for i,(_,edges) in enumerate(hosts)}
    walls = [[],[]]
    forced = None
    anchors = []
    if mode in ("peel","double"):
        for family in range(1 if mode=="peel" else 2):
            eligible = [i for i,(_,edges) in enumerate(hosts)
                        if {p for p,q in edges if p<3<=q}=={family}]
            anchor = max(eligible,key=true_loads.get)
            assert mode=="peel" or hosts[anchor][0]>=B
            anchors.append(anchor)
            walls[family] = sorted(set(eligible)-{anchor},key=true_loads.get)
            assert len(walls[family])>0
        forced = (1,2)
    h = anchors[0] if anchors else None
    kept = set(range(len(hosts)))-set(walls[0]+walls[1])
    masses = {i:hosts[i][0] for i in kept}
    loads = {i:true_loads[i] for i in kept}
    mixed = {i:{p for p,q in hosts[i][1] if p<3<=q} for i in kept}
    marks = {i for i in kept if mixed[i]}
    assert len(marks)<=m
    free = m*(m-1)//2-sum(loads.values())
    borrowed = 0
    if h is not None and masses[h]<B:
        P = max(true_loads[p] for p in walls[0])
        target = max(loads[h],2*P)
        borrowed = target-loads[h]
        loads[h] = target
        free -= borrowed
    assert free>=0

    next_id = len(hosts)
    for i in range(free):
        loads[next_id+i] = 1
        masses[next_id+i] = 0
    next_id += free
    for i in range(m-len(marks)):
        marks.add(next_id)
        loads[next_id] = 0
        masses[next_id] = 0
        next_id += 1
    if mode=="double":
        state,order,ordinary = arrange(m,loads,marks,anchors,timeout)
        if state!="sat":
            raise RuntimeError(f"tabla ordinaria {state}")
    else:
        order, ordinary = unicolor(m,list(loads),Counter(loads),marks,h,h is not None,timeout)

    aa = {pair:i for i in kept for pair in hosts[i][1] if pair[1]<3}
    for pair in combinations(range(3),2):
        if pair not in aa and pair!=forced:
            aa[pair] = next_id
            masses[next_id] = 0
            order.insert(rng.randint(int(h is not None),len(order)-int(mode=="double")),next_id)
            next_id += 1
    if forced is not None:
        a,b = sorted(order.index(i) for i in aa.values())
        order.insert(rng.randint(a+1,b),next_id)
        masses[next_id] = 0
        aa[forced] = next_id
    positions = sorted(aa,key=lambda pair:order.index(aa[pair]))
    y,z = sorted(positions[1],key=lambda p:weights[p],reverse=True)
    x = next(p for p in range(3) if p not in (y,z))
    pivots = [x,y,z]
    assert h is None or x==0
    tickets = [{},{},{}]
    for pair,place in aa.items():
        i,j = sorted(pivots.index(p) for p in pair)
        tickets[i][place]=weights[pivots[j]]

    profiles = [[],[],[]]
    running = [0,0]
    for p in order:
        extras = [row.get(p,0) for row in tickets]
        bases = [masses[p]+extra for extra in extras]
        diff = [extras[i]-extras[i+1] for i in range(2)]
        merged = [pivot in mixed.get(p,set()) for pivot in pivots]
        if p in marks:
            first = True
            for i in range(3):
                if merged[i]:
                    profiles[i].append(bases[i]+B)
                    continue
                if i and merged[i-1]:
                    d = running[i-1]
                    e = d+diff[i-1]
                    delta = weights[pivots[i]]
                    tests = {True:(d-B,e+bases[i]),False:(d-bases[i],e+B)}
                    feasible = [direction for direction in tests
                                if any(0<=value<=delta for value in tests[direction])]
                    if not feasible:
                        raise ArithmeticError(("sin corte de borde",p,bases,mixed.get(p),pivots))
                    first = feasible[0] if p!=h else masses[p]<B
                    assert first in feasible
                profiles[i].extend((B,bases[i]) if first else (bases[i],B))
        else:
            for i in range(3):
                profiles[i].append(bases[i])
        running = [d+e for d,e in zip(running,diff)]

    for i,row in enumerate(ordinary):
        current = []
        for p in order:
            if p==h and p in row and i<borrowed:
                current.extend((B,masses[p]))
            else:
                current.append(masses[p]+B*(p in row))
        profiles.append(current)
    ideal = build_ideal(profiles,[weights[p] for p in pivots]+[B]*m)
    mass = sum(hosts[i][0] for i in kept)
    for axis,wall in enumerate(walls):
        for i in reversed(wall):
            weight,_ = hosts[i]
            p = true_loads[i]
            lead = [weights[pivot]+B*(pivot==axis) for pivot in pivots]
            widths = lead+[2*B]*p+[B]*(m-1-2*p)+[mass]
            side = set()
            offset,remain = 0,sum(widths)
            for width in widths:
                remain-=width
                side.update((v,k) for k in range(offset,offset+width) for v in range(remain))
                offset+=width
            if axis==0:
                assert all((v,k) in side for u,v,k in ideal if u==0)
                ideal = {(u+weight,v,k) for u,v,k in ideal} | {(u,v,k) for v,k in side for u in range(weight)}
            else:
                assert all((u,k) in side for u,v,k in ideal if v==0)
                ideal = {(u,v+weight,k) for u,v,k in ideal} | {(u,v,k) for u,k in side for v in range(weight)}
            mass += weight
    return ideal,positions[0],tuple(pivots),sum(map(len,walls)),borrowed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--casos",type=int,default=64)
    parser.add_argument("--consulta-ms",type=int,default=2500)
    parser.add_argument("--tope",type=int,default=90)
    args = parser.parse_args()
    if min(args.casos,args.consulta_ms,args.tope)<=0:
        parser.error("los límites deben ser positivos")
    signal.alarm(args.tope)
    rng = Random(271207)
    totals = Counter()
    for i in range(args.casos):
        modes = ("heavy","light","peel","compact","double")
        mode = modes[i%len(modes)]
        m = rng.randint(1,6) if mode in ("heavy","light") else rng.randint(3,6)
        if mode=="light":
            B,weights = (5,[2,3,4]) if i%8==1 else (3,[1,6,8])
        else:
            B = rng.randint(1,4)
            weights = [B,B+1,B+3]
        rng.shuffle(weights)
        if mode=="peel" and (i//len(modes))%2==0:
            B,weights = max(2,B),[1,B+2,B+4]
        initial = geometry(rng,m,mode,B)
        hosts = compact(initial) if mode=="compact" else initial
        try:
            ideal,aa_first,pivots,wall,borrowed = anchored_base(rng,m,B,weights,hosts,mode,args.consulta_ms)
        except RuntimeError as err:
            if str(err)!="tabla ordinaria unknown":
                raise
            totals["unknown"]+=1
            continue
        n = 3+m
        full_weights = weights+[B]*m+[g for g,_ in initial]
        incidence = {pair:i for i,(_,edges) in enumerate(initial) for pair in edges}
        h,method = hilbert(n,full_weights,original_lines(n,full_weights,incidence))
        assert check_ideal(ideal,sum(full_weights)-3)==h, ("h",mode,m,weights)
        totals[mode]+=1
        totals[method]+=1
        totals["monomios"]+=len(ideal)
        totals["XY_primera"]+=pivots[1] in aa_first
        totals["paredes"]+=wall
        totals["aperturas"]+=borrowed
        totals["m≤2"]+=m<=2
    print(dict(totals),flush=True)
    if sum(totals[t] for t in modes)!=args.casos:
        raise SystemExit(1)


if __name__=="__main__":
    main()
