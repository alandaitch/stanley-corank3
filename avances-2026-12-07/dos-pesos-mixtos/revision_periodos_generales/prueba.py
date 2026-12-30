"""Verificación independiente del teorema sobre períodos generales."""
from collections import Counter,deque
import sys
import z3


def area_histogram(a,b):
    return Counter(i+j for i in range(a) for j in range(b))


def torus(a,u):
    width,height,c=2*a+u,2*a-u,a-2*u
    start=[(0,0),(width-a,u),(u,a-u),(width+u-a,a)]
    Q=deque(start)
    d={p:0 for p in start}
    while Q:
        x,y=Q.popleft()
        for z in [((x-1)%width,y),((x-c*(y==0))%width,(y-1)%height)]:
            if z not in d:
                d[z]=1+d[x,y]
                Q.append(z)
    assert len(d)==width*height
    target=Counter({i:4*v for i,v in area_histogram(a,a).items()})
    target.subtract(i+j+a for i in range(u) for j in range(u))
    assert target==Counter(d.values())
    return target


def triangles(a,b):
    m=2*a*b
    h=((b+a-1)//a)*a
    total=h+b
    # Representar cada fila mediante una máscara de bits.
    marked=[0]*total
    marked[0]=sum(1<<i for i in range(0,m,a))
    marked[h]=sum(1<<i for i in range(0,m,b))
    for s in range(a,h,a):
        marked[s]=sum(1<<(c+i) for c in range(0,m,2*b) for i in range(0,h-s+1,a))
    reachable=[0]*total
    hist=Counter()
    for j in range(a+b-1):
        prev=reachable[-1:]+reachable[:-1]
        updated=[mask|p|(p>>1)|((p&1)<<(m-1)) for mask,p in zip(marked,prev)]
        hist[j]=sum((q^r).bit_count() for q,r in zip(updated,reachable))
        reachable=updated
    assert sum(hist.values())==m*total
    assert all(hist[j]==(j+1)*hist[0] for j in range(a))
    assert all(hist[j]==a*(2*b+h+1+j) for j in range(2*a-1,b))
    return hist


def diagram(a,b,x,y,z,l,m):
    # Recuperar el numerador desde los cinco índices y dividir dos veces.
    L=a+b
    p,q,r,s,t=[L-j for j in (x,y,z,l,m)]
    assert min(p,q,r)>=a and max(p,q,r)<=min(s,t) and p+q+r==s+t
    H=Counter([0,s,t])
    H.subtract([p,q,r])
    for _ in range(2):
        for i in range(1,L+1):
            H[i]+=H[i-1]
    assert H[L-1]==H[L]==0
    assert all(v>=0 for v in H.values())
    assert all(H[j]==j+1 for j in range(a))
    return +H


def dual(a,b,patterns):
    model=z3.SolverFor("QF_LRA")
    w=[z3.Real("w%d"%i) for i in range(a+b-1)]
    def dot(H):
        return sum(w[i]*v for i,v in H.items() if v and (not i or i>=a))
    model.add(z3.Or([w[i]!=0 for i in range(len(w)) if not i or i>=a]))
    model.add(dot(area_histogram(a,b))==0)
    model.add(dot(area_histogram(a,a))<=0)
    for H in patterns:
        model.add(dot(H)<=0)
    choices=set()
    for i in range(a+1):
        choices.update([(b,i,a-i,0,0),(b,a,a,i,a-i),
                        (b-i,i,a,0,0),(b,b,b,b-i,b-a+i)])
        for j in range(i+1):
            choices.add((b,a,i,j,i-j))
    for i in range(a,b+1):
        choices.add((b,i,i,i,i-a))
    for args in choices:
        model.add(dot(diagram(a,b,*args))<=0)
    if b>2*a:
        model.add(dot(triangles(a,b))<=0)
    assert model.check()==z3.unsat
    return len(choices)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    print("Python",sys.version.split()[0],"Z3",z3.get_version_string())
    count=0
    for a in range(2,38):
        for u in range(1,1+a//2):
            torus(a,u)
            count+=1
    print("Toros",count)
    families=diagrams=tri=0
    for a in range(2,11):
        patterns=[torus(a,u) for u in range(1,1+a//2)]
        for b in range(a,3*a+4):
            diagrams+=dual(a,b,patterns)
            families+=1
            tri+=b>2*a
    print("Separaciones racionales",families)
    print("Diagramas",diagrams,"triángulos",tri)


if __name__=="__main__":
    main()
