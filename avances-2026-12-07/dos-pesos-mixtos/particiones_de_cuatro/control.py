from collections import Counter
from pathlib import Path
from math import comb
def encode(s,p,t,b):
    return s+128*p+128**2*t+128**3*b
def decode(x):
    return [(x//128**i)%128 for i in range(4)]
def part(y):
    return {encode(y-4*b-3*t-2*p,p,t,b) for b in range(1+y//4) for t in range(1+(y-4*b)//3) for p in range(1+(y-4*b-3*t)//2)}
B=[]
for line in Path(__file__).with_name('formas.txt').read_text().splitlines():
    V=line.split()
    y,s,p,t,b,c,d,a,e=map(int,V[:9])
    M=[tuple(map(int,g.split(','))) for g in V[9:]]
    N=comb(y+2,2)-1-p-3*t-6*b
    R=[8]*e+[6]*a+[4]*d+[2]*c
    assert sum(R)==2*y and min(s-c,p-d,t-a,b-e,N)>=0 and s+2*p+3*t+4*b==3*y
    assert R[0]>=min(6,2*y) and y>=1
    C={(x,z) for j,g in enumerate(R) for x in range(1+sum(R[:j]),1+sum(R[:j+1])) for z in range(1,7+sum(R[j+1:]))}
    assert set(M)<=C and len(set(M))==len(M)
    A={(x,z):min(X+Z-x-z for X,Z in M if X>=x and Z>=z) for x,z in C}
    if y<=2:assert all(A[2*y,z]<=1 for z in range(1,7-2*y))
    target=Counter()
    for k,v in [(N,[1,2,1]),(s-c,[1,1]),(p-d,[2,3,2,1]),(t-a,[3,5,4,3,2,1]),(b-e,[4,7,6,5,4,3,2,1])]:
        for i,h in enumerate(v):target[i]+=k*h
    assert Counter(A.values())==+target
    B.append((y,encode(s,p,t,b)))
assert len(set(B))==len(B)==98
print("Tableros",len(B),flush=True)
covered=[{0}]
for y in range(1,39):
    P=part(y)
    PP={i+j for i in P for j in P}
    W={i+j for i in P for j in PP}
    ok={w for w in W if sum(i*j for i,j in zip(decode(w),(0,1,3,6)))<=y*(y+3)//2}
    good={w for w in ok if any(a<=y and w-b in covered[y-a] for a,b in B)}
    assert good==ok,(y,[decode(x) for x in ok-good][:10])
    covered.append(good)
    print(y,len(W),len(good),flush=True)
print('Total',sum(map(len,covered))-1)

from collections import Counter
from math import comb
from pathlib import Path
blocks={}
for row in Path(__file__).with_name('ternas.txt').read_text().splitlines():
    t,f,a,b,r,*M=row.split()
    t,f,a,b,r=map(int,(t,f,a,b,r))
    y=t+4*f
    n=comb(y+2,2)-1-3*t-18*f
    widths=[6]*a+[8]*b
    assert sum(widths)==2*y and min(n,t-a,3*f-b)>=0
    cells={(x,z) for i,w in enumerate(widths)
           for x in range(1+sum(widths[:i]),1+sum(widths[:i+1]))
           for z in range(1,7+sum(widths[i+1:]))}
    marks={tuple(map(int,m.split(','))) for m in M}
    assert marks<=cells and len(marks)==len(M)
    hist=Counter(min(X+Z-x-z for X,Z in marks if X>=x and Z>=z) for x,z in cells)
    target=Counter()
    for count,h in [(n-3*r,[1,2,1]),(r,[2,4,3,2,1]),(t-a,[3,5,4,3,2,1]),(3*f-b,[4,7,6,5,4,3,2,1])]:
        for i,v in enumerate(h):
            target[i]+=v*count
    assert hist==+target and (t,f,r) not in blocks
    blocks[t,f,r]=widths,marks
    assert r>=0 and n>=3*r and widths[0]>=6
profiles={(4, 3), (3, 1), (8, 1), (0, 3), (4, 2), (3, 0), (0, 2), (8, 2)}

assert set(blocks)=={(t,f,r) for t,f in profiles for r in range(1+(comb(t+4*f+2,2)-1-3*t-18*f)//3)}
print("Tableros de ternas",len(blocks))
for t,f in sorted(profiles):
    y=t+4*f
    n=comb(y+2,2)-1-3*t-18*f
    marks=blocks[t,f,n//3][1]
    chosen=[]
    for j in range(1,y):
        if not marks.intersection({(2*j-1,1),(2*j,1),(2*j-1,2)}):
            if not chosen or chosen[-1]<j-1:
                chosen.append(j)
    assert 3*len(chosen)>=y
    print("Fila adicional",t,f,chosen)
