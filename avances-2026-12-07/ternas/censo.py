"""Censo de cámaras y reducción a patrones completos. Ningún humano lo revisó.
Uso: python3 censo.py SALIDA.json
"""
import json,sys,gzip,itertools,collections
from pathlib import Path
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'avances-2026-12-05'/'cubrimiento'))
import cubrir_rl as C

def imagen(conf,pm):
    M,S=conf;fl=lambda l:tuple(sorted(pm[x] for x in l))
    return (tuple(sorted(tuple(sorted((fl(a),fl(b)))) for a,b in M)),tuple(sorted(fl(l) for l in S)))

def censo():
    out={}
    for tipo in ('c3a','c3b','c4'):
        k,largas,reps,cams=C.configuraciones(tipo);rl=C.rectas_de_R(k,largas)
        autos=[p for p in itertools.permutations(range(k)) if set(tuple(sorted(p[x] for x in l)) for l in rl)==set(rl)]
        indices={c:i for i,c in enumerate(reps)};completos=[];mapas=[]
        esperadas={(ci,''.join(map(str,o))) for ci,c in enumerate(reps) for o in cams(c)}
        for ci,(M,S) in enumerate(reps):
            usadas={l for e in M for l in e}
            completo=(M,tuple(sorted(l for l in rl if l not in usadas)))
            can=min(imagen(completo,p) for p in autos);j=indices[can]
            phi=next(p for p in autos if imagen(completo,p)==can)
            mapas.append(dict(ci=ci,completo=j,perm=phi))
            if completo==(M,S):completos.append(dict(ci=ci,camaras=len(cams((M,S))),fusiones=len(M),simples=len(S)))
        paquete='certs_otros.jsonl.gz' if tipo=='c4' else 'certs_'+tipo+'.jsonl.gz'
        vistas={};familias=collections.Counter();d=[]
        for ln in gzip.open(R/'avances-2026-12-05'/'cubrimiento'/paquete,'rt'):
            obj=json.loads(ln).get('datos',{})
            if obj.get('tipo')!=tipo:continue
            key=(obj['ci'],obj['orden']);assert key not in vistas
            fs=tuple(sorted({c['familia'] for c in obj['construcciones']}))
            vistas[key]=fs;familias[','.join(fs)]+=1
            if 'D' in fs:d.append(list(key))
            else:assert set(fs)<= {'OM','P1'},fs
        assert set(vistas)==esperadas,(tipo,len(esperadas-set(vistas)),len(set(vistas)-esperadas))
        out[tipo]=dict(configuraciones=len(reps),camaras=len(esperadas),familias=dict(familias),
                       camaras_D=d,completos=completos,mapas=mapas)
    return out

if __name__=='__main__':
    d=censo();Path(sys.argv[1]).write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({t:{k:v for k,v in x.items() if k not in ('camaras_D','mapas')} for t,x in d.items()},indent=2))
