# Cuadrangulo tipo Fano: R = 4 puntos, L = 3 puntos diagonales, sin libres. Busca pila (P1) por fuerza bruta.
import itertools
from revision_nrp_base import rectas
from revision_s6_lnlib import pila_existe
R=[('r',i) for i in range(4)]
fus={'D1':[(0,1),(2,3)],'D2':[(0,2),(1,3)],'D3':[(0,3),(1,2)]}
Lp={'D1':('L',0),'D2':('L',1),'D3':('L',2)}
pos={frozenset(p):Lp[d] for d,ps in fus.items() for p in ps}
lines=rectas(4,pos,list(Lp.values())); N=R+list(Lp.values())
def prueba(wr,wl):
    tot=0
    for perm in itertools.permutations([0,1,2]):
        a={R[i]:wr[i] for i in range(4)}
        for j,d in enumerate(['D1','D2','D3']): a[Lp[d]]=wl[perm[j]]
        ok=[s for s in itertools.permutations(R) if pila_existe(lines,N,a,s)]
        print(wr,"pesos diagonales",[wl[p] for p in perm],"sigmas con pila (P1):",len(ok))
prueba((6,3,2,1),(5,19,12))
print("control positivo (H2: dos pesados, uno de peso 1):")
prueba((6,3,2,1),(1,19,12))
