# Pilas P‴ de los perfiles de arcos con (B3) violada y n <= NMAX; h del perfil completo de rectas (plano proyectivo).
import sys, random
from rv_lib import *
NMAX=int(sys.argv[1]); ok=0; bad=0; gaps=[]
for q in (4,8,16):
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
                if n>NMAX: continue
                mo=[d]*(per*u0); me=[d]*(per*a0)+[d-1]*(per*(q+1-u0-a0))
                bO=len(mo); bE=len(me)
                res,msg=oe(x,K,mo,me); co,ce=res
                r=check_system(x,n,K,mo,me,co,ce,bO,bE)
                if r["B3"]: continue
                # h desde las masas por recta (etiquetas ficticias por recta; pesos correctos)
                W={}; NL=[]; cnt=[0]
                def P(w):
                    cnt[0]+=1; W[cnt[0]]=w; return cnt[0]
                Xp=[P(2) for _ in range(x)]
                L0=[P(1) for _ in range(u0)]+[P(2) for _ in range(a0)]
                NL.append(frozenset(L0))
                # rectas con etiquetas ficticias: reusar puntos de X por índice no importa para h_vector
                for _ in range(per*u0): NL.append(frozenset([L0[0]]+Xp[:d]))
                for _ in range(per*a0): NL.append(frozenset([L0[-1]]+Xp[:d]))
                for _ in range(per*(q+1-u0-a0)): NL.append(frozenset(Xp[:d]))
                h=h_vector(W,NL)
                for seed in range(1):
                    comps=build_pve(x,n,co,ce,bO,random.Random(seed))
                    v=verify(comps,[2]*x,h)
                    ok+=v[0]; bad+=not v[0]
                    if not v[0]: print("FALLA",q,d,u0,a0,v)
                gaps.append(bO-r["Pi"])
print("pilas ok",ok,"fallas",bad,"min bO-Pi",min(gaps) if gaps else None, "perfiles",len(gaps))
