"""Semillas proyectivas ternarias, con rectas opcionalmente relajadas a pares."""
from collections import Counter
from itertools import combinations,product
from random import Random
from rev_fano_aislado import box_h,h_truth,proper,extend


def run(r,stats,trial,nuevo):
    ws={i:1 for i in range(12)};ws[12]=a=r.randrange(2,6);p=12
    ls=[{p,3*j,3*j+1,3*j+2} for j in range(4)]
    blocks=[{3*j+(t+j*v)%3 for j in range(3)}|{9+v} for t,v in product(range(3),repeat=2)]
    r.shuffle(blocks);remain=r.randrange(3,10);ls+=blocks[:remain]
    free=set(combinations(range(13),2))-set(edge for L in ls for edge in combinations(sorted(L),2))
    # El tablero base tiene nueve intervalos de largo dos, y nueve de largo tres.
    # Dejamos exactamente 'remain' ejemplares de cada tamaño y el resto queda marcado.
    marks={}
    for x,y,w,h,parts in [(0,0,3,9,[3]),(3,0,3,6,[1,2]),(6,0,3,3,[1,2])]:
        edge=x
        for length in parts:
            for yy in range(h):
                prior=(3 if x==3 else 0) if length==2 else 0
                keep=length==1 or yy+prior>=9-remain
                for u in range(length):marks[edge+u,yy]=keep and u==length-1 or not keep
            edge+=length
    boxes=[(x+1, a+10-x-y, y+1) for (x,y),m in marks.items() if m]
    assert box_h(boxes,12+a)==h_truth(ls+[set(pair) for pair in free],ws)
    # Seleccionamos dos rayos, dos líneas exteriores, un nuevo rayo y dos nuevos bloques sin fondos.
    Npart=[set(l) for l in r.sample(blocks[:remain],2)];Ppart=[set(l) for l in r.sample(ls[:4],2)]
    design=Npart+Ppart+[{p},set(),set()]
    r.shuffle(design);design.sort(key=lambda l:-sum(ws[u] if nuevo else int(u!=p) for u in l))
    # Alternamos N/P también al nivel cero.
    if not nuevo and trial%2:design[4:]=[set(),{p},set()]
    completed=[];left=[];right=[];nextid=13;N=12+a;old=[];prev=None
    for idx,D in enumerate(design):
        group=[]
        for j in range(r.randint(1,3)):
            q=nextid;nextid+=1;weight=r.randint(a,a+3);ws[q]=weight
            remaining=list(set(range(12))-D);r.shuffle(remaining);others=[]
            while remaining:
                v=remaining.pop();opts=[u for u in remaining if tuple(sorted((u,v))) in free]
                if opts and r.randrange(3)!=0:
                    u=r.choice(opts);remaining.remove(u);free.remove(tuple(sorted((u,v))))
                    others.append({v,u});completed.append({q,u,v})
                else:others.append({v})
            groups=[{v} for v in left]+([D|set(group)] if D or group else [])+others
            if p not in D:groups.append({p})
            groups.extend({v} for v in right)
            cuts=proper([sum(ws[u] for u in l) for l in groups]);assert all(any(c<=d<=c+prev for d in cuts) for c in old)
            stats['ventanas']+=len(old)
            boxes=extend(boxes,[sum(ws[u] for u in l) for l in groups],weight,N);N+=weight;old=cuts;prev=weight;group.append(q)
        completed.append(D|set(group))
        if not nuevo and idx+1<len(design) and p not in D and p in design[idx+1]:
            left+=group[:-1];right=[group[-1]]+right;stats['N_a_P']+=1
        else:left+=group
    lines=[l for l in ls if l not in design]+[l for l in completed if len(l)>=3]
    avail=set(combinations(sorted(ws),2))
    for l in lines:
        ed=set(combinations(sorted(l),2));assert ed<=avail;avail-=ed
    lines += [set(pair) for pair in avail]
    hh=box_h(boxes,N);assert hh==h_truth(lines,ws)
    stats['casos']+=1;stats['orden_por_masa']+=int(nuevo);stats['monomios']+=sum(hh)

def main():
    r=Random(4731);stats=Counter()
    for t in range(45):
        for nuevo in (False,True):run(r,stats,t,nuevo)
    print(dict(stats))
if __name__=='__main__':main()
