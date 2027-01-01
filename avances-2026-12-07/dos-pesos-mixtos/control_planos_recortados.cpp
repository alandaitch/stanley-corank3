// Verificación de las cadenas del §9. Compilar en C++17 con aserciones.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Z = long long;
using V = vector<Z>;
using Perfil = vector<pair<int,int>>;  // Tamaño, multiplicidad.
constexpr Z q=8192, h=2*q;

Z tr(Z n){return n*(n-1)/2;}
Z raiz(Z a){
    Z r=sqrt(static_cast<double>(a));
    assert(r*r<=a&&a<(r+1)*(r+1));return r;
}

struct Caja{
    Z F, saldo, W=0, reservas=0, reg=0, dobles=0, simples=0, especial=0;
    vector<bool> libre;
    int maximo;
    Caja(int n):F(n-1),saldo(tr(n)),libre(n,true),maximo(n-1){libre[0]=false;}
    void retirar(Z x,bool normal=false){
        assert(x>=1&&x<=maximo&&libre[x]);
        libre[x]=false;--F;saldo-=x;
        if(!normal)++reservas;
        assert(reservas<=2*h);
    }
    void minimo(Z x){
        Z t=x;
        while(t<=maximo&&!libre[t])++t;
        retirar(t);
        W+=t-x;
    }
    V primera(int p){
        assert(F>p);
        V f;f.reserve(p+1);
        for(int i=maximo;int(f.size())<=p;i--)if(libre[i])f.push_back(i);
        return f;
    }
};

void probar(int n,array<Perfil,2> L,bool menor){
    Caja C(n);
    array<V,2> objetivo;
    Z masa=0,b=0;
    for(int e=0;e<2;e++){
        V& v=objetivo[e];
        v.resize(L[e][0].first-2);
        for(auto [l,c]:L[e]){
            b+=c;
            masa+=tr(l)*c;
            for(int i=0;i<l-2;i++)v[i]+=Z(c)*(l-2-i);
        }
    }
    assert(masa==tr(n));
    Z R=0,D=n;
    for(int e=int(menor);e<2;e++){
        Z be=0;
        for(auto t:L[e])be+=t.second;
        Z r=raiz(2*objetivo[e][0]);
        R+=r; D=min(D,be-1-r-2*h);
    }
    Z P=1+raiz(1+(2304*h*h)/D);
    assert(D>=40*h);
    for(int e=0;e<2;e++){
        bool minoritario=menor&&e==0;
        if(e==int(menor)){
            assert(C.W<=5255*q);
            assert(b-C.W>=R+18*h+4*h*P+tr(P+1));
        }
        V deuda=objetivo[e], a_cuenta, cobros(deuda.size(),0);
        while(!deuda.empty()||!a_cuenta.empty()){
            int p=int(deuda.size());
            V cadena(p), cola;
            if(p){
                const auto f=C.primera(p);
                const bool doble=!minoritario&&C.F>=32*h;
                const bool inicial=deuda==objetivo[e];
                const bool especial=doble&&inicial&&deuda.back()<12*h;
                const int s=p-int(especial);
                Z limite=2*C.F-18*h;
                if(!minoritario)for(int i=1;i<p;i++)
                    assert(deuda[i-1]-deuda[i]>=D);
                int k=0;
                while(k<s){
                    Z oferta=minoritario? f[p]+p-k-1:f[k+1];
                    if(doble?deuda[k]<=limite:deuda[k]<oferta)break;
                    cadena[k]=oferta;
                    ++k;
                }
                if(k){
                    C.reg+=k;
                    for(int j=0;j<=k;j++){
                        C.retirar(f[j],true);
                        C.W+=f[j]-cadena[max(0,j-1)];
                    }
                    C.maximo=int(f[k])-1;
                }
                if(doble&&k<s){
                    Z previo=a_cuenta.empty()?0:a_cuenta.front();
                    cola.resize(s-k);
                    Z piso=previo;
                    for(int j=s-1;j>=k;j--){
                        Z d=max(deuda[j]/2,previo)+1;
                        assert(d+5*h<=C.maximo&&deuda[j]>d+5*h);
                        Z x=max(d,piso+1);
                        while(x<=d+5*h&&(!C.libre[x]||!C.libre[deuda[j]-x]))++x;
                        Z y=deuda[j]-x;
                        assert(x<=d+5*h&&x>y&&y>0);
                        C.retirar(x);C.retirar(y);
                        cadena[j]=piso=x;
                        cola[j-k]=y;
                        ++C.dobles;
                    }
                    if(!k){C.minimo(cadena[0]);C.minimo(cola[0]);}
                }
                if(especial){
                    ++C.especial;cadena[p-1]=deuda[p-1];C.minimo(cadena[p-1]);
                }
                if(!doble)for(int j=p-1;j>=k;--j){
                    cadena[j]=deuda[j];
                    C.minimo(cadena[j]);
                    if(!j)C.minimo(cadena[j]);
                    ++C.simples;
                }
                deuda.resize(k);
                for(int j=0;j<k;++j)deuda[j]-=cadena[j];
                if(!deuda.empty()&&!deuda.back())deuda.pop_back();
                assert(deuda.empty()||deuda.back()>0);
            }
            cadena.insert(cadena.end(),a_cuenta.begin(),a_cuenta.end());
            for(int j=0;j<int(cadena.size());j++){
                assert(cadena[j]>0&&(!j||cadena[j-1]>cadena[j]));
                cobros[j]+=cadena[j];
            }
            a_cuenta.swap(cola);
        }
        assert(cobros==objetivo[e]);
    }
    assert(C.saldo+C.W==b&&C.especial==1);
    cout<<"n "<<n<<" b "<<b<<" D "<<D<<" P "<<P<<" especiales "<<C.especial
        <<" regulares "<<C.reg<<" dobles "<<C.dobles<<" simples "<<C.simples
        <<" desperdicio "<<C.W<<endl;
}

int main(){
#ifdef NDEBUG
#error Requiere aserciones activas
#endif
    const int z=q*q/2;
    Perfil A={{q,1},{q-1,z}},B={{q,z+q-2},{q/2,1}};
    probar(q*q-q/2,{A,B},false);
    Perfil U={{q+1,2*q-1},{q,98*q-1},{2,1}},V2={{q+1,1},{q,q*(q-1)-98*q+1}};
    probar(q*q+2,{U,V2},true);
}
