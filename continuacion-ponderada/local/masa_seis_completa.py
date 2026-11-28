"""Busca fallas del orden de eliminación, en geometrías con incidencias verdaderas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from rev_pegado_masa_cinco import lines_on,seed,rank,stack,cuts
from recta_y_centro import check_h

def groups(S,p,w,large,rng,D):
    gg=[set(g)-{p} for g in lines_on(S,large) if p in g]
    rng.shuffle(gg)
    gg.sort(key=lambda g:0 if sum(w[x] for x in g)==D else 1 if sum(w[x] for x in g)==2 else 2)
    return gg

def experiment(w,large,bg,rng):
    exceptional=list(set(range(len(w)))-set(bg));a=min(w[v] for v in exceptional);D=a+2
    lesser=[v for v in exceptional if w[v]==a];bigger=[v for v in exceptional if w[v]>a]
    now=set(lesser)|set(bg);track=[]
    while lesser:
        rng.shuffle(lesser)
        gen={p:groups(now,p,w,large,rng,D) for p in lesser}
        p=min(lesser,key=lambda p:sum(sum(w[i] for i in g)==D for g in gen[p]))
        track.append((p,gen[p]));lesser.remove(p);now.remove(p)
    track.reverse();now|={v for v,G in track};rng.shuffle(bigger)
    for p in bigger:
        now.add(p);track.append((p,groups(now,p,w,large,rng,D)))
    S=list(bg);W=sum(w[v] for v in S);boxes=None;st=Counter(geometrias=1)
    oldt=None;first_rank=rank(S,large)
    for p,G in track:
        old=S[:];S.append(p);R=rank(S,large)
        parts=[sum(w[x] for x in g) for g in G]
        t=parts.count(D)
        if oldt is not None and w[p]==a:
            assert t<=oldt+1
            if t>oldt:st['subida_uno']+=1;assert 2 in oldparts
        oldt=t;oldparts=parts
        if R<3:W+=w[p];continue
        C=cuts(G,w)
        if boxes is None and first_rank==3:
            # La primera pared se obtiene en el orden especificado.
            b=w[old[0]];unit=[1]*len(w);unit[p]=2
            bboxes,count=seed(old,S,p,unit,large,rng,G,max_length=6)
            # El script seed emplea un piso central; dilatamos la base común.
            # Las cajas antiguas llevaban altura vieja más dos. El nuevo piso pesa w[p].
            boxes=[(b*x,b*y,b*(z-2)+w[p]) for x,y,z in bboxes]
        elif boxes is None:
            boxes=[(x,W-x,w[p]) for x in C];count=0
        else:
            boxes,count=stack(boxes,C,W,w[p])
        loc={v:j for j,v in enumerate(S)};tr=[tuple(loc[x] for x in g) for g in lines_on(S,large) if len(g)>=3]
        st['monomios']+=check_h(boxes,len(S),tr,[w[i] for i in S])
        st['ventanas']+=count;st['pasos']+=1;st['rango_base_'+str(first_rank)]+=1;W+=w[p]
    return st

def main():
    rng=Random(852667);stats=Counter()
    for c in range(750):
        a=2 if c%3 else rng.randrange(2,6)
        b=1 if c%4 else rng.choice([1,2]);n=rng.randrange(3,18);s=rng.randrange(n-2)
        t=rng.randrange(1,n-s+1);w=[b]*s+[a]*t+[min(a+1,2*a+2-max(a,b))]*(n-t-s)
        if w.count(a+1)>=2 and 2*(a+1)>2*a+2:continue
        bg=list(range(s));L=[];taken=set()
        for _ in range(15*n):
            g=sorted(rng.sample(range(n),rng.randint(3,min(6,n))));e=set(combinations(g,2))
            if not e&taken and (max(g)<s or sum(w[i] for i in g)<=2*a+2):
                L.append(g);taken|=e
        if rank(range(n),L)==3:stats.update(experiment(w,L,bg,rng))
    # Todas las rectas excepcionales de esta matroide son séxtuples.
    # Tres dobles por recta en un subsistema de Steiner obligan subidas de un rayo.
    for k in (7,15):
        labs=list(range(1,k+1));triple=sorted({tuple(sorted((u-1,v-1,(u^v)-1))) for u,v in combinations(labs,2)})
        for _ in range(10):stats.update(experiment([2]*k,triple,[],rng))
    print(dict(stats));assert stats['subida_uno']>10
if __name__=='__main__':main()
