# Perfiles de arcos maximales de grado d en PG(2,q), q par: OE propio, (B3), (B3*), (F4), (B2), (B4). Sólo perfil numérico.
import sys
from rv_lib import oe, check_system, Rvec
tot=0; f4=0; b3=0; b3s=0; fail=0; nEbad=0; other=0; mx=[]
for q in (4,8,16,32):
    for d in [d for d in range(2,q) if q%d==0]:
        x=q*(d-1)+d; per=x//d
        for u0 in range(0,q+2):
            for a0 in range(0,q+2-u0):
                K=u0+2*a0
                if K<3 or u0+a0<2: continue
                masses=[]
                if u0: masses.append(2*d+1)
                if a0: masses.append(2*d+2)
                if u0+a0<q+1: masses.append(2*d)
                if K<max(masses): continue
                n=K+2*x
                mo=[d]*(per*u0); me=[d]*(per*a0)+[d-1]*(per*(q+1-u0-a0))
                if sum(n-2*s for s in range(1,x+1))!=sum(m*m for m in mo)+sum(m*(m+1) for m in me): other+=1; continue
                bO=len(mo); bE=len(me)
                tot+=1
                res,msg=oe(x,K,mo,me)
                if res is None: fail+=1; print("OE falla",q,d,u0,a0); continue
                co,ce=res
                r=check_system(x,n,K,mo,me,co,ce,bO,bE)
                f4+=len(co)>u0; b3+=not r["B3"]; b3s+=not r["B3s"]; nEbad+=r["nE"]>bE
                if not(r["B1"] and r["B2"] and r["B4"]): print("B124 no",q,d,u0,a0)
print(dict(perfiles=tot,oe_falla=fail,F4_falla=f4,B3_falla=b3,B3s_falla=b3s,nE_gt_bE=nEbad,A_no=other))
