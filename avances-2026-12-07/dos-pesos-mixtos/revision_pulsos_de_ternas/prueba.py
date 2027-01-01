"""Control de PTNA1 con distancias directas a marcas y bordes modulares."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path

input_name = "piezas_pulsos_de_ternas.txt"
origin = Path(__file__).resolve().parent.parent
path = origin / input_name
if not path.exists():
    path = origin.parent / "pulsoancho30" / input_name

def rectangular(w, h, marks, J):
    assert (w, h) in marks
    seen = set()
    for a, b in marks:
        assert 3 <= a <= w and 3 <= b <= h
        tri = {(a-u, b-v) for u,v in product(range(3), repeat=2) if u+v<3}
        assert tri.isdisjoint(seen)
        seen |= tri
    perx = [[(a+1-x,b) for a,b in marks if a>=x] for x in range(1, w+1)]
    q = Counter()
    for layer in perx:
        for y in range(1,h+1):
            t = min(i+b for i,b in layer if b>=y)-y-1
            q[t] += 1
            if y==h:
                assert t<=2
    assert q[0]==len(marks) and q[1]==2*q[0] and q[2]==3*q[0]
    assert min(q)==0 and max(q)==J
    return q

diff = []
tails = []
for line in path.read_text(encoding="ascii").splitlines():
    J,w,*m = line.split()
    J,w = int(J),int(w)
    assert int(w)%3==len(m)%3==0 and w<=15 and m[:2]==["0","0"]
    h = len(m)+3
    marks={(j,h) for j in range(3,16,3)}
    for i,v in enumerate(m,1):
        assert 0<=int(v,16)<2**w
        for j,b in enumerate(format(int(v,16),f"0{w}b")):
            if b=="1":
                marks.add((15-j,i))
    marks |= {(x,y) for x in range(3,16-w,3) for y in range(3,h,3)}
    q=rectangular(15,h,marks,J)
    if J==4:
        diff.append((q[0]-5*h//3,q[3]-10*h//3))
    else:
        tails.append([q[j] for j in range(5,J+1)])
assert diff==[(-5,21),(-5,11),(1,11),(-3,5),(3,-5),(0,-1)]
assert tails==[[16],[5,3],[21,16,10],[7,2,2,2]]
minor = 0
for x,y in diff:
    ds=[x*t-y*s for s,t in diff]
    assert min(ds)<0<max(ds)
    minor=gcd(minor,*ds)
assert minor==1
print("Piezas pequeñas", diff, tails, "mcd", minor)

tested = 0
for J in (list(range(9,114))+[180,201,270]):
    for prefer in (3,4):
        H=J+2
        marks={(3,4),(6,4),(9,3),(9,H),(3,H+4),(6,H+4),(9,H+4)}
        base=4
        while base<H:
            d=prefer if H-base-prefer in (0,3,4) or H-base-prefer>=6 else 7-prefer
            marks.add((5,base+d))
            if d==4:
                marks.add((3,base+3))
            base+=d
        q=rectangular(9,H+4,marks,J)
        assert [q[j] for j in range(J-2,J+1)]==[4,3,2]
        tested+=1
print("Piezas largas",tested)

def border(H,marks,b):
    # Distancia al destino de cada terna. Costes verticales calculados en el círculo.
    last=[10**4]*H
    for line in marks:
        assert line and all(0<=x<H for x in line)
        assert all(min((x-y)%H,(y-x)%H)>=3 for x in line for y in line if x!=y)
        # Vivir en esta terna o dirigirse antes al borde de la terna siguiente.
        last=[min(D+3,*((t-u)%H for u in line)) for t,D in enumerate(last)]
        assert max(last)<=b-1
        yield last

tests=0
for b in range(6,97):
    for j in range(1,b//3):
        for sign in (-1,1):
            lines=[{0,b},{b-3,b}]
            for h in range(1,j+1):
                if sign>0:
                    lines.append({2*b-3*h,2*b-3})
                else:
                    lines.append({b-3*h-3,b}|({b-3} if h==1 else set()))
            q=Counter()
            for h,vv in enumerate(border(2*b,lines,b),-1):
                v=Counter(vv)
                q.update(v)
                for t in range(b):
                    assert v[t]==2+sign*((3*h<=t<3*h+3)-(3*h-3<=t<3*h))*(h>=1)
            for t in range(b):
                assert q[t]==2*(j+2)+sign*((3*j<=t<3*j+3)-(0<=t<3))
            tests+=1
print("Pulsos de dos signos",tests)
tests=0
for l in range(4,128,3):
    M=l+4
    H=3*l-3
    marks=[set(range(0,H,l-1))]
    expected=list(range(3,l))+list(range(l))*2
    for i in range(M-1):
        marks.append({(x+i*(l-3))%H for x in (l-3,2*l-3)})
    q=Counter()
    for i,v in enumerate(border(H,marks,l),-1):
        if i>=0:
            assert v==[expected[(t-i*(l-3))%H] for t in range(H)]
        q.update(v)
    for t in range(l):
        assert q[t]==3*(t<l-1)+(M-1)*(3-(t<3))
    tests+=1
print("Pérdidas en resto uno",tests)
