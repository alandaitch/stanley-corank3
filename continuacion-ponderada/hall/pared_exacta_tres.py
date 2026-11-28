"""Comprueba la pared prescrita en un núcleo pesado con tres livianos colineales."""
from paredes_cuatro import Board
from math import comb
from pathlib import Path

def main():
    ct=0;fail={};cases=0
    with Path(__file__).with_suffix('.cert').open('w') as out:
        for h in (3,4,5,6,7,8,10,12,14):
            goals={}
            for n in (h,h-1):
                for X in range(min(3*(n//3),comb(n,2)//3)+1):
                    c=(X+2)//3
                    for q in range(h*((h-1)//3)//4+1):
                        t=comb(h,2)//3-2*q
                        if t<X:continue
                        goals[q,c]=max(goals.get((q,c),-1),t)
            for (q,c),t in sorted(goals.items()):
                F={(3*i,h-3-3*i,0) for i in range(c)};I=Board(h,q,t);I.S.add(*[~b for v,b in I.x.items() if v[2]==0 and v not in F]);cases+=1
                if I.find(F):
                    print(h,q,c,t,format(I.pool[0],'x'),file=out,flush=True);ct+=1
                else:fail[h,q,c]=t
            print('h',h,'casos acumulados',cases,'testigos',ct,'sin solución',[k[1:] for k in fail if k[0]==h],flush=True)
if __name__=='__main__':main()
