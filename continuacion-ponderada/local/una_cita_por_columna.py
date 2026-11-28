"""Extiende una palabra arbitraria al agregar una columna con un solo bloque preexistente."""
from itertools import combinations
from random import Random
from collections import Counter
from ancla_doble_siempre import validate
def admissible(p):return all(0<=a-b<=1 for a,b in zip(p,p[1:]))
def build(n,col):
    order=[];seen=set()
    for k in range(1,n):
        old=[i for i in range(k) if col[i,k] in seen]
        if len(old)>1:return None
        if not old:
            order.extend(col[i,k] for i in reversed(range(k)))
        else:
            v=old[0];j=order.index(col[v,k]);pos={a:s for s,a in enumerate(order)}
            def degrees(inclusive):
                p=[0]*(k+1)
                for i,u in combinations(range(k),2):
                    if pos[col[i,u]]<j+inclusive:p[i]+=1
                return p
            pre=degrees(False);post=degrees(True)
            pair=None
            for left in (0,1):
                for right in (0,1):
                    z=[left if i<v else 0 if i==v else right for i in range(k)]+[0]
                    a=[p+i for p,i in zip(pre,z)];b=[p+i for p,i in zip(post,z)];b[v]+=1
                    if admissible(a) and admissible(b):pair=z,b;break
                if pair is not None:break
            assert pair is not None
            z,b=pair
            before=sorted((i for i in range(k) if z[i]),key=lambda i:(pre[i],i))
            after=sorted((i for i in range(k) if i!=v and not z[i]),key=lambda i:(b[i],i))
            order[j:j]=[col[i,k] for i in before]
            order[j+len(before)+1:j+len(before)+1]=[col[i,k] for i in after]
        seen.update(col[i,k] for i in range(k))
    groups={}
    for e,c in col.items():groups.setdefault(c,[]).append(e)
    word=[tuple(groups[c]) for c in order]
    validate(list(range(n)),word)
    return word
def partition(n,rng):
    # Fuerza como máximo un reuso por nueva columna; permite tantos comienzos como dé su tamaño.
    col={};members={};h=0
    for k in range(1,n):
        picks=list(range(k));rng.shuffle(picks);ready=bool(k>2)
        for i in picks:
            choices=[c for c,m in members.items() if not m&{i,k}]
            if ready and choices:
                c=rng.choice(choices);ready=False
            else:c=h;h+=1;members[c]=set()
            col[i,k]=c;members[c]|={i,k}
    return col
if __name__=='__main__':
    rng=Random(390817);st=Counter();maxdegree=0
    for n in range(4,30):
        for j in range(6):
            col=partition(n,rng);assert build(n,col)
            classes=Counter(col.values());ds=Counter(u for e,c in col.items() if classes[c]>1 for u in e)
            maxdegree=max(maxdegree,max(ds.values(),default=0));st['espacios']+=1;st['clases_repetidas']+=sum(a>1 for a in classes.values())
    print(dict(st),'máximo grado de incidencias no privadas',maxdegree)
