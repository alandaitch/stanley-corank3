"""Amplía IR/LF: la clase L puede ocupar cualquier hueco entre los rayos.
Cada construcción nueva lleva regla_L='todos'. Las anteriores conservan
su unión de extremos. Ningún humano revisó este código.
Uso: huecos.py TIPO CI SEGUNDOS SALIDA.json.gz
"""
import sys
import completos as C
CI,U=C.CI,C.U
VIEJA=[('sigma','primero'),('sigma','ultimo')]
NUEVA=[('sigma','todos')]

def regla(c):return NUEVA if c.get('regla_L')=='todos' else VIEJA

_filas=U.filas_regla
def filas_regla(g,Q,u,sigma,a,reg):
    if reg!=NUEVA:return _filas(g,Q,u,sigma,a,reg)
    rayos,cl=U.clases_L(g,Q,u)
    ro=U._orden_rayos(rayos,'sigma',sigma,a)
    return [tuple(ro[:i]+[cl]+ro[i:]) for i in range(len(ro)+1)] if cl else [tuple(ro)]
U.filas_regla=filas_regla

_imagen=U.imagen
def imagen(c,phi):
    d=_imagen(c,phi)
    if c.get('regla_L'):d['regla_L']=c['regla_L']
    return d
U.imagen=imagen

_candidatos=CI.candidatos
def candidatos(*args,**kwargs):
    out=_candidatos(*args,**kwargs)
    for c in out:
        if 'orden_completo' in c:c['regla_L']='todos'
    return out
CI.candidatos=candidatos
CI.REGLA=NUEVA

_pre,_formula=CI.pre,CI.formula
def pre(g,c,a):
    if 'orden_completo' in c:return U.pre_IR(g,c,regla(c),a)
    return _pre(g,c,a)
def formula(g,c,V,a):
    if 'orden_completo' in c:return U.formula_IR(g,c,regla(c),V,a)
    return _formula(g,c,V,a)
CI.pre,CI.formula=pre,formula

def completar_serial(g,c,a):
    if 'orden_completo' in c:
        rr=U.concretar_IR(g,a,c['orden_completo'],c['omega'],regla(c));assert rr is not None
        c['orden'],c['filas']=rr
    d=CI.serial(c,a,0,0)
    if c.get('regla_L'):d['regla_L']=c['regla_L']
    return d
C.completar_serial=completar_serial

if __name__=='__main__':
    import signal
    tipo,ci,seg,salida=sys.argv[1:5]
    def parar(*_):raise TimeoutError('tope de reloj')
    signal.signal(signal.SIGALRM,parar);signal.alarm(int(float(seg)*4+60))
    C.correr(tipo,int(ci),float(seg),salida)
