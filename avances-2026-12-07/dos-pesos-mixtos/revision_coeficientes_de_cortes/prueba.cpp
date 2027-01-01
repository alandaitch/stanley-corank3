// Control independiente de CFCT1, C++17 con aserciones.
#ifdef NDEBUG
#error Se requieren aserciones
#endif
#include <iostream>
#include <cassert>
#include <algorithm>
#include <numeric>
#include <vector>
#include <array>
using namespace std;
using V=vector<int>;
long long perfiles,alfa,particiones,excepciones;

int dos(int n){return n*(n-1)/2;}
void perfil(const V& otros,int s,int W,int r,int delta,int k,int h,int A){
    int rem=delta%2;
    V par,impar,P;
    (r%2?impar:par).push_back(r);
    for(int z:otros)(z%2?impar:par).push_back(z);
    auto via=[&](int v,int w){for(int t=v;t>=w;t--)P.push_back(t);};
    auto paquetes=[&](){for(int i=0;i<delta/2;i++)via(0,-1);};
    auto pares=[&](){for(int z:par)via(z,1);};
    auto impares=[&](){for(int z:impar)via(z,2);};
    if(W%2==0){
        if(r%2==0)pares();
        for(int j=0;j+1<k;j+=2){
            int v=impar[j],w=impar[j+1];
            via(v,w+1); P.insert(P.end(),2,w);
            via(w-1,1); via(w-1,1);
        }
        if(rem)via(impar.back(),0);
        if(r%2)pares();
        paquetes();
    }else{
        if(r%2)impares();
        pares();
        if(!rem && !par.empty())paquetes();
        if(r%2==0)impares();
        if(rem && k){
            via(1,0);paquetes();P.insert(P.end(),k-1,1);
        }else if(!k){
            paquetes();P.push_back(0);
        }else if(par.empty()){
            P.insert(P.end(),2,1);paquetes();P.insert(P.end(),k-2,1);
        }else P.insert(P.end(),k,1);
    }
    assert(P.size()==W && P.front()==r && P.back()<=1);
    array<int,112> H{};
    int desniveles=0,L=0,o=0,area=0;
    for(int i=0;i<W;i++){
        H[i]=W-i-P[i];
        assert(H[i]>=0 && H[i]<=s && (!i||H[i]<=H[i-1]));
        area+=H[i];
    }
    assert(area==A);
    int n=(W+1)/2;
    for(int i=0;i<n;i++){
        int a=H[2*i],b=H[2*i+1];
        assert(a-b<=1);
        desniveles+=a-b;
        L+=a-b+2*(b%2);
        o+=b%2;
    }
    assert(desniveles==h);
    if(W%2==0){
        if(!k)assert(!o);
        else assert(2*o<=impar[0]-1+2*rem);
    }else {
        int e=W-1;
        for(int c:impar)e-=c-1;
        assert(2*o<=e);
    }
    if((W-r)%2==0)assert(2*o<=W-r+1);
    for(int t:otros)if((W-t)%2==0)assert(2*o<=W-t+1);
    perfiles++;
    int piso=h+(W%2?8*(W<=24):6*(W<=18));
    int am=min((A-piso)/12,dos(s)/4);
    assert(piso<=A);
    array<int,56> m{};
    int y=0,i=0;
    for(int a=0;a<=am;a++){
        if(a){
            while(true){
                if(i==n||H[2*i+1]<y+4){y+=4;i=0;}
                assert(y+4<=s);
                if(H[2*i+1]<y+4){i=n;continue;}
                if(H[2*i+3]>=y+2||H[2*i+2]<=y)break;
                i++;
            }
            assert(m[i]<=y+4);
            m[i]=y+4;
            if(H[2*i+2]>y)m[i+1]=y+2;
            i++;
        }
        int Z=0,X=0;
        for(int j=0;j<n;j++){
            int b=H[2*j+1],u=b-m[j];
            assert(u>=0 && m[j]%2==0);
            int t=u/3;
            if(H[2*j+2]!=H[2*j+3] && u%3==0){
                int fila=H[2*j+3];
                if(fila>=m[j] && fila<b && (fila-m[j])%3==0){t--;excepciones++;}
            }
            Z+=t;
            X+=(t+b%2)/2;
        }
        int jp=piso;
        int bm=min((A-jp-12*a)/8,(dos(s)-4*a)/2);
        if(W%2==0&&W>=20&&W<=24&&bm<8){
            jp=h+6;
            if(A<jp+12*a)continue;
            bm=min((A-jp-12*a)/8,(dos(s)-4*a)/2);
        }
        int xm=min(bm/2,max((L-jp)/4,0));
        alfa++;
        assert(Z>=bm && X>=xm);
    }
}
void visitar(int s,V& g,int suma,int k0,int reduccion){
    if(suma){
        particiones++;
        int delta=s-suma;
        for(int r=g[0];r+s<=109;r++){
            int W=s+r,k=k0+(r%2),h=k/2;
            if(W%2&&W<13)continue;
            if(W%2&&delta%2)h=k?h-1:1;
            int A=dos(W+1)-dos(r+1)-reduccion+delta/2;
            if(A>=12*W+6*s+13*h){
                continue;
            }
            perfil(g,s,W,r,delta,k,h,A);
        }
    }
    int t=min(s-suma,g.empty()?s-4:g.back());
    for(int z=1;z<=t;z++){
        g.push_back(z);
        visitar(s,g,suma+z,k0+z%2,reduccion+dos(z+1));
        g.pop_back();
    }
}

int main(){
    V p;
    for(int s=8;s<=49;s++){
        visitar(s,p,0,0,0);
        if(s%5==0||s==49)cout<<"Hasta s="<<s<<" perfiles "<<perfiles<<" valores de alfa "<<alfa<<endl;
    }
    cout<<"Particiones con deficit "<<particiones<<" reducciones "<<excepciones<<endl;
    assert(perfiles==1494888);
    cout<<"Sin discrepancias."<<endl;
}
