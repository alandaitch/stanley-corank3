"""Localiza una incidencia genuina que separa las etiquetas de D y D′."""
import json
from control_incidencias import plano, perfil


def corrida(data, comprimir):
    K,k,J,_,R=data
    libre=[k]*K+list(range(k-1,0,-1))
    nu=R[1:]
    out=[]
    while any(nu):
        p=len(nu)
        if comprimir:
            oferta=[min(k,libre[p]+p-i) for i in range(p+1)]
        else:
            oferta=libre[:p+1]
        q=0
        while q+1<len(oferta) and q<p and nu[q]>=oferta[q+1]:
            q+=1
        chain=oferta[1:q+1]+[v for v in nu[q:] if v]
        if q:
            del libre[:q+1]
        for i in range(q,p):
            for _ in range((1+int(i==0))*bool(nu[i])):
                libre.remove(min(f for f in libre if f>=nu[i]))
        nu=[nu[i]-oferta[i+1] for i in range(q)]
        out.append(chain)
    return out


def main():
    data=perfil(31,plano(5))
    orig=corrida(data,False)
    prima=corrida(data,True)
    assert orig[4]==[14,7] and prima[4]==[13,7]
    print(json.dumps(dict(espacio="PG(2,5)",parametros=data[:3],
                          R=data[4][1:],D=orig,D_prima=prima),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
