# Junta los minimos por esquema con sus inversas; compara con la fuerza bruta y con la lista del autor.
import re,sys
def lee(f): return [l.strip() for l in open(f) if l.strip() and not l.startswith('#')]
def tok(s): return re.findall(r'\[..\]|.',s)
O='0a1b2e3f4g'
def nor(s): return ''.join('['+''.join(sorted(t[1:3],key=O.index))+']' if t[0]=='[' else t for t in tok(s))
def inv(s): return nor(''.join(reversed(tok(s))))
A=set(map(nor,lee('minimos_esquema1.txt')));C=set(map(nor,lee('minimos_esquema3.txt')));B=set(map(nor,lee('minimos_bruto.txt')))
U=A|C;T=U|set(map(inv,U))
print('esquema1',len(A),'esquema3',len(C),'comunes',len(A&C),'union',len(U),'con inversas',len(T),'bruto',len(B),'iguales',T==B)
print('bruto cerrado por inversion',B==set(map(inv,B)))
print('parejas de los del esquema 3',sorted({t for s in C for t in tok(s) if t[0]=='['}))
if len(sys.argv)>1:
    W=[re.sub(r'\s','',l.split(':',1)[1]) for l in open(sys.argv[1]) if ':' in l]; D=set(map(nor,W)); print('lista del autor',len(W),'distintas',len(D),'solo autor',len(D-B),'solo revisor',len(B-D))
IA=A|set(map(inv,A));IC=C|set(map(inv,C)); print('esquema 1 con inversas',len(IA),'esquema 3 con inversas',len(IC),'comunes',len(IA&IC))
