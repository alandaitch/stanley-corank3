import json, sys
from algT import completar, perfil
from crit import criterios
for f in sys.argv[1:]:
    D = json.load(open(f))
    tot=0; cubBp=0; cubBpp=0; cubBpp_real=0; Tok=0
    for caso in D:
        m,p = caso['m'],caso['p']
        R = completar(m, caso['R'])
        rayos, ext = perfil(m,R,p)
        res=[c for g in range(1,max(rayos)+1) if (c:=criterios(rayos,ext,g))]
        tot+=1
        cubBp += any(c['okBp'] for c in res)
        cubBpp += any(c['okBpp'] for c in res)
        cubBpp_real += any(c['okBpp'] for c in res if c['g'] in rayos)
        Tok += any(c['T'] for c in res if c['g'] in rayos)
        if len(D)<=4:
            print(m, rayos)
            for c in res: print("   ", {x:c[x] for x in ('g','k','h','J','e','q1','W1','d1','E1','kappa','Bp','Bpp','hip','okBpp','T')}, 'real' if c['g'] in rayos else 'virtual')
    print(f"{f}: pares={tot} (B') con algún g={cubBp}  (B'') con algún g={cubBpp}  (B'') con g real={cubBpp_real}  T termina con g real={Tok}")
