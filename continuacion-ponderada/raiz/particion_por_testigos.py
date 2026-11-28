"""Relajación de incidencia por grupos de puntos determinados por dos o tres rectas."""
from collections import Counter
from functools import cache
from itertools import combinations
from argparse import ArgumentParser
from pathlib import Path
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
from rectas_compatibles import alternatives,shared_cells
from grados_sin_dobles import ceiling,pairs
from coste_cronologico import ida_y_vuelta
from relajacion_tres_lapices import C

class Incidence:
    def __init__(self,rows,rhs,caps,types,J):
        self.A=csr_matrix(np.asarray(rows,dtype=np.int64))
        self.b=np.asarray(rhs,dtype=np.int64)
        self.caps=np.asarray(caps,dtype=np.int64)
        self.matrix=hstack([self.A,-np.ones((len(rhs),1))],format='csr')
        self.R=[np.array([max(0,g+2*m-i-1) for m,g in types]+[0]*(len(caps)-len(types)),dtype=np.int64) for i in range(1,J+1)]
        self.memo={}
    def upper(self,c):
        key=c.tobytes()
        if key in self.memo:return self.memo[key]
        res=linprog(np.r_[-c,100000],A_ub=self.matrix,b_ub=self.b,bounds=[(0,float(v)) for v in self.caps]+[(0,None)],method='highs')
        assert res.success
        den=4096;y=np.maximum(0,np.rint(-den*res.ineqlin.marginals).astype(np.int64))
        # Cuando la magnitud no entra holgadamente en 64 bits, cambiamos a enteros Python.
        bound=lambda z:max((abs(int(v)) for v in z),default=0)
        Q=bound(y)*(sum(abs(int(v)) for v in self.b)+bound(self.A.data)*len(y)*sum(map(int,self.caps)))+den*bound(c)*sum(map(int,self.caps))
        if Q<2**62:
            exact=(y@self.b+np.maximum(den*c-y@self.A,0)@self.caps)//den
        else:
            u=y.astype(object);b=self.b.astype(object);cc=c.astype(object)
            exact=(u@b+np.maximum(den*cc-u@self.A.toarray().astype(object),0)@self.caps.astype(object))//den
        self.memo[key]=int(exact);return int(exact)


def model(J,V,K,e,H,col,groups,intersects,extra=True):
    t=len(groups);idx=range(t)
    # Cada celda tiene cardinalidad, multiplicidad individual y máscara de rectas testigo.
    cells=[(1,1,sub) for sub in intersects]
    for i,(m,g) in enumerate(groups):
        w=g-sum(bool(s>>i&1) for s in intersects)
        if w<0:return
        if w:cells.append((w,1,1<<i))
    outside=V-sum(v for v,m,s in cells)
    if outside<0:return
    cells=[(outside,1,0)]+cells
    for q in range(3):
        cells.append((1,2,sum(1<<i for i,(m,g) in enumerate(groups) if m>>q&1)))
    N=len(cells)
    vectors=[];types=[];masks=[]
    def pick(i,occupied,taken,marks,units):
        if i==N:
            if (marks==2 and col) or (marks==3 and not col):return
            top=J+2-2*marks if marks else min(H,J+2)
            for count in range(max(0,2-marks-units),min(outside,top-units)+1):
                vectors.append((count,)+tuple(taken));types.append((marks,units+count))
            return
        v,w,sm=cells[i]
        pick(i+1,occupied,taken+[0],marks,units)
        if occupied&sm:return
        pick(i+1,occupied|sm,taken+[1],marks+(w==2),units+(w==1))
    pick(1,0,[],0,0)
    if not types:return
    matrix=np.array(vectors,dtype=np.int64).T
    pure=np.array([int(m==0) for m,g in types],dtype=np.int64)
    large=[d for d,(v,w,s) in enumerate(cells) if w==1 and v>0]
    nvar=len(types);na=len(large) if extra else 0
    rows=[];rhs=[]
    def le(co,h):
        rows.append(np.concatenate((co,np.zeros(na,dtype=int))) if len(co)==nvar else co)
        rhs.append(int(h))
    def eq(row,h):
        le(row,h);le(-row,-h)
    qpure=e-sum(m==0 for m,g in groups);eq(pure,qpure)
    caps=np.array([qpure if m==0 else (3*V+3 if m==1 else 3) for m,g in types])
    if min(caps)<0:return
    for i,(mi,_,si) in enumerate(cells):
        for j,(mj,_,sj) in enumerate(cells[:i+1]):
            already=bool(si&sj)
            target=(pairs(mi) if i==j else mi*mj)*(not already)
            row=(matrix[i]*(matrix[i]-1)//2 if i==j else matrix[i]*matrix[j])
            if np.any(row):
                eq(row,target)
                positive=row>0;caps[positive]=np.minimum(caps[positive],target//row[positive])
            elif target:return
    if extra:
        for u,d in enumerate(large):
            v,_,sm=cells[d]
            on=[i for i in idx if sm>>i&1]
            r=sum(groups[i][0].bit_count() for i in on)
            incident=sum(not groups[i][0] for i in on)
            left=V-1-sum(groups[i][1]-1 for i in on)-(3-r)*max(0,J-1)
            lower=incident+ceiling(max(left,0),max(1,H-1))
            lower=max([lower]+[g+mask.bit_count()-3 for i,(mask,g) in enumerate(groups) if i not in on])
            total=matrix[d]*pure
            le(-total,-v*(lower-incident))
            # Tangentes enteras al costo convexo de parejas por celda.
            # Sólo usamos las cercanas al grado mínimo y al promedio del dual.
            for slope in range(max(0,lower-1), min(e,lower+8)+1):
                unit=np.zeros(na,dtype=int);unit[u]=-1
                le(np.r_[total*slope,unit],v*(pairs(slope+1)-slope*incident))
        le(np.r_[np.zeros(nvar,dtype=int),np.ones(na,dtype=int)],pairs(e))
    # Cada punto que ve dos extremos por líneas puras de grilla determina dos
    # imágenes distintas en el lado opuesto, distintas para todos esos puntos.
    if groups[0][0].bit_count()==groups[1][0].bit_count()==2:
        g,h=groups[0][1],groups[1][1];Y=V-g-h
        subsets=[np.array([sum(v[j] for j,(size,w,sm) in enumerate(cells) if w==1 and sm&(1<<i))
                           for v in vectors]) for i in (0,1)]
        for side,opp,nanchors,width in ((0,1,g,h),(1,0,h,g)):
            gap=Y-width*(width-1)
            if gap<=0 or nanchors<2:continue
            # Esta pureza excluye a las dos testigos dobles; la tercera sí puede ser una extra.
            off=((subsets[side]>0)&(subsets[opp]==0))*pure
            fixed_off=0
            for i,(dm,units) in enumerate(groups[2:],2):
                if dm:continue
                touches=[sum(size for size,w,sm in cells if w==1 and sm>>i&1 and sm>>j&1) for j in (side,opp)]
                fixed_off+=touches[0]>0 and touches[1]==0
            blocker=(subsets[side]>0)*np.array([m==1 for m,g0 in types])
            for cap,allow in (((gap-1)//2,1),(gap-1-(J-1),int(e-g*h>=nanchors-1))):
                if cap<0:continue
                few=blocker*np.array([u-1<=cap for _,u in types])
                le(few-off,allow+fixed_off)
    answer=Incidence(rows,rhs,list(caps)+[pairs(e)]*na,types,J)
    answer.vectors=vectors;answer.cells=cells;answer.large=large
    return answer


def possible(J,k,K,e,H,stats,chrono):
    if not H:return True
    V=k+K-6
    for a in range(4):
        for col in (0,1):
            for groups in alternatives(J,k,K,e,H,a,col):
                for cells in shared_cells(tuple(m for m,g in groups)):
                    s=model(J,V,K,e,H,col,groups,cells)
                    if s is None:continue
                    stats['tablas']+=1;zero=np.zeros_like(s.R[0])
                    if s.upper(zero)<0:continue
                    stats['tablas_admisibles']+=1
                    if not chrono:return True
                    offset=[sum(max(0,g+2*m.bit_count()-i-1) for m,g in groups[1:]) for i in range(1,J+1)]
                    hi=[s.upper(x)+u for x,u in zip(s.R,offset)]
                    lo=[-s.upper(-x)+u for x,u in zip(s.R,offset)]
                    for q in range(1,J+1):
                        if hi[q-1]<k or (q<J and lo[q]>=k):continue
                        need=max(0,e+col-C(J)+C(J-q))
                        if not need:return True
                        high=sum(x>=k-J for x in hi[q:])
                        prefix=1+int(K-q-1>=high+2)
                        if need<=k//2 and ida_y_vuelta(k,K,J,prefix+need,lo,hi):
                            return True
    return False

if __name__=='__main__':
    p=ArgumentParser();p.add_argument('tabla',type=Path);p.add_argument('jmin',type=int);p.add_argument('jmax',type=int);p.add_argument('--minv',type=int,default=0);p.add_argument('--cronologia',action='store_true')
    opt=p.parse_args();stats=Counter()
    for line in opt.tabla.read_text().splitlines():
        w=line.split()
        if len(w)!=6 or w[0]!='r':continue
        J,k,K,e,H=map(int,w[1:])
        if not opt.jmin<=J<=opt.jmax or k+K-6<opt.minv:continue
        stats['escenarios']+=1
        if possible(J,k,K,e,H,stats,opt.cronologia):
            print(line,flush=True);stats['residuales']+=1
    print(dict(stats))
