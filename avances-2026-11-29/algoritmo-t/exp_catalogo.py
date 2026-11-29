"""T en el catálogo: todo (S,p), toda masa final g (real y virtual), ideales a=1,2,3."""
import pickle, sys, time
from algT import *
d = pickle.load(open('../../catalog3_10.pkl','rb'))
ms = [int(sys.argv[1])]
parte, partes = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
for m in ms:
    t0=time.time()
    pares=0; sin_real=0; sin_nada=0; fallas_real=0; fallas_virt=0; ok_real=0; ok_virt=0; err=[]
    for ib, big in enumerate(d[m]):
        if ib % partes != parte: continue
        if any(len(L)==m for L in big): continue
        R = completar(m, big)
        for p in range(m):
            rayos,_ = perfil(m,R,p)
            if len(rayos)<2: continue
            pares+=1
            reales=set(rayos); algun_real=False; algun=False
            for g in range(1,max(rayos)+1):
                ok,mot = resolver(m,R,p,g)
                if mot and mot.startswith('a='): err.append((m,big,p,g,mot))
                if mot=="torre imposible": continue
                if g in reales:
                    if ok: ok_real+=1; algun_real=True
                    else: fallas_real+=1
                else:
                    if ok: ok_virt+=1
                    else: fallas_virt+=1
                algun |= ok
            sin_real += not algun_real; sin_nada += not algun
    print(f"m={m} parte={parte}/{partes} pares={pares} g_real_ok={ok_real} g_real_falla={fallas_real} "
          f"g_virtual_ok={ok_virt} g_virtual_falla={fallas_virt} "
          f"pares_sin_g_real={sin_real} pares_sin_ningun_g={sin_nada} "
          f"errores_verif={len(err)} t={time.time()-t0:.0f}s", flush=True)
    for e in err[:5]: print("  ", e)
