"""Familia de rayos sección 12 (TD(s,g) con exteriores aisladas), incluido el caso de 758 puntos."""
import sys
sys.path.insert(0, '../rayos')
from hueco_td import construir
import hueco
from algT import completar, perfil
from crit import criterios
casos = [(7,3,4,0),(11,3,7,0),(13,3,8,0),(17,3,13,0),('d',13,7,4),('d',17,11,4),('d',29,22,4),(37,20,14,3)]
for (g,s,c1,c2) in casos:
    m, R = hueco.construir_doble(s,c1,c2=c2) if g=='d' else construir(g,s,c1,c2)
    R = completar(m, R)
    rayos, ext = perfil(m, R, 0)
    res=[c for gg in sorted(set(rayos)|set(range(1,max(rayos)+1))) if (c:=criterios(rayos,ext,gg))]
    best=min(res,key=lambda c:c['Bpp']-c['e'])
    real=[c for c in res if c['g'] in rayos]
    br=min(real,key=lambda c:c['Bpp']-c['e'])
    print(f"m={m} (g,s,c1,c2)={(g,s,c1,c2)} e={best['e']} | g real {br['g']}: B'={br['Bp']} B''={br['Bpp']} hip={br['hip']} T={br['T']} | mejor g={best['g']}: B''={best['Bpp']} hip={best['hip']} ok={best['okBpp']}", flush=True)
