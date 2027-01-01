from pathlib import Path
from collections import Counter
from itertools import permutations
from math import prod

texto = Path('CILINDROS_DE_ANCHO_CORTO.md').read_text().split('~~~')
def tabla(s):
    return [linea.split() for linea in s.strip().splitlines()]
def histo(X,Y,marcas,ciclico=False):
    q=Counter()
    assert len(marcas)==len(set(marcas))
    for x in range(X):
        for y in range(Y):
            edad=min(u-x+((v-y)%Y) for u,v in marcas if u>=x and (ciclico or v>=y))
            q[edad]+=1
    assert [q[i] for i in range(4)]==[(1+i)*len(marcas) for i in range(4)]
    return q

def rect(t):
    return Counter(i+j for i in range(4) for j in range(t))

def V4(q):
    return sum(q.values())-4*(q[0]+q[4])

def determinante(filas):
    n=len(filas)
    return sum(prod(filas[i][p[i]] for i in range(n))*
               (-1)**sum(v<u for i,u in enumerate(p) for v in p[i+1:])
               for p in permutations(range(n)))

Q={}
D={}
for key,*cells in tabla(texto[5]):
    rows=[int(s,16) for s in texto[1].split()+cells+texto[3].split()]
    H=len(rows)
    assert not H%4 and max(rows)<4096
    marcas=[(x,y) for y,mask in enumerate(rows) for x in range(12) if mask>>x&1]
    assert all(x>=3 and y>=3 for x,y in marcas)
    assert rows[-1]==0x888
    assert [min(u+v-x for u,v in marcas if u>=x) for x in range(12)]==[6,5,4,3]*3
    Q[key]=q=histo(12,H,marcas)
    D[key]=[q[i]-3*H//4*rect(4)[i] for i in [0,4,5,6]]
print(len(Q),'bloques de',sum(sum(q.values()) for q in Q.values()),'celdas')
assert all(max(Q[k])<=6 for k in 'ABCDE')
assert [D[k][:3] for k in 'ABCDE']==[[-1,1,6],[1,-1,-6],[0,0,2],[-2,2,10],[-1,2,4]]
assert [V4(Q[k]) for k in 'ABCDE']==[0,0,0,0,-4]
assert all(max(Q[k])<=7 for k in 'FAGH')
L=[D[k] for k in 'FAGH']
assert L==[[-2,2,4,7],[-1,1,6,3],[-2,1,5,7],[-2,1,4,7]]
assert determinante(L)==1
print('det L =',determinante(L))
for t,claves,pesos,det,n in [(7,'EIJL',[2,1,4,30],-480,120),
                           (8,'EPQST',[180,539,20,236,32],5119,5119)]:
    def coords(q):
        assert max(q)<=t+2 and V4(q)%4==0
        return [V4(q)//4]+[q[i] for i in range(7,t+3)]
    filas=[coords(Q[k]) for k in claves]
    assert determinante(filas)==det
    assert [sum(a*b for a,b in zip(pesos,vec)) for vec in zip(*filas)]==[n*x for x in coords(rect(t))]
    print('U',t,filas,'det',det)

for U,h,*cols in tabla(texto[7]):
    U,h=int(U),int(h)
    assert h%2 and len(cols)==U-3
    M=[(U-1-i,int(t)) for i,s in enumerate(cols) if s!='-' for t in s.split(',')]
    q=histo(U,h,M,True)
    assert max(q)<=6 and V4(q)>0
    print(U,h,[q[j] for j in range(7)],'4V',V4(q))
    last=None
    for n in range(4,10):
        f=7+n*h
        aux=[(x,3+y+i*h) for x,y in M for i in range(n)]
        aux.extend((x,f-1) for x in range(U-1,2,-4))
        g=histo(U,f,aux)
        assert max(g)<=9
        if last:assert last+q==g
        last=g

casos=0
for p in range(5,129):
    if p%4==0:continue
    gaps={1:[p-1]*4,2:[p-2]*2,3:[p-3,p+1,p+1,p-3]}[p%4]
    n=len(gaps)
    T=sum(gaps)
    assert T==n*p-4
    base=list(range(4,p))+list(range(p))*(n-1)
    derecha=[u for g in gaps for u in range(g)]
    for i in range(n*p//4+3):
        z=[j for j,x in enumerate(base) if not x]
        assert min((j-k)%T or T for j,k in zip(z,z[-1:]+z[:-1]))>=4
        for j,x in enumerate(base):
            assert not x or x==min(base[j-1]+1,derecha[j]+4)
        d=p-4
        derecha,base=base,base[-d:]+base[:-d]
        casos+=1
print('controles cíclicos',casos)

for s in range(12,85):
    H=s+2
    marcas=[(4,5),(8,5),(12,4),(12,H),(6,11),(7,H)]+[(x,H+5) for x in [4,8,12]]
    q=histo(12,H+5,[(x-1,y-1) for x,y in marcas])
    assert max(q)==s
    for j in range(max(11,s-3),s+1):
        assert q[j]==2*(s+1-j)-(s-j)
print('73 recortes')
