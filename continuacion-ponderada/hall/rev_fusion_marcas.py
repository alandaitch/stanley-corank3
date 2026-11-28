"""Arma grupos fusionados, calcula distancias y compara con todas las rectas."""
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from rev_modulos_escalas import E,local
from dos_pesos_mixtos import lineas_completas,hgeo

def check(n,r):
    groups=[];mod=[];p=0;weights=[r.randint(1,11)];big=[];gl=[];marks=set()
    for i in range(n):
        b=r.randint(1,4);t=r.randrange(3)
        if t==0:
            k=r.randint(1,5);GG=[list(range(1,k+1))];w=[r.randint(1,8) for _ in range(k)];M=set()
        elif t==1:
            k=r.randint(2,9);s=r.randint(1,k-1);GG=[list(range(1,s+1)),list(range(s+1,k+1))]
            w=[r.randint(1,8) for _ in range(k)];M={(x-1,y-1) for x in accumulate(w[s:]) for y in accumulate(w[:s])}
        else:
            L,g,U=local(r.randrange(4,9),r);GG=[sorted(v-{0}) for v in L if 0 in v];k=sum(g);w=[b]*k
            big.extend({p+v for v in line} for line in L if 0 not in line and len(line)>2)
            M={(b*(x+1)-1,b*(y+1)-1) for x,y in U}
        GG=[[p+v for v in ray] for ray in GG];groups+=GG;mod.append((GG,M))
        fuse=i>0 and r.randrange(2)
        if fuse:gl[-1]+=GG[0];gl.extend([g[:] for g in GG[1:]])
        else:gl.extend([g[:] for g in GG])
        p+=k;weights.extend(w)
    if len(gl)==1:return (0,0,0,0)
    for ray in gl:
        if len(ray)>1:big.append(set(ray)|{0})
    lines=lineas_completas(1+p,big);W=sum(weights[1:]);gp={v:i for i,g in enumerate(gl) for v in g};Y=0;yc={};xc={}
    for i,(rays,M) in enumerate(mod):
        size=sum(weights[v] for ray in rays for v in ray);X=W-Y-size
        marks.update((X+x,Y+y) for x,y in M)
        vprev=Y-1
        for ray in rays:
            for v in ray:vprev+=weights[v];yc[v]=vprev
        vprev=X-1
        for ray in reversed(rays):
            for v in ray:vprev+=weights[v];xc[v]=vprev
        for g,_ in mod[:i]:
            for src in (u for ray in g for u in ray):
                for dst in (u for ray in rays for u in ray):
                    if gp[src]!=gp[dst]:marks.add((xc[dst],yc[src]))
        Y+=size
    board=E([sum(weights[v] for v in group) for group in gl]);assert marks<=board
    dist={}
    for cell in sorted(board,key=sum,reverse=True):
        x,y=cell
        dist[cell]=0 if cell in marks else 1+min(dist[z] for z in ((x+1,y),(x,y+1)) if z in board)
    F=Counter()
    for line in lines:
        if 0 not in line:
            w=[weights[v] for v in line];F.update(sum(w)-2-x-y for x,y in E(w))
    assert Counter(dist.values())==F;D=sum(weights)-3;h=[0]*(D+1)
    for (x,y),d in dist.items():
        for k in range(x+y,D-d+1):h[k]+=1
    assert h==hgeo(lines,weights)
    return len(board),sum(h),len(groups)-len(gl),sum(len(rs)==1 for rs,_ in mod)
def main():
    r=Random(66642);a=[0]*4
    for _ in range(150):
        vals=check(r.randint(2,7),r);a=[u+v for u,v in zip(a,vals)]
    print('sitios, monomios, fronteras fusionadas, componentes de un rayo',a)
if __name__=='__main__':main()
