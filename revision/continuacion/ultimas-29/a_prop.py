# Control de A', C y B sobre todos los certificados de geometrias de 4 puntos (codigo propio).
import itertools, time, sys
from itertools import combinations, product, permutations
from a_contra import hvec, H
t0=time.time()
def closure_lines(m, lines):
    return lines
geoms={'U34':(4,[{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}]),
       'casihaz':(4,[{0,1,2},{0,3},{1,3},{2,3}])}
def ext_lines(m,lines,Lprev):
    # punto nuevo e=m sobre las rectas Lprev (disjuntas); resto rectas de 2
    new=[]
    for L in lines:
        new.append(L|{m} if L in Lprev else set(L))
    cov=set().union(*Lprev) if Lprev else set()
    for p in range(m):
        if p not in cov: new.append({p,m})
    return new
stats=dict(casos=0,coinc=0,critV=0,critF=0,C=0,Cok=0,B=0,Bok=0)
for name,(m,lines) in geoms.items():
  for a in product([1,2,3],repeat=m):
    n=sum(a)
    if n>7 or n<4: continue
    h=hvec(list(a),lines)
    mons=[t for t in product(range(n-2),repeat=3) if sum(t)==n-3]
    top=h[n-3]
    certs=[T for T in combinations(mons,top) if H(T,n-3)==h]
    for Lprev in [[]]+[[L] for L in lines]:
      if Lprev and sum(a[p] for p in Lprev[0])!=2 and True:
          # B solo pide w(L)=2; probamos A' general tambien
          pass
      nl=ext_lines(m,lines,Lprev)
      hn=hvec(list(a)+[1],nl)
      classes=[sorted(Lprev[0])] if Lprev else []
      cov=set(Lprev[0]) if Lprev else set()
      classes+= [[p] for p in range(m) if p not in cov]
      for T in certs:
        G=set()
        for t in T:
            for u in product(*[range(c+1) for c in t]): G.add(u)
        for pi in permutations(range(len(classes))):
          w=[sum(a[p] for p in classes[i]) for i in pi]
          A=[0]
          for x in w: A.append(A[-1]+x)
          new=[(A[k]-1,n-A[k]-1,0) for k in range(1,len(w))]
          Tp=[(t[0],t[1],t[2]+1) for t in T]+new
          valid = len(set(Tp))==len(Tp) and H(Tp,n-2)==hn
          crit = all((A[k-1],n-A[k],0) not in G for k in range(1,len(w)+1) if w[k-1]>=3)
          stats['casos']+=1; stats['coinc']+= (valid==crit)
          stats['critV' if crit else 'critF']+=1
          if Lprev and sum(a[p] for p in Lprev[0])==2 and max([a[p] for p in range(m) if p not in cov]+[0])<=2:
              stats['B']+=1; stats['Bok']+=valid
          if valid:
            for k in (1,2):
              hk=hvec(list(a)+[1+k],nl)
              Tk=[(t[0],t[1],t[2]+k) for t in Tp]
              stats['C']+=1; stats['Cok']+= H(Tk,n-2+k)==hk
    if time.time()-t0>150: break
print(stats, round(time.time()-t0),'s')
