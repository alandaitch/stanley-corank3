from seis_dos_ordenes import *
def run(mode,goal):
    dis=[g for g in combinations(range(15),3) if len(set(sum((ALL[t] for t in g),())))==9 or (len(sys.argv)>1 and sys.argv[1]=="cuatro" and all(3 in ALL[t] for t in g))]
    missing=dict.fromkeys(dis,FULL)
    for pi in permutations(range(6)):
        if pi[0]!=5:continue
        if mode=='sale' and pi[-1]>goal:continue
        P=[sum(1<<i for i in pi[:k]) for k in range(7)]
        for v in admissible():
            tau=tuple(pi[i] for i in v)
            if mode=='sale' and tau[-1]!=goal:continue
            if mode=='nido' and not(tau[-1]==4 and any(pi[j-1]>=goal and tau[j]>=goal and set(pi[:j])==set(tau[:j]) for j in (2,4))):continue
            T=[sum(1<<i for i in tau[:k]) for k in range(7)]
            tests=[tuple((P[k],T[k]) for k in (2,4)),tuple((P[k],P[k-1]|(1<<tau[-1])) for k in (2,4)),
                   tuple((T[k+1]^(1<<pi[0]),T[k]) for k in (2,4))]
            opts=[[wall(g,t) for g in ALL] for t in tests]
            for g,bits in list(missing.items()):
                for x,y,z in permutations(g):bits &=~(opts[0][x]&opts[1][y]&opts[2][z])
                if bits:missing[g]=bits
                else:del missing[g]
    print(mode,goal,'fallan',sum(bits.bit_count() for bits in missing.values()),'de',len(dis)*286,'ternas',len(missing),flush=True)
    return missing
if __name__=='__main__':
    for q in (1,2,3):run('sale',q);run('nido',q)
