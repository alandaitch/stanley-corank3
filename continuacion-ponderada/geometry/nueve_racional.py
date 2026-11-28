"""Realización racional del contraejemplo de nueve clases para el orden prescrito."""
from itertools import combinations

def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

V=((1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,1,1),
   (1,-1,0),(0,1,1),(1,0,1),(1,1,2))
F=[{5,6,7,8},{0,1,2,5},{0,4,6},{1,3,6},{0,3,7},{1,4,7},{2,3,4,8}]
valores={det(V[i],V[j],V[k]) for i,j,k in combinations(range(9),3)}
print('Determinantes distintos',sorted(valores))
assert valores=={-4,-2,-1,0,1,2}
for char in (0,3,5):
    counts=[0,0]
    for i,j,k in combinations(range(9),3):
        d=det(V[i],V[j],V[k]);z=not(d%char if char else d)
        assert z==any({i,j,k}<=L for L in F)
        counts[z]+=1
    print('característica',char,'independientes',counts[0],'dependientes',counts[1])
print('Columnas:',V)
