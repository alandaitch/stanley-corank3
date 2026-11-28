"""Permuta alturas distinguidas entre pisos; la identidad de numeradores sólo usa sus histogramas."""
from collections import Counter
from functools import cache
from itertools import permutations,product,combinations
from pathlib import Path
from ast import literal_eval
from sembrar_partes_y_listas import cuts,tails,pool,valid_xy,splits_of_types
@cache
def modified(k,inventory,cast,wall1,wall2,primary):
    residual=Counter(inventory)
    for p in cast:
        for g in p:
            if g>=2:residual[g]-=1
    if min(residual.values())<0:return None
    maxi=max((j-1 for j,n in residual.items() if n>0),default=1)
    target=tuple(sum(n for j,n in residual.items() if j>m) for m in range(2,9))
    if len(cast)==1:
        other=list(cast[0]);other.remove(primary);depth=k-primary;drops=[tails(other)]
    else:depth=k;drops=[tails(p) for p in cast]
    ms=[Counter(sum(z>=s for z in d) for s in range(1,depth+1)) for d in drops]
    for perm in permutations(range(len(cast))):
        if perm[0]>perm[-1]:continue
        hist0=tuple(tuple(ms[i].get(j,0) for j in range(max(ms[i])+1)) for i in perm)
        @cache
        def avail(level,a1,a2):
            ok=valid_xy(k,level,a1,a2);res=[]
            for norms in product(*(range(len(t)) for t in hist0)):
                if sum(norms)>k-level:continue
                got=[(mask,sig,word) for mask,sig,occ,word in pool(k,level,norms,maxi)
                     if not occ&~ok and all(x<=y for x,y in zip(sig,target))]
                if got:res.append((norms,got))
            return res
        for a1,a2 in product(cuts(wall1),cuts(wall2)):
            lev=[avail(s,a1,a2) for s in range(1,depth+1)]
            if any(not rows for rows in lev):continue
            @cache
            def dfs(s,need,pay,upper):
                if s==0:return () if not any(need) else None
                for marks,rows in lev[s-1]:
                    if any(not H[m] for H,m in zip(pay,marks)):continue
                    left=tuple(tuple(n-(h==m) for h,n in enumerate(H)) for H,m in zip(pay,marks))
                    for mask,sig,word in rows:
                        if upper&~(mask|(mask>>1)):continue
                        if any(x<y for x,y in zip(need,sig)):continue
                        after=tuple(x-y for x,y in zip(need,sig))
                        foot=dfs(s-1,after,left,mask)
                        if foot is not None:return (*foot,word)
                return None
            hit=dfs(depth,target,hist0,0);dfs.cache_clear()
            if hit:return perm,a1,a2,hit
        avail.cache_clear()
    return None
def go(k,inv,S,cap):
    shape={p for p,m in S};one=(1,)*k
    for rank in range(1,cap+1):
        for counts in product(*(range(min(m,rank)+1) for p,m in S)):
            if sum(counts)!=rank:continue
            cast=tuple(sorted(p for (p,m),v in zip(S,counts) for _ in range(v)))
            rest=tuple(p for (p,m),v in zip(S,counts) if m>v)
            for w1,w2 in splits_of_types(rest):
                for prim in set(cast[0]) if len(cast)==1 else (0,):
                    q=modified(k,inv,cast,w1 or one,w2 or one,prim)
                    if q:return cast,prim,q
if __name__=='__main__':
    import sys
    src=Path(sys.argv[1]);mx=int(sys.argv[2]);cap=int(sys.argv[3]);stat=Counter()
    for row in src.read_text().splitlines():
        if not row.startswith('NO '):continue
        a,b=row[3:].split(') (',1);ls=literal_eval(a+')');S=literal_eval('('+b)
        inv=ls+(2,)*(28-sum(j*(j-1)//2 for j in ls))
        z=go(8,inv,S,cap)
        if z:print('SI',ls,S,z,flush=True)
        else:print(row,flush=True)
        stat[bool(z)]+=1
        if sum(stat.values())>=mx:break
    print('Resumen',dict(stat),flush=True)
