"""Los 2 pares duros de PG(2,8): T con toda masa final g, instrumentado."""
import json, sys
from algT import *
D = json.load(open('../pared/registros/caza_union_52_resisten.json'))
for caso in D:
    m, p = caso['m'], caso['p']
    R = completar(m, caso['R'])
    rayos, ext = perfil(m, R, p)
    E = demandas(ext)
    from collections import Counter
    print(f"== m={m} p={p} rayos={rayos} e={len(ext)} ext={sorted(Counter(ext).items(),reverse=True)} E={E}")
    for g in range(1, max(rayos)+1):
        k, js, Z = torre(rayos, g)
        log = []
        ok, mot = resolver(m, R, p, g, log=log, verif=('-v' in sys.argv))
        if mot == "torre imposible": continue
        real = g in rayos
        Dfin = log[-1].get('D') if log else 0
        print(f"g={g} {'real' if real else 'virtual'} k={k} huecos={Z} ok={ok} {mot or ''} rondas={len(log)} desperdicio={Dfin}")
        if '-r' in sys.argv:
            for r in log:
                print("   ", {kk: r[kk] for kk in r if kk in ('p','q','nlibres','oferta','demanda','pago','desp_regular','desp_salidas','D','reservas_antes','falla')})
