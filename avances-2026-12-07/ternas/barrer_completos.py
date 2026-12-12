"""Barrido secuencial reanudable; ningún humano revisó este texto.
Uso: barrer_completos.py SALIDA SEGUNDOS [TIPO:CI ...]
Los certificados y registros grandes van al directorio de trabajo indicado.
"""
import sys,os,json,time,signal
from pathlib import Path
import completos as C
if os.environ.get('HUECOS','0')=='1':
    import huecos
if os.environ.get('RAPIDO','0')=='1':
    import rapido
    C.CI.formula=rapido.formula

if __name__=='__main__':
    dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True,parents=True)
    segundos=float(sys.argv[2]);lista=sys.argv[3:]
    if not lista:lista=['c3b:29','c3b:30','c4:9']+[f'c3a:{ci}' for ci in [96,127,128,129,141,142,143,147,148,149]]
    fin=time.monotonic()+segundos*len(lista)*4+120
    def tope(*_):raise TimeoutError('tope global de reloj')
    signal.signal(signal.SIGALRM,tope);signal.alarm(int(segundos*len(lista)*4+120))
    for item in lista:
        tipo,ci=item.split(':');out=str(dest/(f'{tipo}_{ci}_libre.json.gz'))
        if os.path.exists(out):
            import gzip
            obj=json.load(gzip.open(out,'rt'))
            if obj['estado']=='unsat':continue
            if os.environ.get('HUECOS','0')=='1':
                for c in obj['construcciones']:
                    if 'orden_completo' in c:c['regla_L']='todos'
                obj['estado']='ampliado_huecos';tmp=out+'.tmp'
                with gzip.open(tmp,'wt') as f:json.dump(obj,f,default=str)
                os.replace(tmp,out)
        t=time.process_time()
        est=C.correr(tipo,int(ci),segundos,out)
        with open(dest/'resumen.jsonl','a') as f:f.write(json.dumps(dict(tipo=tipo,ci=int(ci),estado=est,cpu=round(time.process_time()-t,3)))+'\n')
        if time.monotonic()>fin:break
