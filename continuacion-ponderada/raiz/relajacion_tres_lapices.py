"""Acota histogramas de tres lápices con certificados duales enteros de programación lineal."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb,isqrt
from pathlib import Path
from argparse import ArgumentParser
import numpy as np
from scipy.optimize import linprog

def C(n):return n*(n-1)//2
def ceil(n,d):return -(-n//d)

class System:
    def __init__(self, caps):
        self.caps=np.array(caps);self.rows=[];self.rhs=[]
    def le(self,co,ub):
        self.rows.append(np.array(co));self.rhs.append(ub)
    def eq(self,co,b):
        row=np.array(co);self.le(row,b);self.le(-row,-b)
    def dual(self,objective):
        # El último eje es una variable artificial positiva pagada por toda restricción.
        c=np.array(objective);A=np.array(self.rows);b=np.array(self.rhs)
        # Si ninguna distribución cumple A x<=b, este problema aún produce un dual.
        if not hasattr(self,'matrix') or self.matrix.shape[0]!=len(b):
            self.matrix=np.column_stack([A,-np.ones(len(b))])
        res=linprog(np.r_[-c,100000],A_ub=self.matrix,b_ub=b,
                    bounds=[(0,int(u)) for u in self.caps]+[(0,None)],method='highs')
        assert res.success,res.message
        den=4096;y=np.maximum(0,np.rint(-den*res.ineqlin.marginals).astype(np.int64))
        # Para x admisible, c·x ≤ y·b + Σ (c−yA)_i^+ U_i; todo es entero.
        # La aritmética de la certificación usa enteros Python, sin desbordes.
        yy=y.astype(object); bb=b.astype(object); AA=A.astype(object)
        cc=c.astype(object); caps=self.caps.astype(object)
        return int((yy@bb+np.maximum(0,den*cc-yy@AA)@caps)//den)

def setup(J,k,K,e,H,a,col):
    V=k+K-6;major=K-2*a
    if H<2:return
    if a==2 and col or a==3 and not col:return
    if major<0 or major>V or (not a and H!=K) or (a and H>J+2):return
    U=V-major
    if k-3+a<=4 or U<1:return
    deg=max(0,K-a-3);use=e-(not a)
    if use<deg or use*(J+1)<U*deg or use<major*max(0,ceil(U-(3-a)*(J-1),J+1)):return
    second=min(H,J+2)
    rows=[(0,g) for g in range(2,second+1)]
    for m in range(1,4):
        if (m==2 and col) or (m==3 and not col) or (m>1 and a==3):continue
        rows.extend((m,g) for g in range(max(0,2-m),J+3-2*m))
    caps=[use if m==0 else 3*V if m==1 else 3 for m,g in rows]
    s=System(caps);v=lambda fn:np.array([int(fn(m,g)) for m,g in rows])
    s.eq(v(lambda m,g:m==0),use)
    s.eq(v(lambda m,g:m*g),3*V-a*major)
    s.eq(v(lambda m,g:C(m)),3-C(a))
    s.eq(v(lambda m,g:C(g)),C(V)-C(major))
    s.le(v(lambda m,g:-m*(g>0)), -(3*H-a*(major>0)))
    if a:s.le(v(lambda m,g:-(m==0 and g==H)),-1)
    s.le(v(lambda m,g:-(2*m+g==J+2)),-1)
    Imax=min(H+second*(e-1),(V+isqrt(V*V+4*V*e*(e-1)))//2)
    Imin=max(H+2*(e-1),H+e-1+max(0,H-3)*(V-H))
    incidence=v(lambda m,g:g*(m==0))
    s.le(incidence,Imax-K*(not a));s.le(-incidence,-Imin+K*(not a))
    R=[v(lambda m,g:max(0,g+2*m-i-1)) for i in range(1,J+1)]
    D=[v(lambda m,g:g+2*m>=i+2) for i in range(1,J+1)]
    return s,R,D

def nested(k,need,T,D,prefix):
    U=[0]
    for j in range(1,len(D)+1):
        good=[]
        for x in range(T+1):
            d=x-1
            for m in range(1,j+1):
                if d<=U[m-1]:continue
                paid=sum(max(1,2*t+sum(max(0,t-b) for b in U[1:])-m) for t in range(U[m-1]+1,d+1))
                available=sum(D[m-1:j])
                if m==1:available=min(available,prefix[j-1])
                if paid+(j-m+1)*max(need-x,0)>available:break
            else:good.append(x)
        U.append(max(good))
        if (j+2)*need>k+sum(U):return False
    return U[-1]>=need

def run(J,k,K,e,H,opts):
    if not H:return True
    for a in range(4):
        for col in [False,True]:
            obj=setup(J,k,K,e,H,a,col)
            if obj is None:continue
            s,R,D=obj
            if s.dual(np.zeros_like(R[0]))<0:continue
            qmax=0;upperR=[]
            for i,r in enumerate(R,1):
                upperR.append(s.dual(r))
                if upperR[-1]>=k:qmax=i
            if not qmax:continue
            def attempt(lo,hi):
                need=max(0,e+col-C(J)+C(J-hi))
                if s.dual(np.zeros_like(R[0]))<0:return False
                if not need:return True
                gap=[s.dual(v) for v in D]
                agg=[s.dual(sum(D[:i])) for i in range(1,J+1)]
                if min(gap+agg)<0:return False
                T=k//2;debt=0
                for j,g in enumerate(agg,1):
                    debt+=1+isqrt(g);T=min(T,(k+debt)//(j+2))
                return T>=need and nested(k,need,T,gap,agg)
            if not opts.branch:
                if attempt(1,qmax):return True
            else:
                for q in reversed(range(1,qmax+1)):
                    s.le(-R[q-1],-k)
                    if q<J:s.le(R[q],k-1)
                    found=attempt(q,q)
                    for _ in range(1+(q<J)):s.rows.pop();s.rhs.pop()
                    if hasattr(s,'matrix'):del s.matrix
                    if found:return True
    return False

def main():
    p=ArgumentParser();p.add_argument('file',type=Path);p.add_argument('minJ',type=int);p.add_argument('maxJ',type=int)
    p.add_argument('--branch',action='store_true');p.add_argument('--show',action='store_true');opts=p.parse_args()
    for j in range(opts.minJ,opts.maxJ+1):
        states=0;surv=[]
        for line in opts.file.read_text().splitlines():
            _,J,k,K,e,H=line.split();J,k,K,e,H=map(int,[J,k,K,e,H])
            if J!=j:continue
            states+=1
            if run(J,k,K,e,H,opts):
                surv.append((k,K,e,H))
                if opts.show:print('r',J,k,K,e,H,flush=True)
        print('J',j,'alturas originales',states,'restantes',len(surv),'V máximo',max((k+K-6 for k,K,e,H in surv),default=0),flush=True)
if __name__=='__main__':main()
