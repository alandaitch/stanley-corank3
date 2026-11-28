"""Control independiente de la reducción por masas en las tres paredes."""
from collections import Counter
from itertools import combinations
from random import Random

def marriage(points,used,rnd):
    for _ in range(500):
        rnd.shuffle(points)
        links={tuple(sorted(points[i:i+2])) for i in range(0,len(points),2)}
        if not links&used:
            return links
    raise ValueError("No aparece otro matching")

def cycles(links):
    mates=[{p:q for a,b in layer for p,q in ((a,b),(b,a))} for layer in links]
    unseen=set(mates[0]);result=[]
    while unseen:
        start=min(unseen);row=[];current=start
        while current in unseen:
            unseen.remove(current);row.append(current);current=mates[(len(row)-1)%2][current]
        assert current==start and len(row)%2==0;result.append(row)
    return result

def signature(rows,w):
    return tuple(Counter(tuple(sorted((w[row[i]],w[row[(i+1)%len(row)]])))
                         for row in rows for i in range(col,len(row),2)) for col in (0,1))

def split(rows,w):
    todo=rows[:];out=[]
    while todo:
        row=todo.pop();dup=next(((i,j) for i,j in combinations(range(len(row)),2)
                     if i%2==j%2 and w[row[i]]==w[row[j]]),None)
        if dup is None:
            assert len(row)<=6
            out.append(row);continue
        i,j=dup
        a=row[i:j];b=row[j:]+row[:i]
        if i%2: a=a[1:]+a[:1];b=b[1:]+b[:1]
        todo.extend((a,b))
    assert signature(rows,w)==signature(out,w)
    return out

def classify(rows,w):
    nonzero=sorted(set(w)-{0});low,mid,hi=nonzero
    highs=[p for p,v in enumerate(w) if v==hi];mids=[p for p,v in enumerate(w) if v==mid]
    which={p:i for i,c in enumerate(rows) for p in c}
    if len(highs)>=3:
        assert any(which[x]!=which[y] and which[z]!=which[x]
                   for x in highs for y in highs for z in highs if len({x,y,z})==3)
        return 'tres_maximos'
    if len(highs)==1 and len(mids)>=4:
        assert len([p for p in mids if which[p]!=which[highs[0]]])>=2
        return 'submaximos'
    if len(highs)==2 and len(mids)>=3:
        if which[highs[0]]==which[highs[1]]:
            assert any(which[p]!=which[highs[0]] for p in mids)
            return 'ciclo_residual'
        assert any(which[p]!=which[x] for p in mids for x in highs)
        return 'guardas_separadas'
    assert len(highs)+len(mids)<=4
    pairtypes=signature(rows,w)
    both=[layer.copy() for layer in pairtypes];counts=Counter(w);n=len(w)
    while n>12:
        assert counts[low]>n-counts[low]
        for layer in both:
            assert layer[(low,low)]>0;layer[(low,low)]-=1
        counts[low]-=2;n-=2
    return 'reduccion_bb'

def exercise_insertion(rnd):
    levels=rnd.sample(range(1,30),3);b=min(levels)
    pairs=[tuple(rnd.choices(levels,k=2)) for _ in range(rnd.randint(2,14))]
    gs=[max(levels),max(levels)+rnd.randrange(15)]
    profiles=[[] for _ in gs];P=0
    for first,last in pairs:
        P+=first+last
        for g,profile in zip(gs,profiles):
            choices=range(max(P,profile[-1]+1 if profile else 0),P-last+g+1)
            if not choices:return 0
            profile.append(rnd.choice(choices))
    k=rnd.randrange(len(pairs));pairs.insert(k+1,(b,b))
    for g,profile in zip(gs,profiles):
        profile[k+1:]=[profile[k]+2*b]+[c+2*b for c in profile[k+1:]]
        P=0
        for (first,last),c in zip(pairs,profile):
            P+=first+last
            assert P<=c<=P-last+g
    return 1

def main():
    rnd=Random(94217);stats=Counter()
    for n in range(8,61,2):
        for i in range(50):
            vals=sorted(rnd.sample(range(1,70),3))
            if i%2: w=vals+rnd.choices(vals,k=n-3)
            else: w=[vals[2]]*(1+i%3)+[vals[1]]*(1+i%5);w+=[vals[0]]*(n-len(w))
            if i%4==0:w[-1]=0
            if len(set(w)-{0})!=3:continue
            rnd.shuffle(w);points=list(range(n))
            A=marriage(points,set(),rnd);B=marriage(points,A,rnd);C=marriage(points,A|B,rnd)
            rows=cycles((B,C));out=split(rows,w)
            stats['divisiones']+=len(out)-len(rows);stats[classify(out,w)]+=1
    stats['inserciones']=sum(exercise_insertion(rnd) for _ in range(2500))
    print(dict(stats))
if __name__=='__main__':main()
