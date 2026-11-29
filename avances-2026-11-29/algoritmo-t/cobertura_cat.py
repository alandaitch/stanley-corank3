"""Cobertura de (B') y (B'') (Lema 25 genérico y Lema 28) en el catálogo, por par (S,p), con g real o virtual."""
import pickle, sys
from algT import completar, perfil
from crit import criterios
d = pickle.load(open('../../catalog3_10.pkl','rb'))
for m in [int(x) for x in sys.argv[1:]]:
    vistos = {}
    pares = 0; c = dict(Bp_mayor=0, Bp_real=0, Bpp_mayor=0, Bpp_real=0, Bpp_todo=0)
    for big in d[m]:
        if any(len(L)==m for L in big): continue
        R = completar(m, big)
        for p in range(m):
            rayos, ext = perfil(m,R,p)
            if len(rayos) < 2: continue
            key = (tuple(rayos), tuple(ext))
            if key not in vistos:
                res = [x for g in range(1, max(rayos)+1) if (x := criterios(rayos, ext, g))]
                vistos[key] = dict(
                    Bp_mayor=any(x['okBp'] for x in res if x['g']==max(rayos)),
                    Bp_real=any(x['okBp'] for x in res if x['g'] in rayos),
                    Bpp_mayor=any(x['okBpp'] for x in res if x['g']==max(rayos)),
                    Bpp_real=any(x['okBpp'] for x in res if x['g'] in rayos),
                    Bpp_todo=any(x['okBpp'] for x in res))
            pares += 1
            for kk in c: c[kk] += vistos[key][kk]
    print(f"m={m} pares={pares} perfiles={len(vistos)} " + " ".join(f"{a}={b}" for a,b in c.items()), flush=True)
