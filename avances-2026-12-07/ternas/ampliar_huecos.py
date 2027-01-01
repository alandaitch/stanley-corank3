"""Amplía los esquemas IR/LF de un checkpoint aún no cerrado.
Las pilas concretas anteriores quedan incluidas. Ningún humano revisó esto.
"""
import sys,json,gzip,os

if __name__=='__main__':
    p=sys.argv[1];d=json.load(gzip.open(p,'rt'))
    assert d['estado']!='unsat','No modificar un certificado cerrado'
    n=0
    for c in d['construcciones']:
        if 'orden_completo' in c and c.get('regla_L')!='todos':c['regla_L']='todos';n+=1
    d['estado']='ampliado_huecos';tmp=p+'.tmp'
    with gzip.open(tmp,'wt') as f:json.dump(d,f,default=str)
    os.replace(tmp,p);print('esquemas ampliados',n)
