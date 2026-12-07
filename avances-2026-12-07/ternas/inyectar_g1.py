"""Agrega una G1 L-primero al punto de un checkpoint. Ningún humano lo revisó."""
import gzip,json,random,sys,signal,os
import completos as C

if __name__=='__main__':
    archivo=sys.argv[1];d=json.load(gzip.open(archivo,'rt'));g,_,_=C.U.geo(d['ci'],d['tipo'])
    a=d['punto'];assert a is not None
    signal.alarm(90)
    c=C.g1_primero_L(g,a,random.Random(1),30)
    assert c is not None,'No se halló G1'
    vistos={C.clave(x) for x in d['construcciones']};n=0
    for phi in C.U.automorfismos(g):
        cc=C.U.imagen(c,phi);aa={phi[p]:v for p,v in a.items()}
        assert C.U.valida_num(aa,*C.CI.etapas(g,cc))
        c0=C.completar_serial(g,cc,aa);key=C.clave(c0)
        if key not in vistos:d['construcciones'].append(c0);vistos.add(key);n+=1
    d['estado']='parcial_g1';tmp=archivo+'.tmp'
    with gzip.open(tmp,'wt') as f:json.dump(d,f,default=str)
    os.replace(tmp,archivo)
    print('inyectadas',n,'primer centro',c['orden'][0],flush=True)
