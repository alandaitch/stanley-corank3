"""Control auxiliar de la corrección de PIQ, §6. Python 3.10+."""
from itertools import product
from random import Random

rng = Random(30924)
local = viejas = 0
for b in range(81):
    for c in range(b+1):
        for e in (0,9):
            for r,t in product(range(2),repeat=2):
                if c<e or (r and (e or b%2==0 or b<3)) or (t and (e or c%2==0 or c<3)):
                    continue
                n,p = b-e-3*r,c-e-3*t
                assert min(n,p+2)>=p-3*(r>t)
                local += 1
                viejas += min(n,p+2)<p-(r>t)
print("Desigualdades locales",local,"de ellas fallaban antes",viejas)

perfiles = dos = 0
for W in range(25,122,2):
    N = (W+1)//2
    for _ in range(1000):
        # Dos a lo sumo de los cinco tramos tienen b impar.
        limites = [0]+sorted(rng.choices(range(N),k=4))+[N-1]
        b = [0]*N
        for j in reversed(range(5)):
            for i in reversed(range(limites[j],limites[j+1])):
                b[i] = b[i+1]+(b[i+1]-j)%2+2*rng.randrange(3)
        e = [0]*N
        x = rng.randrange(N)
        k = rng.choice((4,8))
        if x+k<N and all(z>=9 and z%2 for z in b[x:x+k]):
            e[x:x+k] = [9]*k
        beta = rng.randrange(N)
        r = [0]*N
        for i in range(N):
            if beta and not e[i] and b[i]>=3 and b[i]%2:
                r[i]=1
                beta-=1
        n = [v-y-3*t for v,y,t in zip(b,e,r)]
        I = [i for i in range(N-1) if e[i]==e[i+1]]
        d = sum(r[i]>r[i+1] for i in I)
        assert d<=2
        dos += d==2
        T = sum(min(n[i],n[i+1]+2)//4 for i in I)
        m = N-len(I)
        assert 8*T >= 2*sum(n)-2*m*b[0]-3*W-3
        perfiles += 1
print("Perfiles",perfiles,"de ellos con dos descensos",dos)
print("Sin discrepancias.")
