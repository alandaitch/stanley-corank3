"""Verifica por divisores los ideales, y comprueba que cubren todos los registros pendientes."""
from collections import Counter
from math import comb
from pathlib import Path
from sys import argv

BASE=Path(__file__).resolve().parent

def expected(W,K,ns):
    def B(d):return comb(d+2,2) if d>=0 else 0
    return [B(d)-B(d-W+K)-sum(v*B(d-W+m) for m,v in enumerate(ns,3))
            for d in range(W-2)]

def load_pending(path):
    return {tuple(map(int,line.split()[1:])) for line in path.read_text().splitlines()
            if line.startswith('f ')}

def verify(J,candidates,cert):
    profiles=load_pending(candidates);done=set();total=0
    for line in cert.read_text().splitlines():
        record,word=line.split('|');tag,*data=record.split()
        if tag!='ok':raise ValueError('Falta el certificado')
        args=tuple(map(int,data));j,k,K,e,col,*ns=args; W=k+K
        if j!=J or len(ns)!=j or args in done:raise ValueError('Perfil inválido')
        apices=[tuple(map(int,term.split(','))) for term in word.split()]
        if not apices or len(set(apices))!=len(apices):raise ValueError('Ápices vacíos o repetidos')
        if any(len(v)!=3 or min(v)<0 or sum(v)!=W-3 for v in apices):raise ValueError('Grado incorrecto')
        ideal={(i,j,h) for x,y,z in apices for i in range(x+1) for j in range(y+1) for h in range(z+1)}
        degree=Counter(map(sum,ideal))
        if [degree[d] for d in range(W-2)]!=expected(W,K,ns):raise ValueError('Vector incorrecto')
        done.add(args);total+=len(ideal)
    if profiles!=done:raise ValueError('Diferencias entre pendientes y certificados')
    print('J',J,'ideales',len(done),'monomios',total)
if __name__=='__main__':
    if len(argv)==4:verify(int(argv[1]),Path(argv[2]),Path(argv[3]))
    else:
        for j in (4,5,6):verify(j,BASE/f'anticipadas_{j}_2.dat',BASE/f'ideales_directos_bruto_{j}.dat')
