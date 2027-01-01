// Verificación independiente de dos caras con enteros de 64 bits.
// Ningún humano revisó este texto.
#include <algorithm>
#include <array>
#include <iostream>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <unistd.h>
#ifdef NDEBUG
#error Activar comprobaciones
#endif
using namespace std;
using Z=int64_t;
Z p(Z x){return x*(x-1);}
Z up(Z x,Z d){assert(d>0);return x<=0?x/d:1+(x-1)/d;}
constexpr Z inf=1000000000;
array<Z,4096> cap;
void prepare(Z v){
    Z d=1;
    for(Z b=0;b<v;b++){
        while(v*p(d+1)<p(b+1))d++;
        cap[b]=(p(b+1)+v*p(d+1))/(2*d);
    }
}
struct Band{Z a,b;};
struct Space {
    Z v,K;
    Z last(Z i,Z b) const {
        // Techo de L que permite afirmar B_i > b.
        if(b<0)return inf;
        if(b>=v-1)return 0;
        Z e=min(b*K,cap[b]-K);
        Z outside=up(K*(v-K)-e+b,i-1);
        Z pairs=up(p(v)-p(K)-e*(K-1),p(i));
        return b+max(outside,pairs);
    }
    Band planes(Z d,Z want) const {
        Z N=v-2;
        Z k=N-d*(d+1)-K;
        assert(k>=K-2);
        Z hi=(!d || k>=2*K)?inf:0;
        Z saved=0;
        Z shifts=0;
        Z signed_mass[11]={};
        auto bound=[&](Z i,Z delta){
            Z add=1+(k-2)/(i+1);
            return last(i,delta+add-1);
        };
        for(Z j=d;j>=1;--j) {
            Z r=2*j;
            Z W=N-j*(j+1);
            Z a=W/2;
            // Elegir de derecha a izquierda. Los aportes de los pisos de
            // índice posterior son constantes para las dos masas relevantes.
            Z h=a;
            if(want){
                for(;h>=0;--h) {
                    if(bound(r,W-h+d-j)>=want && bound(r+1,h+d-j)>=want)break;
                }
                if(h<0)return {inf,0};
            }
            Z u=W-2*h;
            assert(u>=0 && u+h>=2);
            signed_mass[1+r]+=u;
            signed_mass[2+r]+=h;
            signed_mass[1]-=u;
            signed_mass[2]-=h;
            signed_mass[r]-=(u+h-1);
            shifts+=h-1;
        }
        Z cum=0;
        for(Z i=2*d+1;i>=2;--i) {
            cum+=signed_mass[i+1];
            assert(cum>=0);
            saved+=i*cum;
            hi=min(hi,bound(i,cum));
        }
        // Comparar el área del tablero contra la demanda original menos saved.
        Z gain=(p(k+K)-p(K))/2-((p(v)-p(K))/2+1)+saved;
        assert(gain==2-2*v+shifts);
        return {k/2+p(K-1)/2-gain,hi};
    }
};
Z nk=0,total=0,standard[5]={},extra[5]={},full[5]={},single[5]={};
void cover(const Space &R,Z L,Z U,bool match){
    Band P[5];
    for(Z d=0;d<=4;d++)P[d]=R.planes(d,0);
    U=min(U,P[0].a-1);
    if(L>U)return;
    nk++;
    total+=U-L+1;
    auto fallback=[&](Z from,Z through){
        for(Z next=from;next<=through;){
            Z t=next;
            for(Z d=1;d<=4;++d){
                if(P[d].a>t)continue;
                auto B=R.planes(d,t);
                if(B.a<=t && t<=B.b){
                    next=match?t+1:min(B.b,through)+1;
                    if(match)single[d]++;
                    else extra[d]+=next-t;
                    break;
                }
            }
            if(next==t){
                cerr<<"Sin cubrir "<<R.v<<' '<<R.K<<' '<<t<<"\n";
                exit(2);
            }
        }
    };
    if(!match){
        // Unión de intervalos de todos los patrones completos.
        for(Z cur=L;cur<=U;){
            Z resume=U+1,far=cur-1,which=0;
            for(Z d=1;d<=4;++d){
                Z a=P[d].a,b=P[d].b;
                if(a>b)continue;
                if(a>cur)resume=min(a,resume);
                else if(b>far){far=b;which=d;}
            }
            if(far>=cur){
                Z end=min(far,U);
                standard[which]+=end-cur+1;
                cur=end+1;
            }else{
                fallback(cur,resume-1);
                cur=resume;
            }
        }
    } else {
        for(Z d=1;d<=4;d++){
            Z a=max(L,P[d].a), b=min(U,P[d-1].a-1);
            assert(P[d].a<=P[d-1].a);
            if(a>b)continue;
            if(P[d].b>=b)full[d]++;
            else fallback(a,b);
        }
        assert(P[4].a<=L);
    }
}
int main(int argc,char**){
    alarm(45);
    bool match=argc>1;
    for(Z v=200;v<=4095;++v){
        prepare(v);
        for(Z K=3;K<=v-3;++K){
            Z q=v-K;
            if(match) {
                if(K*K>12*v)continue;
            } else {
                if(K>q+4 || K*K*q>(5*v-2)*(v-1))continue;
            }
            Z lo=max({v, up(p(v),p(K)), 1+up(K*K*q,v-1)});
            if(lo<=5*v-1)cover({v,K},lo,5*v-1,match);
        }
    }
    cout<<"Pares v,K "<<nk<<" valores v,K,L "<<total<<"\n";
    Z done=0;
    for(int d=1;d<=4;++d){
        if(match)cout<<d<<" intervalos "<<full[d]<<" individuales "<<single[d]<<"\n";
        else cout<<d<<" valores con pisos completos "<<standard[d]<<" con otros pisos "<<extra[d]<<"\n";
        done+=standard[d]+extra[d];
    }
    assert(match || done==total);
    cout<<"Sin cubrir 0\n";
}
