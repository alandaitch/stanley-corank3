"""Audita las secantes mediante coordenadas afines sobre el plano X+2Y+4Z=1."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter

def main():
    points=[]
    for x,y,z in product(range(2),repeat=3):
        d=x+2*y+4*z
        if d:points.append((F(x,d),F(y,d)))
    classes={}
    for i,j in combinations(range(7),2):
        (x,y),(v,w)=points[i],points[j]
        slope=None if v==x else (w-y)/(v-x)
        intercept=x if slope is None else y-slope*x
        classes.setdefault((slope,intercept),set()).update((i,j))
    assert len({s for s,_ in classes})==len(classes)==9
    lengths=Counter(map(len,classes.values()));assert lengths=={3:6,2:3}
    # Las secantes paralelas corresponden al mismo punto al infinito.
    parts=set(permutations((2,1,0,0,0,0,0)))
    first={s[0] for s in parts if s[-1]==0 and
           all(abs(a-b)<=1 for a,b in zip(s,s[1:]))}
    assert first=={2}
    print('Puntos afines',len(points),'direcciones',len(classes),'longitudes',dict(lengths),
          'demanda forzada',lengths[3]*min(first),'plazas',len(points)-1)
if __name__=='__main__':main()
