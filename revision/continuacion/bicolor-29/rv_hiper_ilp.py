# ¿Existe un sistema bicolor con (B3) para el hiperóvalo? ILP con a lo sumo NO cadenas impares.
import numpy as np, sys, random
from scipy.optimize import milp, LinearConstraint, Bounds
from rv_lib import check_system, build_pve, verify, h_vector
x,n,R=28,65,[189,126,63]
NO=int(sys.argv[1])
idx={}
for c in range(NO):
    for j in range(3):
        for s in range(1,x+1): idx[c,j,s]=len(idx)
N=len(idx); rows=[]; lo=[]; hi=[]
def add(coef,l,h):
    v=np.zeros(N)
    for k,a in coef: v[k]+=a
    rows.append(v); lo.append(l); hi.append(h)
for c in range(NO):
    add([(idx[c,0,1],1)],1,1)  # cadena existe
    for j in range(3):
        for s in range(1,x): add([(idx[c,j,s],1),(idx[c,j,s+1],-1)],0,np.inf)
    for j in range(2):
        for s in range(1,x): add([(idx[c,j+1,s],1),(idx[c,j,s+1],-1)],-np.inf,0)
        add([(idx[c,j+1,x],1),(idx[c,j,x],-1)],-np.inf,0)
for j in range(3):
    add([(idx[c,j,s],1) for c in range(NO) for s in range(1,x+1)],R[j],R[j])
for s in range(1,x+1):
    co=[(idx[c,j,s],2) for c in range(NO) for j in range(3)]+[(idx[c,0,s],1) for c in range(NO)]
    add(co,-np.inf,n-2*s)
A=np.array(rows)
res=milp(c=np.zeros(N),constraints=LinearConstraint(A,lo,hi),integrality=np.ones(N),bounds=Bounds(0,1),options={"time_limit":100})
print("NO",NO,res.status,res.message)
if res.x is not None:
    y=np.round(res.x).astype(int)
    co=[]
    for c in range(NO):
        ch=[sum(y[idx[c,j,s]] for s in range(1,x+1)) for j in range(3)]
        co.append([l for l in ch if l>0])
    print(co)
    r=check_system(x,n,9,[4]*63,[],co,[],63,0); print({k:v for k,v in r.items() if k!='A'})
    # pila del sistema hallado, con h del espacio real del hiperóvalo (perfil completo: 64 rectas de masa 9)
    W={}; NL=[]
    for i in range(28): W[('e',i)]=2
    for i in range(9): W[('u',i)]=1
    NL.append(frozenset(('u',i) for i in range(9)))
    for t in range(63): NL.append(frozenset([('u',0)]+[('e',i) for i in range(4)]))
    h=h_vector(W,NL)
    co=[[int(l) for l in ch] for ch in co]
    for seed in range(3):
        print("pila",verify(build_pve(x,n,co,[],63,random.Random(seed)),[2]*x,h))
