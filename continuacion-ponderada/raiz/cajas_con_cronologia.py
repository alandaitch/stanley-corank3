"""Proyecta demandas de cada tabla de incidencia después de fijar dos primeros prefijos."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path

import numpy as np
from scipy.sparse import vstack,hstack,csr_matrix
from copy import copy
from cronologia_acoplada import history
from rectas_compatibles import alternatives,shared_cells
from particion_por_testigos import model

def constrained(s,rows,rhs):
    t=copy(s)
    t.A=vstack([s.A,csr_matrix(rows)],format='csr')
    t.b=np.r_[s.b,np.asarray(rhs,dtype=np.int64)]
    t.matrix=hstack([t.A,-np.ones((len(t.b),1))],format='csr')
    t.memo={}
    return t

def bounds(s,R,off):
    return ([-s.upper(-row)+u for row,u in zip(R,off)],
            [s.upper(row)+u for row,u in zip(R,off)])

def scenarios(s,J,k,K,e,c,groups):
    R=s.R
    off=[sum(max(0,g+2*m.bit_count()-i-1) for m,g in groups[1:]) for i in range(1,J+1)]
    D=[v-w for v,w in zip(R,R[1:])]
    diff=[v-w for v,w in zip(off,off[1:])]
    zero=0*R[0]
    if s.upper(zero)<0:return
    physical=k*K+comb(k,2)-e+1-c
    low,high=bounds(s,R,off)
    for q in range(1,J+1):
        if high[q-1]<k or (q<J and low[q]>=k):continue
        need=max(0,e+c-comb(J,2)+comb(J-q,2))
        if not need:yield s;return
        if need>k//2:continue
        rows=[-R[q-1]];rhs=[off[q-1]-k]
        if q<J:rows.append(R[q]);rhs.append(k-1-off[q])
        t=constrained(s,rows,rhs)
        if t.upper(zero)<0:continue
        l,h=bounds(t,R,off);minimum,maximum=bounds(t,D,diff)
        U=need+1+int(K-q-1>=2+sum(x>=k-J for x in h[q:]))
        intervals=[]
        for b in range(1,q+1):
            ok=history(k,K,J,U,q,l,h,physical,list(zip(minimum,maximum)),0,(q,b))
            if ok:intervals.append(ok)
        if not intervals:continue
        # La unión contiene toda cronología superviviente. Su envolvente sólo afloja restricciones.
        rows=[];rhs=[]
        for i,row in enumerate(R):
            lo=min(p[2][i] for p in intervals);hi=max(p[3][i] for p in intervals)
            if lo>l[i]:rows.append(-row);rhs.append(off[i]-lo)
            if hi<h[i]:rows.append(row);rhs.append(hi-off[i])
        t=constrained(t,rows,rhs) if rows else t
        if t.upper(zero)>=0:yield t

def project(s,J,groups):
    off=np.array([sum(2*m.bit_count()+g==w for m,g in groups[1:]) for w in range(3,J+3)])
    z=0*s.R[0];full=s.R+[z,z]
    F=np.stack([full[i]-2*full[i+1]+full[i+2] for i in range(J)])
    masses=np.arange(3,J+3)
    ans=[]
    for m in masses:
        small=masses<=m;large=masses>=m
        for v in (masses==m,small,small*(masses-2),small*(masses*(masses-1)//2-1),large,large*(masses-m+1)):
            row=v@F;offset=int(v@off)
            ans.extend((-s.upper(-row)+offset,s.upper(row)+offset))
    return ans

if __name__=='__main__':
    p=ArgumentParser();p.add_argument('src',type=Path);p.add_argument('J',type=int);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=9999)
    opt=p.parse_args();stats=Counter();seen=set()
    for line in opt.src.read_text().splitlines():
        if not line.startswith(f'r {opt.J} '):continue
        J,k,K,e,H=map(int,line.split()[1:])
        if e<=1:continue
        stats['tuplas']+=1
        if not opt.start<stats['tuplas']<=opt.end:continue
        for a,c in product(range(4),range(2)):
            for groups in alternatives(J,k,K,e,H,a,c):
                for cells in shared_cells(tuple(m for m,g in groups)):
                    s=model(J,k+K-6,K,e,H,c,groups,cells)
                    if s is None:continue
                    for t in scenarios(s,J,k,K,e,c,groups):
                        data=(J,k,K,e,c,*project(t,J,groups))
                        if data not in seen:
                            seen.add(data);print(*data,flush=True)
    print(dict(stats,cajas=len(seen)))
