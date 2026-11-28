"""Enumera todas las particiones planas en un cubo y los soportes de dos planos."""
from itertools import product
from collections import Counter

def boxes(n=4):
    opt=[r for r in product(range(n+1),repeat=n) if all(a>=b for a,b in zip(r,r[1:]))]
    after={r:[s for s in opt if all(a>=b for a,b in zip(r,s))] for r in opt}
    stats=Counter();zero=(0,)*n
    def check(chosen):
        if len(chosen)<n:
            for t in after[chosen[-1]] if chosen else opt:check(chosen+[t])
            return
        if chosen[0]==zero:return
        b=chosen+[zero];mu=T=0
        for x,y in product(range(n+1),repeat=2):
            v=b[x][y] if y<n else 0
            left=b[x-1][y] if x>0 and y<n else 0
            down=b[x][y-1] if y>0 else 0
            if (x==0 or left>v) and (y==0 or down>v):mu+=1
            if x<n and y<n and v>b[x+1][y] and v>(b[x][y+1] if y+1<n else 0):T+=1
        assert T<=2*mu-5;stats.update(ideales=1,igualdad=int(T==2*mu-5))
    check([]);return stats

def planes():
    for q in (2,3):
        n=q*q+q+1;pinfty=n-1
        F=[[q*i+j for j in range(q)]+[pinfty] for i in range(q+1)]
        F.extend([[q*i+(a+i*b)%q for i in range(q)]+[q*q+b] for a,b in product(range(q),repeat=2)])
        masks=[sum(1<<i for i in l) for l in F]
        val=sum((-1)**(u.bit_count()-3) for u in range(1<<n) if all(u&~k for k in masks))
        assert val==1+(q-1)*n
        print('PG',q,'soportes',1<<n,'último coeficiente',val,'generadores mínimos necesarios',(val+6)//2)
if __name__=='__main__':print(dict(boxes()));planes()
