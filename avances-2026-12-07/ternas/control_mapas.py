"""Control auxiliar del transporte por incidencia. Ningún humano lo revisó.

Compara la dependencia de todas las ternas de cada restricción viva con
la del patrón completo, después de quitar los anfitriones agregados.
No reemplaza una enumeración ni un verificador de cobertura independiente.
"""
import sys,json,itertools
import completos as P

def verificar(censo):
    cuenta=ternas=0
    for tipo,datos in censo.items():
        k,largas,reps,_=P.U.CRL.configuraciones(tipo)
        for mapa in datos['mapas']:
            ci,j,pm=mapa['ci'],mapa['completo'],mapa['perm']
            M,S=reps[ci];pos=[list(e) for e in M]+[[l] for l in S]
            g=P.U.GeoRL(k,largas,pos,0);G,pp,nfree=P.U.geo(j,tipo)
            assert nfree==0
            ids={frozenset(tuple(l) for l in grupo):'u'+str(i) for i,grupo in enumerate(pp)}
            phi={'r'+str(i):'r'+str(pm[i]) for i in range(k)}
            for i,grupo in enumerate(pos):
                image=frozenset(tuple(sorted(pm[x] for x in l)) for l in grupo)
                phi['u'+str(i)]=ids[image]
            assert len(set(phi.values()))==len(phi)
            for tres in itertools.combinations(g.points,3):
                assert g.rank3(tres)==G.rank3([phi[x] for x in tres]),(tipo,ci,tres)
                ternas+=1
            cuenta+=1
    return dict(configuraciones=cuenta,ternas=ternas,errores=0)

if __name__=='__main__':
    c=json.load(open(sys.argv[1]));print(json.dumps(verificar(c),sort_keys=True))
