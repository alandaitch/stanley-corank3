"""Prueba separada de variantes adyacentes en las G1 existentes.
Preserva el archivo original. Cada opción permuta las mismas clases y
contiene la fila de la muestra. Ningún humano revisó este código.
Uso: opciones.py ENTRADA SALIDA SEGUNDOS
"""
import sys,json,gzip,os
from pathlib import Path
import incremental as I

def opciones(filas):
    out=[]
    for f in filas:
        ops=[f]
        for i in range(len(f)-1):
            ff=list(f);ff[i],ff[i+1]=ff[i+1],ff[i];ops.append(ff)
        out.append(ops)
    return out

_serial=I.C.completar_serial
def serial(g,c,a):
    d=_serial(g,c,a)
    if d['familia']=='G1':
        d['opciones']=c.get('opciones') or opciones(d['filas_en_muestra'])
        c['opciones']=d['opciones']
    return d
I.C.completar_serial=serial

if __name__=='__main__':
    entrada,salida,seg=sys.argv[1:4];dest=Path(salida)
    assert not dest.exists(),'La salida debe ser nueva'
    d=json.load(gzip.open(entrada,'rt'));assert d['estado']!='unsat'
    n=filas=0
    for c in d['construcciones']:
        if c['familia']!='G1':continue
        c['opciones']=opciones(c['filas_en_muestra'])
        filas+=sum(map(len,c['opciones']));n+=1
    d['estado']='ampliado_opciones'
    with gzip.open(dest,'wt') as f:json.dump(d,f)
    print('G1 ampliadas',n,'filas',filas,flush=True)
    I.generar(d['ci'],dest,int(seg))
