"""Enumera espacios auténticos y sus posibles contracciones desde puntos en una recta."""
from collections import Counter, defaultdict
from functools import cache
from itertools import accumulate, combinations, permutations, product
from math import comb

def elements(mask):
    return tuple(i for i in range(mask.bit_length()) if mask>>i&1)

def all_lines(n,long):
    pts=range(n)
    return tuple(long)+tuple((1<<i)|(1<<j) for i,j in combinations(pts,2)
                if not any((l>>i&1) and (l>>j&1) for l in long))

@cache
def canonical(n,long):
    if not long:return ()
    groups=defaultdict(list)
    for i in range(n):groups[tuple(sorted(l.bit_count() for l in long if l>>i&1))].append(i)
    best=None
    for blocks in product(*(permutations(v) for _,v in sorted(groups.items()))):
        perm=sum(blocks,());bit={u:1<<j for j,u in enumerate(perm)}
        key=tuple(sorted(sum(bit[i] for i in elements(l)) for l in long))
        if best is None or key<best:best=key
    return best

def disjoint(lines):
    def visit(start,used,seq):
        yield seq
        for i in range(start,len(lines)):
            if not (used&lines[i]):yield from visit(i+1,used|lines[i],seq+(i,))
    return visit(0,0,())

def extend(n,reps):
    out=set()
    for geom in reps:
        lines=all_lines(n,geom)
        for take in disjoint(lines):
            selected={lines[i] for i in take}
            long=[(l|1<<n) if l in selected else l for l in lines if l in selected or l.bit_count()>=3]
            out.add(canonical(n+1,tuple(sorted(long))))
    return out

def class_options(n,lines):
    result=defaultdict(set)
    for part in disjoint(lines):
        sizes=[lines[i].bit_count() for i in part]
        shape=tuple(sorted(sizes+[1]*(n-sum(sizes)),reverse=True))
        result[shape].add(sum(1<<i for i in part))
    return result

@cache
def csets(shape):
    return tuple({frozenset(tuple(accumulate(p))[:-1]) for p in permutations(shape)})

@cache
def comparable(a,b):
    return any(u<=v or v<=u for u in csets(a) for v in csets(b))

def colorings(types):
    groups=[];color={}
    for item in types:
        if item in color:continue
        color[item]=0;left=[];right=[];todo=[item]
        while todo:
            a=todo.pop();(left if color[a]==0 else right).append(a)
            for b in types:
                if comparable(a,b):continue
                if b in color:
                    if color[a]==color[b]:return
                else:color[b]=1-color[a];todo.append(b)
        groups.append((min(left,key=len) if left else (),min(right,key=len) if right else ()))
    for signs in product((False,True),repeat=max(0,len(groups)-1)):
        pair=[[],[]]
        for (a,b),swap in zip(groups,(False,)+signs):
            if a:pair[swap].append(a)
            if b:pair[not swap].append(b)
        yield tuple(min(z,key=len) if z else () for z in pair)

@cache
def core_ideals(n,hist):
    # Numerador de las rectas de la simplificación sin pesos, hasta el grado n-3.
    allh=[]
    for d in range(n-2):
        v=comb(d+2,2)
        for l in hist:
            if n-l<=d:v-=comb(d-n+l+2,2)
        allh.append(v)
    D=n-3;univ=[(a,b,D-a-b) for a in range(D+1) for b in range(D-a+1)]
    small=[[(a,b,s-a-b) for a in range(s+1) for b in range(s-a+1)] for s in range(D)]
    shadow=[[sum(1<<i for i,w in enumerate(layer) if all(x<=y for x,y in zip(w,v)))
             for layer in small] for v in univ]
    ok=[]
    for indices in combinations(range(len(univ)),allh[-1]):
        masks=[0]*D
        for i in indices:
            for s,v in enumerate(shadow[i]):masks[s]|=v
        if [v.bit_count() for v in masks]!=allh[:-1]:continue
        ok.append(sum(1<<i for i in indices))
    return univ,ok

@cache
def walls(n,hist,a,b):
    univ,ideals=core_ideals(n,hist)
    def allowed(shape,axis):
        if not shape:return ((1<<len(univ))-1,)
        return tuple({sum(1<<i for i,v in enumerate(univ)
                         if any(v[2]+1<=cut<=n-1-v[axis] for cut in cuts)) for cuts in csets(shape)})
    for x in allowed(a,0):
        for y in allowed(b,1):
            deleted=((1<<len(univ))-1)^(x&y)
            if any(not (m&deleted) for m in ideals):return True
    return False

@cache
def covers(n,hist,types):
    return any(walls(n,hist,a,b) for a,b in colorings(types))

def seed7(n,hist,types):
    if n!=7 or hist.count(4)!=1 or not 1<=hist.count(3)<=3:return False
    if any(v not in (3,4) for v in hist):return False
    shape=(4,1,1,1)
    if any(max(q)>3 and q!=shape for q in types):return False
    allowed=[(2,2,2,1),(3,2,1,1)]
    for a,b in colorings(tuple(q for q in types if q!=shape)):
        if any((not a or (comparable(a,l) and len(a)>=len(l))) and
               (not b or (comparable(b,r) and len(b)>=len(r))) for l,r in permutations(allowed)):
            return True
    return False

def available(types,options):
    choices=sorted((options[p] for p in types),key=len)
    @cache
    def visit(i,used):
        return i==len(choices) or any(not (z&used) and visit(i+1,used|z) for z in choices[i])
    return visit(0,0)

def check(n,geom,counter):
    lines=all_lines(n,geom);hist=tuple(sorted(m.bit_count() for m in geom))
    if n in hist:return
    options=class_options(n,lines);types=tuple(options)
    approved=[];counter['geometrias']+=1
    for size in range(len(types),0,-1):
        for ts in combinations(types,size):
            T=frozenset(ts)
            if any(T<=x for x in approved):continue
            if covers(n,hist,tuple(sorted(ts))):counter['dos_paredes']+=1
            elif seed7(n,hist,ts):counter['semilla_siete']+=1
            elif not available(ts,options):
                counter['incompatibles']+=1;continue
            else:raise AssertionError((n,geom,ts))
            approved.append(T)

if __name__=='__main__':
    reps={()}
    for n in range(3,8):
        reps=extend(n-1,reps);st=Counter()
        for g in sorted(reps):check(n,g,st)
        print(n,dict(st),flush=True)
