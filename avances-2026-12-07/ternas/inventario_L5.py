"""Inventario total del Teorema L5. Ningún humano revisó este código."""
import sys,json,gzip,collections
from pathlib import Path
R=Path(__file__).resolve().parents[2]

def inventario():
    tipos={};claves=set();otras=[]
    for nombre in ('certs_gp5.jsonl.gz','certs_c3a.jsonl.gz','certs_c3b.jsonl.gz','certs_otros.jsonl.gz'):
        for ln in gzip.open(R/'avances-2026-12-05'/'cubrimiento'/nombre,'rt'):
            d=json.loads(ln).get('datos',{})
            if not d:continue
            tipo=d.get('tipo','gp5')
            identificador=d.get('ci',json.dumps(d.get('conf'),sort_keys=True))
            clave=(tipo,identificador,d['orden']);assert clave not in claves;claves.add(clave)
            fs=sorted({x['familia'] for x in d['construcciones']})
            t=tipos.setdefault(tipo,dict(camaras=0,solo_OM=0,con_D=0))
            t['camaras']+=1
            if 'D' in fs:
                t['con_D']+=1
                if tipo not in ('gp5','c3a','c3b','c4'):otras.append(list(clave))
            else:
                assert fs==['OM'];t['solo_OM']+=1
    assert len(claves)==24116
    return dict(camaras=len(claves),tipos=tipos,camaras_D_fuera_gp5_ternas=otras)

if __name__=='__main__':
    d=inventario();Path(sys.argv[1]).write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,sort_keys=True))
