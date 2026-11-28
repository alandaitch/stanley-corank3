"""Certificación del cubrimiento sin solver lógico. Cada hoja usa sumas enteras."""
from functools import cache
from fractions import Fraction
from itertools import product
from math import gcd,lcm
from json import loads,dumps
from pathlib import Path
from rev_conjetura_b import filas,lineas,pleno,wgt,series

def rf(part):return tuple(-e for e in part)
def opciones(x):
    Z=pleno;prev=[];c1=[]
    for p,row in x:
        row=tuple(row)
        assert row in filas(Z,p)
        Z^=1<<p
        if prev:
            bad=[]
            for b in row:
                opciones=[]
                for a in prev:
                    v=tuple(u-o for u,o in zip(series(a),series(b)))
                    zz=tuple(int(i>=p)-t for i,t in enumerate(v))
                    if any(max(f)<=0 and min(f)<0 for f in (v,zz)):continue
                    cond=tuple(f for f in (v,zz) if min(f)<0)
                    opciones.append(cond)
                if () in opciones:continue
                bad.extend(tuple(z) for z in product(*opciones))
            c1.append(bad)
        prev=row
    assert any(Z&~L==0 for L in lineas)
    return [j for b in c1 for j in b]

def hojas(cand):
    todo=set()
    for c in product(*cand):
        todo.add(tuple(sorted({u for clause in c for u in clause})))
    return sorted(todo)

def calcula_cert(rows):
    from scipy.optimize import linprog
    # Normalizamos a uno los multiplicadores del certificado de incompatibilidad.
    mat=[[-r[j] for r in rows] for j in range(13)]
    sol=linprog([0]*len(rows),A_ub=mat,b_ub=[0]*13,A_eq=[[1]*len(rows)],b_eq=[1],bounds=(0,None))
    assert sol.success
    frac=[Fraction(float(x)).limit_denominator(100000) for x in sol.x]
    den=lcm(*(x.denominator for x in frac))
    coeff=[int(x*den) for x in frac]
    return [i for i,a in enumerate(coeff) for _ in range(a)]


def main():
    import sys
    samples=loads(Path(__file__).with_name('cono_compacto.json').read_text())
    hojaslista=hojas([opciones(s) for s in samples])
    target=Path(__file__).with_name('cono_farkas.json')
    emit='--construir' in sys.argv
    if emit:cert=[calcula_cert(rows) for rows in hojaslista];target.write_text(dumps(cert,separators=(',',':'))+'\n')
    else:cert=loads(target.read_text())
    assert len(cert)==len(hojaslista)
    for rows,cs in zip(hojaslista,cert):
        assert cs and all(0<=i<len(rows) for i in cs)
        assert all(sum(rows[i][j] for i in cs)>=0 for j in range(13))
    print('pilas',len(samples),'hojas',len(cert),'máximo de sumandos certificados',max(map(len,cert)))
if __name__=='__main__':main()
