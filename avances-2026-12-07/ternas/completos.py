"""Patrones completos, anfitriones >=0, regiones exactas de un eje.

Ningún humano revisó este texto. Los módulos previos se importan sin modificarlos.
Uso: python3 completos.py TIPO CI SEGUNDOS SALIDA.json.gz [ORDEN|libre]
Un proceso, un núcleo, checkpoint atómico después de cada órbita.
"""
import os, sys, json, gzip, itertools, random, time, signal, glob
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R/'avances-2026-12-05'/'un-eje'))
import cubrir_ir as CI
import uneje_lib as U
import medir
z3 = U.z3
CI.EXTENSIBLE = True
CI.SIMETRIA = False
CI.EMPATES = 0.9
os.environ.setdefault('P1SEG', '15')
_extensible_previa=CI.extensible
def extensible(c):
    if c['familia']=='G1':
        return bool(c.get('orden')) and c['orden'][0].startswith('u')
    return _extensible_previa(c)
CI.extensible=extensible

def g1_primero_L(g,a,rng,seg=15):
    from gp5_4_ag_buscar import search
    import cubrir_1eje as C1
    ordenes=[]
    sys.path.insert(0,str(R/'avances-2026-12-07'/'c3a-rayos'))
    try:
        import rayos_c3a
        ordenes += [list(o) for o in rayos_c3a.ordenes(g,a)]
    except ImportError:
        pass  # Generador auxiliar opcional; las colas generales siguen disponibles.
    # Colas que conservan una recta larga de R y su anfitrión.
    # La prefija de L se ordena por peso y se prueba cada último anfitrión.
    for recta in g.lines:
        if len(recta&g.setR)<3:continue
        fueraL=sorted(set(g.L)-set(recta),key=lambda u:(-a[u],u))
        fueraR=sorted(set(g.R)-set(recta),key=lambda r:(-a[r],r))
        for ultimo in fueraL:
            oo=[u for u in fueraL if u!=ultimo]+[ultimo]+fueraR
            tt=C1.truncar(g,oo)
            if tt is not None and tt and tt[0] in g.L:ordenes.append(tt)
        if len(fueraL)<=5:
            for pref in itertools.permutations(fueraL):
                tt=C1.truncar(g,list(pref)+fueraR)
                if tt is not None and tt and tt[0] in g.L and tt not in ordenes:ordenes.append(tt)
    ordenes += [o for o in C1.candidatos(g,a,rng) if o[0] in g.L]
    # Cualquier orden de clases de la primera etapa es extensible por E2(P2).
    rr=CI.con_tope(lambda:search(g,a,sigmas=ordenes),seg)
    if rr:return {'familia':'G1','orden':list(rr[0][0]),'filas':[list(pi) for _,pi in rr[0][1]]}
    return None

def hipotesis(g, V, tipo, orden='libre'):
    out = [V[r] > 0 for r in g.R] + [V[u] >= 0 for u in g.L]
    if orden != 'libre':
        oo = [g.R[int(x)] for x in orden]
        out += [V[x] >= V[y] for x, y in zip(oo, oo[1:])]
    idx = {'c3a':3, 'c3b':2, 'c4':1}[tipo]
    # >= al (idx+1)-ésimo mayor equivale a superar a 5-idx puntos.
    out.append(z3.Or([z3.And([V[u] >= V[r] for r in rs])
                      for u in g.L for rs in itertools.combinations(g.R, 5-idx)]))
    return out

def completar_serial(g, c, a):
    if 'orden_completo' in c:
        rr = U.concretar_IR(g, a, c['orden_completo'], c['omega'], CI.REGLA)
        assert rr is not None
        c['orden'], c['filas'] = rr
    return CI.serial(c, a, 0, 0)

def clave(c):
    ignorar={'muestra','nube','candidatos'}
    if 'omega' in c:ignorar.add('filas_en_muestra')
    return json.dumps({k:v for k,v in c.items() if k not in ignorar}, sort_keys=True)

def semillas_previas(g,tipo,ci):
    """Solo familias extensibles. Lee los paquetes anteriores sin modificarlos."""
    old=R/'avances-2026-12-05'
    paquete=old/'cubrimiento'/('certs_otros.jsonl.gz' if tipo=='c4' else 'certs_'+tipo+'.jsonl.gz')
    for ln in gzip.open(paquete,'rt'):
        data=json.loads(ln).get('datos',{})
        if data.get('tipo')==tipo and data.get('ci')==ci:
            for c in data['construcciones']:
                if c['familia']=='OM':
                    d=medir.reconstruir(g,c);d['muestra']={p:1 for p in g.points}
                    yield d
    for carpeta in ('certs_ternas','certs_c3a'):
        for fn in sorted(glob.glob(str(old/'un-eje'/carpeta/('cert_'+tipo+'_'+str(ci)+'_*.json.gz')))):
            data=json.load(gzip.open(fn,'rt'))
            for c in data['construcciones']:
                d=medir.reconstruir(g,c)
                if CI.extensible(d):yield d

def correr(tipo, ci, segundos, salida, orden='libre'):
    g,pos,nfree=U.geo(ci,tipo)
    assert nfree == 0
    k,largas,reps,_ = U.CRL.configuraciones(tipo)
    M,S = reps[ci]
    assert len(S)+2*len(M)==len(g.rl), 'Se pide un patrón completo'
    V={p:z3.Real(p) for p in g.points}
    base=hipotesis(g,V,tipo,orden)
    cons=[]; vistos=set(); Fs=[]; rng=random.Random(1); autos=U.automorfismos(g)
    t0=time.process_time(); cpu_previa=0
    por_camaras=os.environ.get('CAMARAS','0')=='1' and orden=='libre'
    camaras=[''.join(map(str,o)) for o in U.CRL.configuraciones(tipo)[3](reps[ci])] if por_camaras else []
    hechas=[];actual=0
    def guardar(estado,punto=None):
        d=dict(tipo=tipo,ci=ci,k=k,largas=largas,pos=pos,nfree=nfree,orden=orden,
               restriccion={'c3a':'cuarto','c3b':'tercero','c4':'segundo'}[tipo],
               pesos_cero=True,extensible=True,regla=[('sigma','primero'),('sigma','ultimo')],estado=estado,punto=punto,
               cpu=round(cpu_previa+time.process_time()-t0,3),construcciones=cons,
               camaras_controladas=hechas)
        tmp=salida+'.tmp'
        with gzip.open(tmp,'wt') as f:json.dump(d,f,default=str)
        os.replace(tmp,salida)
    if os.path.exists(salida):
        prev=json.load(gzip.open(salida,'rt'));cpu_previa=prev.get('cpu',0)
        hechas=prev.get('camaras_controladas',[]) if por_camaras else []
        for c0 in prev['construcciones']:
            c=medir.reconstruir(g,c0);cons.append(c0);vistos.add(clave(c0))
            Fs.append(z3.Not(CI.formula(g,c,V,c['muestra'])))
    if os.environ.get('SEMILLAS','1')=='1':
        for c in semillas_previas(g,tipo,ci):
            for phi in autos:
                d=U.imagen(c,phi);aa={phi[p]:w for p,w in c['muestra'].items()}
                # IR se serializa desde sus datos geométricos aunque la imagen no valga en la muestra vieja.
                # Su muestra permutada sí conserva la validez.
                d0=completar_serial(g,d,aa);key=clave(d0)
                if key in vistos:continue
                F=CI.formula(g,d,V,aa)
                cons.append(d0);vistos.add(key);Fs.append(z3.Not(F))
        guardar('semilla')
    print(tipo,ci,orden,'inicio',len(cons),'aut',len(autos),flush=True)
    estado='tope'
    incremental=os.environ.get('INCREMENTAL','0')=='1'
    solvers={};usadas={}
    while time.process_time()-t0 < segundos:
        rama='libre'
        if por_camaras:
            pendientes=[o for o in camaras if o not in hechas]
            if not pendientes:
                guardar('unsat');print(tipo,ci,'unsat por cámaras',len(hechas),'cpu',round(time.process_time()-t0,2),flush=True);return 'unsat'
            rama=pendientes[actual%len(pendientes)]
            oo=[g.R[int(ch)] for ch in rama]
        if incremental:
            if rama not in solvers:
                if len(solvers)>=3:
                    vieja=next(iter(solvers));solvers.pop(vieja);usadas.pop(vieja,None)
                ss=z3.Solver();ss.add(base)
                if por_camaras:ss.add(*[V[x]>=V[y] for x,y in zip(oo,oo[1:])])
                solvers[rama]=ss;usadas[rama]=0
            s=solvers[rama];s.add(Fs[usadas[rama]:]);usadas[rama]=len(Fs)
        else:
            s=z3.Solver();s.add(base);s.add(Fs)
            if por_camaras:s.add(*[V[x]>=V[y] for x,y in zip(oo,oo[1:])])
        s.set(timeout=int(1000*max(1,min(30,segundos-(time.process_time()-t0)))))
        r=s.check()
        if por_camaras and r==z3.unsat:
            hechas.append(rama);guardar('parcial_camaras')
            solvers.pop(rama,None);usadas.pop(rama,None)
            print('cámara cubierta',tipo,ci,rama,len(hechas),'/',len(camaras),flush=True)
            actual=0;continue
        if por_camaras and r==z3.unknown:
            actual+=1;guardar('parcial_camaras');continue
        if r!=z3.sat:
            estado=str(r);guardar(estado)
            print(tipo,ci,orden,estado,len(cons),'cpu',round(time.process_time()-t0,2),flush=True)
            return estado
        a=CI.CU.entero(s.model(),V,g.points)
        cs=CI.candidatos(g,a,rng,0.12)
        cs=[c for c in cs if CI.extensible(c)]
        if os.environ.get('G1PRUEBA','0')=='1':
            h=g1_primero_L(g,a,rng,1)
            if h:cs.append(h)
        if not cs:
            h=g1_primero_L(g,a,rng)
            if h:cs.append(h)
        if not cs:
            guardar('sin',a); print('SIN',tipo,ci,a,flush=True);return 'sin'
        # Nube exacta con ceros preservados. Solo orienta la búsqueda.
        oo=sorted(g.R,key=lambda r:-a[r])
        nb=CI.nube(g,oo,a,None,rng,m=40)
        scored=[]
        for c in cs:
            pr=CI.pre(g,c,a)
            scored.append((sum(CI.vale(g,c,pr,b) for b in nb),c))
        c=max(scored,key=lambda v:v[0])[1]
        antes=len(cons)
        for phi in autos:
            d=U.imagen(c,phi);aa={phi[p]:w for p,w in a.items()}
            d0=completar_serial(g,d,aa);key=clave(d0)
            if key in vistos:continue
            assert CI.extensible(d)
            assert U.valida_num(aa,*CI.etapas(g,d))
            F=CI.formula(g,d,V,aa)
            chk=z3.Solver();chk.add(F,*[V[p]==aa[p] for p in g.points]);assert chk.check()==z3.sat
            vistos.add(key);cons.append(d0);Fs.append(z3.Not(F))
        assert len(cons)>antes, 'Ninguna región nueva cubre el modelo'
        guardar('parcial',a)
        if len(cons)%10 < len(autos):print('avance',tipo,ci,len(cons),round(time.process_time()-t0,1),flush=True)
    guardar(estado)
    print(tipo,ci,orden,estado,len(cons),'cpu',round(time.process_time()-t0,2),flush=True)
    return estado

if __name__=='__main__':
    tipo,ci,sec,out=sys.argv[1:5]
    # Tope duro de reloj para la corrida, independiente del presupuesto CPU.
    def morir(*_):raise TimeoutError('tope de reloj')
    signal.signal(signal.SIGALRM,morir);signal.alarm(int(float(sec)*3+60))
    correr(tipo,int(ci),float(sec),out,sys.argv[5] if len(sys.argv)>5 else 'libre')
