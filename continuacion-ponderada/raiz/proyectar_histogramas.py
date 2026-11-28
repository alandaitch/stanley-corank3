"""Acota cantidades, áreas y sumas parciales en el cono de incidencias."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from itertools import product
import numpy as np
from rectas_compatibles import alternatives,shared_cells,restrict
from relajacion_tres_lapices import setup
from particion_por_testigos import model
from math import comb

def project(J,k,K,e,H,a,c,groups,usecells):
    if usecells:
        bank=(model(J,k+K-6,K,e,H,c,groups,cells) for cells in shared_cells(tuple(m for m,g in groups)))
        off=np.array([sum(2*m.bit_count()+g==w for m,g in groups[1:]) for w in range(3,J+3)])
    else:
        fam=setup(J,k,K,e,H,a,c)
        if not fam:return
        s,R,_=fam;restrict(J,k,K,e,H,a,c,s,groups)
        s.R=R;s.upper=s.dual;bank=[s];off=np.zeros(J,dtype=int)
    for s in bank:
        if s is None:continue
        z=np.zeros_like(s.R[0])
        if s.upper(z)<0:continue
        full=s.R+[z,z]
        F=np.stack([full[i]-2*full[i+1]+full[i+2] for i in range(J)])
        masses=np.arange(3,J+3)
        info=[]
        for m in masses:
            slot=masses==m;small=masses<=m;large=masses>=m
            vs=(slot,small,small*(masses-2),small*(masses*(masses-1)//2-1),
                large,large*(masses-m+1))
            for v in vs:
                row=v@F;offset=int(v@off)
                info.extend((-s.upper(-row)+offset,s.upper(row)+offset))
        yield tuple(info)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('src',type=Path);p.add_argument('J',type=int);p.add_argument('--minv',type=int,default=0);p.add_argument('--maxv',type=int,default=1000);p.add_argument('--simple',action='store_true');p.add_argument('--inicio',type=int,default=0);p.add_argument('--fin',type=int,default=999999);opt=p.parse_args();stats=Counter();seen=set()
    for line in opt.src.read_text().splitlines():
        if not line.startswith(f'r {opt.J} '):continue
        J,k,K,e,H=map(int,line.split()[1:])
        if not opt.minv<=k+K-6<=opt.maxv or e<=1:continue
        stats['numero']+=1
        if not opt.inicio<stats['numero']<=opt.fin:continue
        for a,c in product(range(4),range(2)):
            for g in alternatives(J,k,K,e,H,a,c):
                for inf in project(J,k,K,e,H,a,c,g,not opt.simple):
                    data=(J,k,K,e,c,*inf)
                    if data in seen:continue
                    seen.add(data);print(*data,flush=True);stats['cajas']+=1
    print(dict(stats))
