"""Tres partes de tamaño tres frustran las seis permutaciones del certificado especificado."""
from itertools import permutations
from collections import Counter
from geometry import complete
from revision_simple import cadenas,ideal
W=9
Q=complete([{0,1,2},{3,4,5},{6,7,8}],range(W))
c,k=cadenas(W,Q,Counter())
E={(x,y) for z in (3,6) for x in range(W-z) for y in range(z)}
# La primera composición de Q lleva un ladrillo doble y seis unitarios.
# Para esta ejecución ordenamos el doble en primer lugar.
g=ideal(W,k,c,return_elements=True)
for a,b,v in permutations(range(3)):
    perdidos=sorted({(u[a],u[b]) for u in g if (u[a],u[b]) not in E})
    assert perdidos
    print((a,b,v),perdidos[0])
