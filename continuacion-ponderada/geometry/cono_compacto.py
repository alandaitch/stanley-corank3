"""Separación exacta, eligiendo pilas con pocos cortes ajenos a la dominancia."""
from functools import cache
from math import lcm
from fractions import Fraction
from pathlib import Path
from json import dumps
import z3
from rev_conjetura_b import filas,lineas,pleno,wgt,ventana,series

@cache
def dd(a,b):return all(i>=j for i,j in zip(series(a),series(b)))

def conviene(w):
    @cache
    def val(s):return sum(x for i,x in enumerate(w) if s>>i&1)
    @cache
    def ext(Z,prev,k):
        for p in range(13):
            if not(Z>>p&1):continue
            R=Z^(1<<p);last=any(R&~L==0 for L in lineas)
            for sup in filas(Z,p):
                bad=0
                if prev:
                    for b in sup:
                        if any(ventana(a,b,p) for a in prev):continue
                        if any(val(b)<=val(a)<=val(b)+w[p] for a in prev):bad+=1
                        else:bad=k+1
                        if bad>k:break
                if bad>k:continue
                if last:return ((p,sup),)
                ch=ext(R,sup,k-bad)
                if ch:return ((p,sup),)+ch
        return ()
    for k in range(8):
        sol=ext(pleno,(),k)
        if sol:return sol,k
    return (),-1

def main():
    x=z3.Reals(' '.join('x'+str(j) for j in range(13)))
    s=z3.Solver();s.set(timeout=9500)
    for a,b in zip(x,x[1:]):s.add(a>=b+1)
    s.add(x[-1]>=1)
    @cache
    def wt(mask):return z3.Sum([a for i,a in enumerate(x) if mask>>i&1])
    pruebas=[];total=0
    for i in range(1,1501):
        res=s.check()
        if res!=z3.sat:
            print('respuesta',res,'tras',len(pruebas),'pilas',flush=True);break
        model=s.model();rw=[Fraction(str(model[a])) for a in x];D=lcm(*(r.denominator for r in rw));w=[int(r*D) for r in rw]
        pile,k=conviene(w)
        if not pile:
            print('SIN PILA CON OCHO EXCEPCIONES',w,flush=True);break
        requisitos=[]
        for (_,prev),(p,cur) in zip(pile,pile[1:]):
            for b in cur:
                if any(ventana(a,b,p) for a in prev):continue
                requisitos.append(z3.Or(*[z3.And(wt(b)<=wt(a),wt(a)<=wt(b)+x[p]) for a in prev]))
        assert len(requisitos)==k
        s.add(z3.Not(z3.And(*requisitos)))
        pruebas.append(pile);total+=k
        if i<=10 or i%20==0:print('pila',i,'excepciones',k,'total',total,'pesos',w,flush=True)
    Path(__file__).with_suffix('.json').write_text(dumps(pruebas,separators=(',',':'))+'\n')
if __name__=='__main__':main()
