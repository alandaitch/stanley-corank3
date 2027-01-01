"""Cámaras históricas alcanzadas por patrones previamente verificados.
Usa la enumeración y simetrías del código de revisión de otra instancia.
La ejecución no constituye una revisión independiente. Ningún humano lo revisó.
Uso: recuento.py SALIDA.json INDICE_C3A ...
"""
import sys,json,itertools
from pathlib import Path
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'avances-2026-12-07'/'revision'))
import verificar_sec9 as V

def recuento(indices):
    catalogo,referencia=V.l5_inventory(R)
    D={k for k,v in referencia.items() if v['D']}
    prev=R/'avances-2026-12-05'/'un-eje'
    origen=V.read_dir(prev/'certs_ternas',prev/'certs_c3a')
    origen={k for k,v in origen.items() if v['estado']=='unsat'}
    verificados={('c3a',i,'libre') for i in indices}|{('c3b',i,'libre') for i in (26,29,30)}|{('c4',9,'libre')}
    datos={}
    for tipo in ('c3a','c3b','c4'):
        grupo=V.relabelings(tipo);soportadas=set()
        for _,ci,_ in [k for k in verificados if k[0]==tipo]:
            padre=V.tupleize(catalogo[tipo,ci][0])
            for n in range(len(padre)+1):
                for sub in itertools.combinations(padre,n):
                    soportadas.add(min(V.permute_host_groups(sub,p) for p in grupo))
        geos={(t,ci) for (t,ci),(pos,_) in catalogo.items() if t==tipo and
               min(V.permute_host_groups(pos,p) for p in grupo) in soportadas}
        universo={k for k in D if k[0]==tipo}
        nuevas={k for k in universo if k[:2] in geos}
        alcanzadas=nuevas|(origen&universo)
        faltan=universo-alcanzadas
        datos[tipo]=dict(completos=sorted(k[1] for k in verificados if k[0]==tipo),
             configuraciones_por_restriccion=len(geos),D_por_completos=len(nuevas),
             D_mas_origen=len(alcanzadas),total_D=len(universo),
             total_camaras=sum(k[0]==tipo for k in referencia),
             camaras_alcanzadas=sum(k[0]==tipo for k in referencia)-len(faltan),
             faltantes_D=sorted(faltan))
    return datos

if __name__=='__main__':
    d=recuento(list(map(int,sys.argv[2:])))
    Path(sys.argv[1]).write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({k:{x:y for x,y in v.items() if x!='faltantes_D'} for k,v in d.items()},sort_keys=True))
