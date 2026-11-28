"""Busca composiciones puras con algunos centros ya incorporados antes de las dos listas."""
from functools import cache
from collections import Counter
from itertools import accumulate,product,permutations,combinations
from exteriores_en_dos_listas import cuts,splits,profiles,search,partitions

@cache
def regular_comps(total,maxsize):
    if not total:return ((),)
    return tuple((i,*rest) for i in range(1,min(maxsize,total)+1)
                 for rest in regular_comps(total-i,maxsize))

@cache
def place(base,marks):
    if not marks:return (base,)
    results=[]
    for i in range(len(base)+1):
        for tail in place(base[i:],marks[1:]):
            results.append((*base[:i],-1-marks[0],*tail))
    return tuple(results)
@cache
def encode(w):
    pos=0;centers=0;tbl=0;occupy=0
    for x in w[:-1]:
        if x<0:pos+=-1-x;centers+=1
        else:pos+=x
        tbl|=1<<(centers*12+pos);occupy|=1<<pos
    return tbl,occupy
@cache
def signature(w):
    return tuple(w.count(j) for j in range(2,9))
@cache
def pool(k,s,marks,maxi):
    demand=k-s-sum(marks)
    if demand<0:return ()
    by={}
    for base in regular_comps(demand,maxi):
        sig=signature(base)
        for word in place(base,marks):
            if len(word)<2:continue
            mask,occ=encode(word)
            by[mask]=(sig,occ,word)
    return tuple((m,g,o,w) for m,(g,o,w) in by.items())

@cache
def valid_xy(k,s,ca,cb):
    z=0
    for x in range(k-s+1):
        if any(s<=d<=k-x for d in (*ca,k)) and any(s<=d<=s+x for d in (*cb,k)):z|=1<<x
    return z

def tails(typ):
    return [sum(max(0,g-u) for g in typ) for u in range(1,max(typ,default=1))]
@cache
def seed_geometry(k,inventory,cast,wall1,wall2,primary):
    remaining=Counter(inventory)
    for p in cast:
        for g in p:
            if g>=2:remaining[g]-=1
    if min(remaining.values(),default=0)<0:return None
    maxi=max((j-1 for j,n in remaining.items() if n>0),default=1)
    target=tuple(sum(n for j,n in remaining.items() if j>m) for m in range(2,9))
    if len(cast)==1:
        other=list(cast[0]);other.remove(primary);levels=k-primary;drops=[tails(other)]
    else:levels=k;drops=[tails(row) for row in cast]
    for order in set(permutations(range(len(cast)))):
        mm=tuple(tuple(sum(d>=s for d in drops[i]) for i in order) for s in range(1,levels+1))
        pl=[tuple((m,sig,o,w) for m,sig,o,w in pool(k,s,mark,max(1,maxi)) if
                  all(u<=v for u,v in zip(sig,target))) for s,mark in enumerate(mm,1)]
        if any(not R for R in pl):continue
        for ca,cb in product(cuts(wall1),cuts(wall2)):
            rows=[]
            for s,ls in enumerate(pl,1):
                works=valid_xy(k,s,ca,cb)
                rows.append([(m,sig,w) for m,sig,o,w in ls if not o&~works])
            if any(not ls for ls in rows):continue
            @cache
            def dfs(s,needs,upper):
                if s==0:return () if not any(needs) else None
                for m,sig,w in rows[s-1]:
                    if upper&~(m|(m>>1)):continue
                    after=tuple(x-y for x,y in zip(needs,sig))
                    if min(after)<0:continue
                    path=dfs(s-1,after,m)
                    if path is not None:return (*path,w)
                return None
            word=dfs(levels,target,0);dfs.cache_clear()
            if word:return (tuple(order),ca,cb,word)
    return None

@cache
def seed(k,inventory,cast,wall1,wall2):
    for primary in sorted(set(cast[0]),reverse=True) if len(cast)==1 else [0]:
        got=seed_geometry(k,inventory,cast,wall1,wall2,primary)
        if got:return primary,got
    return None

@cache
def splits_of_types(types):
    types=sorted(types,key=len);answers=set()
    def dfs(i,a,b,last1,last2):
        if i==len(types):
            answers.add((a,b));return
        p=types[i]
        if not last1 or splits(p,last1):dfs(i+1,a or p,b,p,last2)
        if a and (not last2 or splits(p,last2)):dfs(i+1,a,b or p,last1,p)
    dfs(0,(),(),(),())
    return tuple(answers)

def candidates(k,lines):
    # Enumeramos multiconjuntos de tipos no triviales. Cada tipo usa al menos una pareja.
    shapes=[p for p in partitions(k,k-1) if p[0]>1]
    pieces=[Counter(j for j in p if j>1) for p in shapes];inv=Counter(lines)
    allowed=[i for i,p in enumerate(shapes) if all(l<=len(p) or n<=pieces[i][l] for l,n in inv.items())]
    def rec(h,left,S):
        if h==len(allowed):yield tuple(S);return
        j=allowed[h];n=min(left[l]//a for l,a in pieces[j].items())
        for m in range(n+1):
            yield from rec(h+1,left,S+[(shapes[j],m)] if m else S)
            left=left-pieces[j]
    return rec(0,inv,[])

def solve(k,inventory,ls,capacity=2):
    shape=tuple(sorted(p for p,m in ls if m));one=(1,)*k
    if any(t[0] for t in splits_of_types(shape)) and search(k,inventory,shape) is not None:return ()
    # Capsulamos todas las copias del tipo elegido, restableciendo cualquier multiplicidad.
    options=sorted(ls,key=lambda pm:(pm[1],-pm[0][0]))
    for h in range(1,capacity+1):
        for chosen in combinations(options,h):
            count=sum(m for p,m in chosen)
            if count>capacity:continue
            selected=tuple(sorted(p for p,m in chosen for j in range(m)))
            rest=tuple(p for p in shape if p not in selected)
            for a,b in splits_of_types(rest):
                got=seed(k,inventory,selected,a or one,b or one)
                if got:return selected,a,b,got
    return None
if __name__=='__main__':
    import sys
    k=int(sys.argv[1]);cap=int(sys.argv[2]);res=Counter();residual=Counter();total=0
    for rawinv in profiles(k):
        inventory=tuple(sorted(rawinv,reverse=True));maxl=inventory[0]
        for S in candidates(k,inventory):
            total+=1
            if not S or search(k,inventory,tuple(p for p,m in S)) is not None:res['directo']+=1;continue
            ok=solve(k,inventory,S,cap)
            if ok:res[len(ok[0])]+=1
            else:
                res[None]+=1;residual[tuple(l for l in inventory if l>2)]+=1
                print('NO',tuple(l for l in inventory if l>2),S,flush=True)
        print('Q',tuple(l for l in inventory if l>2),'acumulado',total,res,flush=True)
    print('Final',k,total,'residuos',residual,flush=True)
