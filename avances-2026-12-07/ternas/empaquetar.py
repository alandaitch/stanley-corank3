"""Empaqueta sin modificar los cuatro certificados revisados de c3b y c4.
Ningún humano revisó este texto. Uso: empaquetar.py DIRECTORIO PAQUETE.tar.xz
"""
import io,json,gzip,hashlib,tarfile,sys
from pathlib import Path

NOMBRES=['c3b_26_libre.json.gz','c3b_29_libre.json.gz','c3b_30_libre.json.gz','c4_9_libre.json.gz']

def empaquetar(directorio,salida):
    d=Path(directorio);meta={'nota':'Las muestras unitarias OM pueden ser sustitutos de compatibilidad. No se afirman como testigos. La cobertura se verifica desde las regiones.', 'certificados':[]}
    archivos=[]
    for nombre in NOMBRES:
        raw=(d/nombre).read_bytes();obj=json.loads(gzip.decompress(raw))
        assert obj['estado']=='unsat'
        indices=[i for i,c in enumerate(obj['construcciones']) if c['familia']=='OM' and all(v==1 for v in c['muestra'].values())]
        meta['certificados'].append(dict(archivo=nombre,sha256=hashlib.sha256(raw).hexdigest(),
             construcciones=len(obj['construcciones']),muestras_OM_sustitutas=indices))
        archivos.append((nombre,raw))
    archivos.append(('metadata.json',(json.dumps(meta,indent=2)+'\n').encode()))
    with tarfile.open(salida,'w:xz',preset=6) as tf:
        for nombre,raw in archivos:
            info=tarfile.TarInfo(nombre);info.size=len(raw);info.mode=0o644
            tf.addfile(info,io.BytesIO(raw))
    print(json.dumps({'archivos':len(NOMBRES),'sha256_paquete':hashlib.sha256(Path(salida).read_bytes()).hexdigest(),'bytes':Path(salida).stat().st_size},sort_keys=True))

if __name__=='__main__':empaquetar(sys.argv[1],sys.argv[2])
