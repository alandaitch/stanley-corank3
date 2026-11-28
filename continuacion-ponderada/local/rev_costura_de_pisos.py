"""Control de la deformación por camino, incluida igualdad exacta de indicadores."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from prolongar_maxima import allocate
from rev_pegado_masa_cinco import lines_on
from recta_y_centro import check_h

def floors(n,k,chains,rng):
    parts=list(enumerate(len(c)+1 for c in chains))
    if sum(x for j,x in parts)>n-1:return None
    parts.extend([(-1,1)]*(n-1-sum(x for j,x in parts)));rng.shuffle(parts);result=[]
    for s in range(1,k+1):
        result.append([v for j,v in parts]);assert sum(result[-1])==n-s
        if s==k:return result
        changed={i for i,(j,v) in enumerate(parts) if j>=0 and s in chains[j]}
        if not changed:
            free=[i for i,(j,x) in enumerate(parts) if j==-1]
            if not free:return None
            parts.pop(rng.choice(free))
        else:
            pivot=rng.choice(sorted(changed));new=[]
            for i,(j,x) in enumerate(parts):
                if i not in changed:new.append((j,x));continue
                if i>pivot:new.append((-1,1))
                new.append((j if x>2 else -1,x-1))
                if i<pivot:new.append((-1,1))
            parts=new

def search(rows,target,strong):
    keys=sorted(set(target));goal=tuple(target[t] for t in keys)
    names=[[s for s in row for _ in range(s)] for row in rows]
    cuts=[set(list(accumulate(x))[:-1]) for x in rows]
    cur={(v,(0,)*len(keys)):() for v in range(len(names[0]))}
    for i,lev in enumerate(names):
        nxt={}
        for (v,used),path in cur.items():
            if lev[v] not in target:continue
            t=keys.index(lev[v]);m=list(used);m[t]+=1
            if m[t]>goal[t]:continue
            if i+1==len(rows):assert tuple(m)==goal;return path+(v,)
            for w in (v,v-1):
                if not 0<=w<len(names[i+1]):continue
                if strong and v in cuts[i+1] and (v if w==v else v+1) not in cuts[i]:continue
                nxt.setdefault((w,tuple(m)),path+(v,))
        cur=nxt
    return None

def check(n,lines,p,rows,path,b,a):
    boxes=[];prev=None;win=0
    for i,(G,v) in enumerate(zip(rows,path)):
        seq=[];pos=0
        for l in G:
            size=b*l+(a-b)*int(pos<=v<pos+l)
            seq.append(size);pos+=l
        C=list(accumulate(seq))[:-1];W=sum(seq)
        if prev:
            for s in C:
                assert any(s<=u<=s+b for u in prev);win+=1
        boxes.extend((c,W-c,(i+1)*b) for c in C);prev=C
    w=[b]*n;w[p]=a
    return check_h(boxes,n,[l for l in lines if len(l)>=3],w),win

def main():
    rng=Random(8153331);st=Counter()
    for run in range(190):
        if run%7==0:
            q=3 if run%2 else 5;pts=rng.sample(list(range(q*q)),rng.randint(q+1,min(q*q,16)))
            long=[]
            for d in range(q+1):
                for h in range(q):
                    g=[i for i,v in enumerate(pts) if (v%q if d==q else v//q-d*(v%q))%q==h]
                    if len(g)>=3:long.append(g)
            n=len(pts)
        else:
            n=rng.randint(6,18);used=set();long=[]
            for _ in range(4*n):
                g=sorted(rng.sample(range(n),rng.randint(3,min(7,n-1))));edges=set(combinations(g,2))
                if not edges&used:used|=edges;long.append(g)
        ls=lines_on(range(n),long);p=rng.randrange(n)
        may=sorted((l for l in ls if p in l),key=len,reverse=True)
        if len(may)<2:continue
        A=may[0];k=n-len(A)
        try:chains=allocate([len(A)]+[1]*k,[l for l in ls if l!=A])
        except (AssertionError,IndexError):st['fallo_tablero_elegido']+=1;continue
        target=Counter(j for g in may[1:] for j in range(1,len(g)));weak=False;found=False
        for _ in range(10):
            rows=floors(n,k,chains,rng)
            if not rows:continue
            if not weak:
                h=search(rows,target,False)
                if h:
                    for b,a in [(2,1),(4,3)]:
                        mon,win=check(n,ls,p,rows,h,b,a);st['monomios_liviano']+=mon
                    weak=True
            h=search(rows,target,True)
            if h:
                for b,a in ((1,11),(4,1),(3,8)):
                    mon,win=check(n,ls,p,rows,h,b,a);st['monomios_todo_peso']+=mon;st['ventanas']+=win
                found=True;break
        st['geometrias']+=1;st['costura_liviana']+=weak;st['costura_fuerte']+=found
    print(dict(st))
if __name__=='__main__':main()
