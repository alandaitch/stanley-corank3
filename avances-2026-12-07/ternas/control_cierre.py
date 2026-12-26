"""Control auxiliar de procedencia, cuentas y cobertura del hito final.
No vuelve a demostrar los unsat; enlaza los archivos con sus registros.
Ningún humano revisó este código. Ejecutar por cola, con tope interno de 30 s.
"""
import collections,gzip,hashlib,json,signal,tarfile,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]
A=R/'avances-2026-12-07';T=A/'ternas';V=A/'revision'
REGISTROS={96:'c3a_96.jsonl',127:'c3a127_129.jsonl',128:'c3a128.jsonl',
129:'c3a127_129.jsonl',141:'rev_141_opciones2.jsonl',142:'c3a142.jsonl',
143:'c3a143.jsonl',147:'rev_147_final.jsonl',148:'rev_148_completo.jsonl',149:'rev_149_fusion.jsonl'}

def registro(nombre,tipo,ci):
    filas=[json.loads(l) for l in (V/nombre).read_text().splitlines()]
    matches=[x for x in filas if x.get('tipo')==tipo and x.get('ci')==ci]
    assert len(matches)==1,(nombre,tipo,ci)
    return matches[0]

def controlar(raw,tipo,ci,nombre,archivo):
    d=json.loads(gzip.decompress(raw));v=registro(nombre,tipo,ci)
    assert d['tipo']==tipo and d['ci']==ci and d['orden']=='libre'
    assert d['pesos_cero'] is True and d['extensible'] is True
    assert v['z3']=='unsat' and v['pesos_cero'] is True and v['extensible'] is True
    cons=d['construcciones'];familias=dict(collections.Counter(c['familia'] for c in cons))
    assert len(cons)==v['construcciones'] and familias==v['familias']
    assert set(familias)<={'OM','LF','IR','P1','G1'}
    assert v['muestras'].get('fallida',0)==v.get('muestras_unitarias_OM_fallidas',0)
    for c in cons:
        assert not c.get('variar_filas')
        orden=c.get('orden_completo') or c.get('orden') or c.get('sigma') or c.get('P')
        if c['familia'] in ('OM','P1'):assert all(p.startswith('r') for p in orden)
        else:assert orden[0].startswith(('u','f'))
    if 'camaras'in v:assert set(v['camaras'].values())=={'unsat'}
    return dict(tipo=tipo,ci=ci,archivo=archivo,sha256=hashlib.sha256(raw).hexdigest(),
        estado_del_buscador=d['estado'],z3='unsat',registro='../revision/'+nombre,
        construcciones=len(cons),familias=familias,
        muestras_OM_unitarias_fallidas=v.get('muestras_unitarias_OM_fallidas',0))

def main():
    signal.alarm(30);sal=[]
    for ci,nombre in REGISTROS.items():
        fn=f'cert_c3a_{ci}.json.gz';sal.append(controlar((T/fn).read_bytes(),'c3a',ci,nombre,fn))
    paquete='certificados_c3b_c4.tar.xz'
    with tarfile.open(T/paquete) as tf:
        meta=json.load(tf.extractfile('metadata.json'))
        for item in meta['certificados']:
            fn=item['archivo'];raw=tf.extractfile(fn).read()
            assert hashlib.sha256(raw).hexdigest()==item['sha256']
            d=json.loads(gzip.decompress(raw))
            sal.append(controlar(raw,d['tipo'],d['ci'],'ternas_nuevas.jsonl',paquete+'::'+fn))
    hist=json.loads((T/'recuento_historico.json').read_text())
    censo=json.loads((T/'censo.json').read_text())
    for tipo,total in [('c3a',9900),('c3b',1500),('c4',160)]:
        h=hist[tipo];assert h['camaras_alcanzadas']==h['total_camaras']==total
        assert not h['faltantes_D'] and h['D_por_completos']==h['total_D']
        assert set(h['completos'])=={x['ci'] for x in censo[tipo]['completos']}
    assert len(sal)==14 and sum(x['construcciones'] for x in sal)==50300
    out=dict(certificados=sal,patrones=14,construcciones=50300,
             construcciones_c3a=sum(x['construcciones'] for x in sal if x['tipo']=='c3a'),
             camaras_historicas=11560,camaras_D=1017,
             camaras_de_completos=sum(x['camaras'] for t in censo.values() for x in t['completos']),
             errores=0,nota='Control auxiliar del autor; las respuestas unsat provienen del codigo de revision de otra instancia.')
    salida=Path(sys.argv[1]) if len(sys.argv)>1 else T/'control_cierre.json'
    salida.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='certificados'},sort_keys=True))

if __name__=='__main__':main()
