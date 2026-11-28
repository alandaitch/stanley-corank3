"""Revisión del perfil rectangular, por distancias directas y empalme central."""
from collections import Counter
from random import Random


def build(q,h,b):
    J=len(b)-1
    chains=[a for a in range(J,1,-1) for t in range(b[a])]
    spare=b[1]
    bins=[]
    for i in range(0,len(chains),h):
        block=chains[i:i+h]
        block+= [0]*(h-len(block))
        w=block[0]
        spare-=h*w-sum(block)
        bins.append((w,block))
    assert spare>=0 and spare%h==0
    width=spare//h
    assert width>=J
    center=q//2
    p=0
    for w,block in bins:
        if p+w>center:break
        p+=w
    lead=center-p
    assert lead<=width
    marks=[set(range(lead)) for _ in range(h)]
    offset=lead
    for w,col in bins:
        for i,z in enumerate(col):
            marks[i].update(range(offset,offset+w-z))
            marks[i].add(offset+w-1)
        offset+=w
    for row in marks:row.update(range(offset,q))
    # El inicio de la primera subfranja puede ser cero. q es impar, centro positivo.
    assert center-1 in marks[0]
    expected=Counter(d for a in range(1,J+1) for _ in range(b[a]) for d in range(a))
    actual=Counter();above=[10**9]*q
    for row in marks:
        now=[10**9]*(q+1)
        for x in reversed(range(q)):
            now[x]=0 if x in row else 1+min(above[x],now[x+1])
            actual[now[x]]+=1
        above=now[:q]
    assert actual==expected
    return h*q

def main():
    rng=Random(699434)
    total=0;cases=0
    for J in range(1,12):
        for _ in range(15):
            h=rng.randrange(1,14)
            q=2*J*(J*(J+1)//2)+rng.randrange(2,35)
            if q%2==0:q+=1
            counts=sorted([rng.randrange(1,max(2,h*q//(J*(J+1)))) for a in range(J-1)],reverse=True)
            force=q*h-sum((k+2)*v for k,v in enumerate(counts))
            b=[0,force]+counts
            assert b[1]>=max(counts,default=0)
            total+=build(q,h,b);cases+=1
    print(cases,'perfiles; distancias comprobadas en',total,'casillas')
if __name__=='__main__':main()
