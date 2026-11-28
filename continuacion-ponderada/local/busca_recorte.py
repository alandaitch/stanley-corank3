"""Busca primero perfiles realizables pequeños, evitando repeticiones."""
from itertools import combinations
from random import Random
from recorte_ejes import check,lines

def main():
    rng=Random(9342171)
    for n in range(5,12):
        seen=set()
        for _ in range(2100):
            L=[]
            for i in range(20):
                k=rng.randrange(3,min(n,8))
                G=set(rng.sample(range(n-1),k))
                if len(G)<n-1 and all(len(G&H)<=1 for H in L):L.append(G)
            profile=tuple(sorted(map(len,L),reverse=True))
            if profile in seen:continue
            seen.add(profile)
            result=check(n,lines(n,L),n-1,2000,False)
            if result=='unsat':
                print('n',n,'p',n-1,'perfil',profile,'rectas',list(map(sorted,L)),flush=True)
                return
        print('n',n,'perfiles',len(seen),flush=True)
if __name__=='__main__':main()
