// Auditoría independiente de la cara completa. Ningún humano revisó este texto.
// c++ -std=c++17 -O2 intermedios.cpp -o intermedios
#include <algorithm>
#include <array>
#include <cstdlib>
#include <utility>
#ifdef NDEBUG
#error Se requieren comprobaciones activas
#endif
#include <iostream>
#include <cstdint>
#include <cassert>
#include <unistd.h>
using namespace std;
using Z = int64_t;
Z P(Z x){return x*(x-1);}
Z div_up(Z x,Z d){assert(d>0); return x>0 ? 1+(x-1)/d : x/d;}
array<Z,1024> cap;
Z counts[5]={},lengths[5]={},tuples=0,points=0;

// Cota por tangentes para el total de incidencias de b+1 rectas.
void prepare(Z v){
    Z d=1;
    for(Z b=0;b<v;b++){
        while(v*d*(d+1)<P(b+1)) ++d;
        cap[b]=(P(b+1)+v*P(d+1))/(2*d);
    }
}
struct Region {
    Z v,K,J;
    Z low() const {
        Z q=v-K;
        Z X=K*q-(J+1), Q=P(q)-P(J+1);
        assert(X>0 && Q>=0);
        Z d=1+Q/X;
        return max({v, 2+(K-1)*(J+1),
            1+div_up(P(v)-P(K),P(J+2)),
            1+div_up(K*q,J+1),
            2+div_up(2*d*X-Q,P(d+1))});
    }
    // Todos los L hasta esta cota dan contradicción si B_i <= b.
    Z upper(Z i,Z b) const {
        if(b<0) return 1000000;
        if(b>=v-1) return 0;
        Z e=min(b*(J+2),cap[b]-K);
        Z crossing=div_up(K*(v-K)-e+b,i-1);
        Z pairs=div_up(P(v)-P(K)-e*(J+1),P(i));
        return b+max(crossing,pairs);
    }
    // Calculamos el intervalo en L que admite estos pisos a partir de los
    // coeficientes del numerador, del tablero y de las incidencias.
    Z right(Z from, Z used2, Z r, Z usedr) const {
        Z k=v-3-r-K;
        if(k<J)return 0;
        Z coef[7]={};
        auto thick=[&](Z width,Z twos,Z thickness){
            Z ones=width-2*twos;
            assert(ones>=0 && ones+twos>=2 && twos>=0);
            coef[1+thickness]+=ones;
            coef[2+thickness]+=twos;
            coef[1]-=ones;
            coef[2]-=twos;
            coef[thickness]-=ones+twos-1;
        };
        thick(v-3,used2,2);
        if(r)thick(v-3-r,usedr,r);
        Z paid=0, upperL=1000000;
        for(Z i=5;i>=2;--i){
            // Aporte acumulado de masas estrictamente mayores que i.
            Z need=0;
            for(Z t=6;t>i;t--) need+=coef[t];
            assert(need>=0);
            paid+=i*need;
            if(i<=(r?r:2)+1){
                if(i<=J) need+=max<Z>(1,1+(k-2)/(i+1));
                upperL=min(upperL,upper(i,need-1));
                if(upperL<from) return 0;
            }
        }
        Z full_demand=(P(v)-P(K))/2-(from-1);
        Z free_area=(P(v-3-r)-P(K))/2;
        Z margin=free_area-full_demand+paid;
        assert(margin==from-v+used2-1+(r?usedr-1:0));
        if(2*(margin-k/2)<P(J+1))return 0;
        return upperL;
    }
    // Elegir por la izquierda del intervalo aún no verificado. El resultado
    // indica hasta qué entero se certifica sin fijar un corte previo.
    pair<Z,Z> find_cover(Z from,Z until,bool partition) const {
        auto try_witness=[&](Z r,Z h,Z g){
            return pair<Z,Z>{r?r:2, min(until,right(from,h,r,g))};
        };
        Z a=(v-3)/2;
        if(partition){
            auto ans=try_witness(0,a,0);
            if(ans.second==until)return ans;
            ans=try_witness(4,a,(v-7)/2);
            if(ans.second==until)return ans;
            if(from<until)return {0,0};
        }
        for(Z h=a;h>=0;--h){
            auto ans=try_witness(0,h,0);
            if(ans.second>=from)return ans;
            for(Z r:{4,3})for(Z g=(v-3-r)/2;g>=0;--g){
                ans=try_witness(r,h,g);
                if(ans.second>=from)return ans;
            }
        }
        cerr<<"Falta "<<v<<" "<<K<<" "<<J<<" "<<from<<" "<<until<<"\n";
        exit(1);
    }
    void walk(Z l,Z u,bool partition) const {
        Z first=max(low(),l);
        if(first>u)return;
        if(!partition){
            while(first<=u){
                auto [r,end]=find_cover(first,u,false);
                counts[r]++;
                lengths[r]+=end-first+1;
                first=end+1;
            }
        }else {
            auto [r,end]=find_cover(l,u,true);
            if(r)counts[r]++;
            else for(Z j=first;j<=u;++j)
                counts[find_cover(j,j,true).first]++;
        }
    }
};
int main(int argc,char**){
    alarm(45);
    bool partition=argc>1;
    for(Z v=18;v<1024;++v){
        prepare(v);
        for(Z K=3;K<=v-2;++K){
            Z q=v-K;
            if(partition) {
                if(K>q+1 || K*K>6*v) continue;
            }else if(K*K*q>(3*v-10)*(v-1))continue;
            for(Z J=1;J<=min(K-2,q-1);++J) {
                Region region{v,K,J};
                Z hi=v-1+(q-1)/2+P(J+1)/2;
                if(!partition)hi=min(hi,3*v-9);
                Z lo=region.low();
                if(hi<lo)continue;
                tuples++;
                points+=hi-lo+1;
                if(partition){
                    Z split=hi-(v-3)/2;
                    region.walk(v,split,true);
                    region.walk(max(v,split+1),hi,true);
                }else region.walk(lo,hi,false);
            }
        }
    }
    cout<<"Ternas admitidas "<<tuples<<" enteros "<<points<<"\n";
    for(int i=2;i<=4;++i){
        cout<<"Último espesor "<<i<<" intervalos "<<counts[i];
        if(!partition) cout<<" enteros "<<lengths[i];
        cout<<"\n";
    }
    if(!partition)assert(lengths[2]+lengths[3]+lengths[4]==points);
    cout<<"Sin cubrir 0\n";
}
