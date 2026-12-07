"""Control escalar de los dos criterios del prefijo de CWR.
Autor del control: agente revisor de Codex. Ningún humano lo revisó.
No importa el buscador ni sus predicados. Ejecutar por cola; tope 30 s.
"""
import collections,functools,itertools,json,signal,time

def particiones(n,lo=1):
    if n==0:yield ()
    for x in range(lo,n+1):
        for p in particiones(n-x,x):yield (x,)+p

@functools.lru_cache(None)
def permutaciones(p):
    if not p:return ((),)
    return tuple((x,)+s for x in sorted(set(p))
                 for s in permutaciones(p[:p.index(x)]+p[p.index(x)+1:]))

def cortes(f):return tuple(itertools.accumulate(f))[:-1]
def cubre(f,ff,d):
    return all(any(q<=l<=q+d for l in cortes(f)) for q in cortes(ff))

def filas_dos(p):
    p=tuple(sorted(p,reverse=True))
    return tuple((p[0],)+medio+(p[1],) for medio in permutaciones(tuple(sorted(p[2:]))))

def controlar():
    signal.alarm(30);t=time.process_time();dos=original=0
    partes={m:[p for p in particiones(m) if len(p)>=2] for m in range(2,15)}
    for m in range(3,15):
        for d in range(1,m-1):
            for pp in partes[m]:
                B=sorted(pp,reverse=True)+[0]*3
                if B[2]>d+1:continue
                for qq in partes[m-d]:
                    Bn=sorted(qq,reverse=True)+[0]*2
                    if B[0]>d+Bn[0] or B[1]>d+Bn[1]:continue
                    for f in filas_dos(pp):
                        for ff in filas_dos(qq):
                            assert cubre(f,ff,d),(f,ff,d)
                            assert cubre(tuple(reversed(f)),tuple(reversed(ff)),d)
                            dos+=1
    for m in range(3,11):
        for d in range(1,m-1):
            for pp in partes[m]:
                for D in set(pp):
                    if D<d:continue
                    otros=list(pp);otros.remove(D)
                    if max(otros,default=0)>d+1:continue
                    for medio in permutaciones(tuple(sorted(otros))):
                        f=medio+(D,)
                        for qq in partes[m-d]:
                            for ff in permutaciones(qq):
                                if D-d>=2 and ff[-1]<D-d:continue
                                assert cubre(f,ff,d),(f,ff,d)
                                original+=1
    return dict(dos_extremos=dos,receta_original=original,errores=0,cpu=round(time.process_time()-t,3))

if __name__=='__main__':print(json.dumps(controlar(),sort_keys=True))
