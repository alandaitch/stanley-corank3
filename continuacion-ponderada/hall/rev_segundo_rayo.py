"""Dos rayos ponderados. BFS global y suma por rectas del diseño sobre F_g."""
from collections import Counter
from itertools import accumulate,product
from math import gcd
from random import Random
from rev_recortes_y_rayoponderado import audit_board,inflated,strata


def run(r,stats,g,h,b,kind):
    p=h*b
    c=r.sample(range(1,3*g+1),g)
    if kind==0:c=[p*v for v in c]
    if kind==1:c[c.index(max(c))]+=p
    vertical=sorted(c,reverse=True)
    if kind==2:r.shuffle(vertical)
    alpha=max(c)
    cuts=list(accumulate(t+p for t in vertical))
    window=all(any(i*p<=x<=i*p+alpha for x in cuts) for i in range(1,g+1))
    if kind in (0,1):
        if kind==1:assert alpha-sorted(c)[-2]>=p-gcd(p,*c)
        assert window
    if not window:return
    u=r.sample(range(1,2*g+2),g)
    geometry=inflated([tuple(range(h+2))],g)
    weights={v:(c[v[1]] if v[0]==h else u[v[1]] if v[0]==h+1 else b)
             for line in geometry for v in line}
    wall=set();marked=set()
    def rectangle(x_start,cols,rows):
        xx={x_start+k-1 for k in accumulate(cols)};yy={k-1 for k in accumulate(rows)}
        wall.update(product(range(x_start,x_start+sum(cols)),range(sum(rows))))
        marked.update(product(xx,yy))
    x0=sum(u)+sum(c)
    for t,words in strata(h,g,[tuple(range(h))]):
        rectangle(x0+(h-1-t)*g*b,[x*b for x in words],[b]*(t*g))
    horizontal=c.copy();horizontal.remove(alpha);r.shuffle(horizontal);horizontal.insert(0,alpha)
    rectangle(sum(u),horizontal,[p]*g)
    rectangle(0,u,[x+p for x in vertical])
    stats.update(disenos=1,celdas=audit_board(wall,marked,geometry,weights),
                 por_divisibilidad=kind==0,por_brecha=kind==1,por_ventanas=kind==2)


def main():
    r=Random(17934);st=Counter()
    for i in range(42):
        g,h=r.choice([(5,2),(5,3),(7,3),(7,4),(7,5)])
        run(r,st,g,h,r.choice([1,2]),i%3)
    print(dict(st))
if __name__=='__main__':main()
