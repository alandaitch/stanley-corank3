"""Condiciones de incidencia contadas punto a punto en geometrías con tres clases dobles."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from argparse import ArgumentParser


def pairs(n):
    return n*(n-1)//2


def ceiling(n,d):
    return -((-n)//d)


@cache
def patterns(groups):
    """Poblaciones permitidas en las intersecciones de dos o tres rectas señaladas."""
    t=len(groups);out=[]
    singles=[(len(d),g) for d,g in groups]
    if any(g<0 or len(d)+g<2 for d,g in groups):return []
    inds=list(combinations(range(t),2))
    choice=[([0] if set(groups[i][0])&set(groups[j][0]) else [0,1]) for i,j in inds]
    if any(len(set(groups[i][0])&set(groups[j][0]))>1 for i,j in inds):return []
    from itertools import product
    for cuts in product(*choice):
        pair={frozenset(key):c for key,c in zip(inds,cuts)}
        for triple in range(1+int(t==3 and min(cuts)>0)):
            cells={key:z-triple for key,z in pair.items()}
            if triple:cells[frozenset(range(3))]=1
            for i,(_,g) in enumerate(groups):
                cells[frozenset([i])]=g-sum(c for p,c in cells.items() if i in p)
            if min(cells.values())<0:continue
            out.append(tuple((p,c) for p,c in cells.items() if c))
    return out


@cache
def test(J,k,K,e,H,a,b,shared):
    V=k+K-6
    if K-2*a>V or J+2-2*b>V:return False
    if (not a and H!=K) or (not b and J+2>H) or (a and H>J+2):return False
    if not H and e or H and not e:return False
    A=tuple(range(a))
    B=tuple(range(shared))+tuple(range(a,a+b-shared))
    if shared>min(a,b) or a+b-shared>3:return False
    groups=[(A,K-2*a),(B,J+2-2*b)]
    if a and b and H:groups.append(((),H))
    groups=tuple(groups)
    for cuts in patterns(groups):
        size=sum(x for _,x in cuts)
        if size>V:continue
        compatible=True
        for i,j in combinations(range(len(groups)),2):
            di,gi=groups[i];dj,gj=groups[j]
            intersection=sum(amount for membership,amount in cuts if i in membership and j in membership)
            ni=gi-intersection;nj=gj-intersection
            off=3-len(set(di)|set(dj))
            ordinary=ni*nj-off*min(ni,nj)
            if ordinary+int(not di)+int(not dj)>e:
                compatible=False
                break
        if not compatible:continue
        npts=[*cuts,(frozenset(),V-size)]
        degrees=[];along=[0]*len(groups)
        for membership,amount in npts:
            if not amount:continue
            # Capacidad de los lápices no señalados. La principal está señalada.
            covered=sum(g-1 for i,(d,g) in enumerate(groups) if i in membership and d)
            consumed=sum(len(d) for i,(d,g) in enumerate(groups) if i in membership)
            if consumed>3:break
            cuts_pure=[g for i,(d,g) in enumerate(groups) if i in membership and not d]
            covered+=sum(g-1 for g in cuts_pure)+(3-consumed)*max(0,J-1)
            missing=max(0,V-1-covered)
            if H<2 and missing:break
            low=len(cuts_pure)+(ceiling(missing,H-1) if missing else 0)
            # Unir con los puntos de toda recta que evita este vértice.
            low=max([low]+[g+len(d)-3 for i,(d,g) in enumerate(groups) if i not in membership])
            if low>e:break
            degrees.append((amount,low))
            for i in membership:along[i]+=amount*low
        else:
            if any(pos>e+int(not group[0])*(group[1]-1)
                   for pos,group in zip(along,groups)):continue
            # Cada pareja de dos rectas sin dobles corta en a lo sumo un punto.
            if sum(num*pairs(z) for num,z in degrees)>pairs(e):continue
            if sum(num*z for num,z in degrees)>H+(e-1)*min(H,J+2) and e:continue
            return True
    return False


def main():
    p=ArgumentParser();p.add_argument('states',type=Path);p.add_argument('--show',action='store_true');p.add_argument('--mascaras',action='store_true');arg=p.parse_args()
    stats=Counter();peak=Counter()
    for s in arg.states.read_text().splitlines():
        words=s.split()
        if words[0]!='r':continue
        J,k,K,e,H=map(int,words[1:]);stats['base',J]+=1
        flags=[any(test(J,k,K,e,H,a,b,i) for b in range(4) for i in (0,1)) for a in range(4)]
        if arg.mascaras:print(J,k,K,e,H,sum(2**a for a,ok in enumerate(flags) if ok))
        if not any(flags):continue
        stats['viable',J]+=1;peak[J]=max(peak[J],k+K-6)
        if arg.show:print(s,flush=True)
    if arg.mascaras:return
    for j in sorted(j for label,j in stats if label=="base"):print('J',j,'antes',stats['base',j],'después',stats['viable',j],'unitarios',peak[j])

if __name__=='__main__':main()
