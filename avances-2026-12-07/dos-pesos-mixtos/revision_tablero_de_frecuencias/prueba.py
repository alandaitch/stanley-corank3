"""Ensayo de TDFR1 para a=D=2 y k=4. Python 3.10+."""
from math import isqrt
from fractions import Fraction

P=48
regular={(x,y) for x in (1,3,5) for y in (1,3,5)}
zero={(x+i,y+i) for i in (1,2) for x in (0,3) for y in (0,3)}
three={(1,1),(1,4),(2,2),(2,5),(3,3),(4,1),(4,5),(5,2)}
four=regular-{(5,3)}


def board(n):
    m=n*P
    domain=[(1<<(m-y))-1 for y in range(m)]
    squares={(x,y) for x in range(n) for y in range(n)
             if x+y<n-1 and (7*x+5*y+4)%(n+7)}
    free=sorted((x,y) for x,y in squares if all(
        (x+i,y+j) in squares for i in (-1,0,1) for j in (-1,0,1)))
    inside=[0]*m
    for i,j in squares:
        for y in range(P*j,P*(j+1)):
            inside[y]|=((1<<P)-1)<<(i*P)
    rows=[(d&~mask)|(mask&(((1<<m)-1)//3*2 if y%2 else 0))
          for y,(d,mask) in enumerate(zip(domain,inside))]
    return domain,rows,free


def hist(domain,rows):
    hit=rows[:]
    front=rows[:]
    result=[]
    for j in range(5):
        result.append(sum(x.bit_count() for x in front))
        up=front[1:]+[0]
        front=[((x>>1)|y)&m&~z for x,y,m,z in zip(front,up,domain,hit)]
        hit=[x|y for x,y in zip(hit,front)]
    assert hit==domain
    return result


def fill(data,location,block):
    x,y=[P*i+20 for i in location]
    for j in range(6):
        data[y+j]&=~(63<<x)
    for i,j in block:
        data[y+j]|=1<<(x+i)


def check(n,bounded):
    domain,rows,free=board(n)
    q=hist(domain,rows)
    assert q[3:]==[0,0]
    for block,t in [(zero,(0,0)),(three,(1,0)),(four,(2,1))]:
        test=rows[:]
        fill(test,free[0],block)
        z=hist(domain,test)
        assert z[0]==q[0]-1 and z[1]==q[1]-2 and tuple(z[3:])==t
    # La segunda escala puede divergir o ser una cola convexa acotada.
    t3=2*n
    t4=2 if bounded else isqrt(n)
    z=q[:]
    z[4]=t4+int(not bounded)
    z[3]=t3+1
    z[0]-=len(free)//2
    z[1]+=2*(z[0]-q[0])
    z[2]+=sum(q)-sum(z)
    for _ in range(z[4]):
        fill(rows,free.pop(),four)
    three_need=z[3]-2*z[4]
    # Reservas para compensar una unidad tras redondear.
    for _ in range(int(Fraction(three_need*3-1,3))):
        fill(rows,free.pop(),three)
    q1=hist(domain,rows)
    assert z[3]==q1[3]+1 and z[4]==q1[4]
    fill(rows,free.pop(),three)
    size=len(free)
    n0=int(Fraction(5*size+1,10))
    for p in free[:n0]:
        fill(rows,p,zero)
    q2=hist(domain,rows)
    assert q2[3:]==z[3:]
    assert q2[1]-z[1]==2*(q2[0]-z[0])
    moves=z[0]-q2[0]
    assert 0<=moves<=n0
    for p in free[:moves]:
        fill(rows,p,regular)
    assert hist(domain,rows)==z
    return sum(z),moves


if __name__=='__main__':
    results=[check(n,b) for n in (24,30,36,42,48,54) for b in (False,True)]
    print("Tableros",len(results))
    print("Celdas y cambios finales",tuple(map(sum,zip(*results))))
