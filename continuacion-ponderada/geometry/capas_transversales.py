"""Construye las incidencias sobre F_r y compara todos los grados del ideal."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from columnas_transversales import matrix


def shape(n,boxes):
    X=max(v[0] for v in boxes);Y=max(v[1] for v in boxes)
    table=[[0]*(Y+1) for _ in range(X+1)];delta=Counter()
    for x,y,z in boxes:
        assert min(x,y,z)>0 and x+y+z==n;table[x-1][y-1]=max(table[x-1][y-1],z)
    for x in reversed(range(X)):
        for y in reversed(range(Y)):
            h=max(table[x][y],table[x+1][y],table[x][y+1]);table[x][y]=h
            delta[x+y]+=1;delta[x+y+h]-=1
    return list(accumulate(delta[i] for i in range(n-2)))


def true_h(n,lines,weights):
    moves=Counter({0:1});degrees=Counter()
    for l in lines:moves[n-sum(weights[v] for v in l)]-=1;degrees.update(l)
    for v,d in degrees.items():moves[n-weights[v]]+=d-1
    primitive=[moves[q] for q in range(n-2)]
    return list(accumulate(accumulate(accumulate(primitive))))


def check(r,t,mode,random,stats):
    dirs=list(range(r+1));random.shuffle(dirs);full=dirs[:t];short=dirs[t:]
    assert short
    def evalat(j,x,y):return y if j==r else (x+j*y)%r
    all_lines=[{(j,evalat(j,x,y)) for j in dirs} for x,y in product(range(r),repeat=2)]
    columns={j:[] for j in short};seen=set()
    if mode==0:
        for j in short[:2]:columns[j]=random.sample(range(r),random.randint(1,r-1))
    elif mode==1:
        for j in short:
            if j<r:columns[j]=[c for c in range(r) if c*c%r==j]
    else:
        options=[(j,c) for j in short for c in range(r)];random.shuffle(options)
        for u in options:
            if len(columns[u[0]])>=r-1:continue
            if any(u in L and len(seen&L)>=2 for L in all_lines):continue
            seen.add(u);columns[u[0]].append(u[1]);
    rays=[[ (j,c) for c in cs] for j,cs in columns.items() if cs]
    if not rays:return
    for ray in rays:random.shuffle(ray)
    b=random.randint(1,3);a=random.randint(1,12);P=t*b
    seed={(j,c) for j in full for c in range(r)};weights={u:b for u in seed};p=(-1,0);weights[p]=a
    height=max(map(len,rays));layerweight=[random.randint(1,8) for _ in range(height)]
    for ray in rays:
        for h,u in enumerate(ray):weights[u]=layerweight[h] if h+1<len(ray) else random.randint(1,14)
    Q=set.union(seed,*map(set,rays));lines=[L&Q for L in all_lines]+[{u for u in Q if u[0]==j}|{p} for j in dirs if any(u[0]==j for u in Q)]
    assert all(len(L&Q-seed)<=2 for L in all_lines)
    pairs=Counter(e for L in lines for e in combinations(sorted(L),2));assert len(pairs)==len(weights)*(len(weights)-1)//2 and max(pairs.values())==1
    boxes=[];A=matrix(t-1,r)
    for i in range(t-1,0,-1):
        lengths=[j+1 for j,k in enumerate(A[i-1]) for _ in range(k)]
        if i==t-1:lengths.remove(t-1);lengths.insert(0,t-1)
        for d in accumulate(lengths):
            x=(t-1-i)*r+d
            for y in range(1,i*r+1):boxes.append((b*x,b*y,a+b*(t*r-x-y)))
    n=a+b*t*r;past=set();old=None;finalcount=0
    for h in range(height):
        active=[ray for ray in rays if len(ray)>h];random.shuffle(active);active.sort(key=lambda ray:len(ray)>h+1)
        for ray in active:
            u=ray[h];other=past-set(ray);same=past&set(ray);w=weights[u]
            groups=[P+weights[v] for v in other]+[P]*(r-len(other))+[a+sum(weights[v] for v in same)]
            actual=[sum(weights[v] for v in (L&({p}|seed|past))) for L in lines if u in L]
            assert sorted(groups)==sorted(actual)
            if old is None:new=groups
            else:
                new=list(old);removed=Counter(old)-Counter(groups);added=Counter(groups)-Counter(old)
                assert sum(removed.values())==sum(added.values())==1
                small=next(iter(removed));large=next(iter(added));assert large-small==previous
                new[new.index(small)]=large
            cuts=list(accumulate(new))[:-1]
            for x,y,z in boxes:assert any(y<=c<=n-z for c in cuts)
            boxes=[(x+w,y,z) for x,y,z in boxes]+[(w,c,n-c) for c in cuts]
            n+=w;past.add(u);old=new;previous=w;finalcount+=len(ray)==h+1
    result=shape(n,boxes);assert result==true_h(n,lines,weights)
    stats['matroides']+=1;stats['rayos_incompletos']+=len(rays);stats['al_menos_dos_multipunto']+=sum(len(ray)>=2 for ray in rays)>=2
    stats['máxima_profundidad']=max(stats['máxima_profundidad'],height)
    stats['pesos_terminales_libres']+=finalcount;stats['monomios']+=sum(result)

def main():
    random=Random(451);stats=Counter()
    for r in (3,5,7,11,13,17):
        for t in sorted({2,(r+1)//2,r-1}):
            for m in range(3):
                for _ in range(4):check(r,t,m,random,stats)
    print(dict(stats))
if __name__=='__main__':main()
