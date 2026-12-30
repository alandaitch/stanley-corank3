// Barrido independiente de SFIM1. C++17.
#ifdef NDEBUG
#error Se necesitan aserciones
#endif
#include <cassert>
#include <iostream>
#include <algorithm>
#include <numeric>
#include <vector>
#include <cstdint>
using namespace std;
using V=vector<int>;

long long grandes,sufijos,duplas,capacidad;
int cota(int c,int k){
    int B=12;
    if(c && k<=11)B=max(B,c+(k<=8?10:8));
    if(c>=18)B=max(B,3*c+2-2*k);
    return B;
}
void ancho(){
    for(int w=77;w<=109;w+=2)for(int k=3;k<=w+1;k++){
        int d=1-k%2,h=k/2-d,v=k-d;
        for(int c=0;c<=w-v;c+=2){
            int b=cota(c,k);
            if(b>w-3)continue;
            grandes++;
            int area=(w*w-c*(w-v)-v)/2;
            assert(area>=h+25*w-12*c-14+max(w,9*(w+3-b)));
        }
    }
}
void ensayar(const V& C,int w,int k,int l){
    int c=C.empty()?0:C[0],d=1-k%2,v=k-d,h=k/2-d,n=(w+1)/2;
    int B=cota(c,k),p=k+C.size();
    sufijos++;
    if(B>w-3)return;
    V pasos;
    for(int x:C)while(x)pasos.push_back(x--);
    if(!c && !d)pasos={1,1};
    for(int i=0;i<l;i++){
        pasos.push_back(0);pasos.push_back(-1);
    }
    assert(pasos.size()<=w);
    pasos.resize(w,1);
    int a[48]={},b[48]={},A=0,h0=0;
    for(int i=0;i<n;i++){
        a[i]=w-2*i-pasos[2*i];
        if(i+1<n)b[i]=w-2*i-1-pasos[2*i+1];
        assert(a[i]>=b[i] && a[i]<=b[i]+1 && (!i || a[i]<=b[i-1]));
        assert(b[i]%2==(i+1<n));
        A+=a[i]+b[i];
        h0+=a[i]-b[i];
    }
    assert(h==h0 && A>=(w*w-c*(w-v)-v)/2);
    int base=h+25*w-12*c-14;
    if(A>=base+max(w,9*(w+3-B)))return;
    int prima=w-1+2*d;
    a[n]=b[n]=0;
    for(int g=0;8*g<=w+3-B;g++){
        int q=4*g;
        if(g && ((w==17&&k<16)||(w==19&&k<6)))continue;
        for(int y=max(d,int(!g));2*y<=w-15;y++){
            if(w-1<max(B,12+2*y)+(g?8*g-4+2*y:2))continue;
            duplas++;
            if(g)assert(b[q-1]>=9 && b[q]>=7 && b[q+1]>=5);
            if(y)assert(q+y<=n && b[q+y-1]>=3);
            if(A>=base+72*g+2*y)continue;
            capacidad++;
            int J0=max({12,w-1-8*g-4*y,B-2*y});
            int J1=w+3-8*g-4*y;
            int alfa=max(l+1,p-1-l-d);
            if(g){
                assert(J0<=J1);
                assert(A+2*d*prima-h-J1-8*y>=72*g+(alfa>=6*g?8:60));
            }
            // Una máscara por pareja codifica bases f+4j mediante el bit j.
            int T=0,extra=0;
            uint32_t vecina=0;
            int f1=0,alto1=0;
            for(int i=n-1;i>=-1;i--){
                int f=(i==-1 ? 2*(g>0):9*(i<q));
                int tope=(i==-1 ? prima:b[i]-3*(i>=q&&i<q+y));
                uint32_t actual=0;
                for(int z=f;z<=tope-4;z+=4){
                    bool ok=z>=a[i+1];
                    if(f==f1)ok|=(z+2<=alto1);
                    if(i<0&&g)ok|=z==2||z==6;
                    if(f!=f1&&z>f1 && (z-1-f1)%4==0)
                        ok|=((vecina>>((z-1-f1)/4))&1)!=0;
                    if(ok)actual|=1u<<((z-f)/4);
                }
                if(i==q && g)assert(actual&1);
                if(i>=0)T+=__builtin_popcount(actual);
                else extra=__builtin_popcount(actual);
                vecina=actual;
                f1=f; alto1=tope;
            }
            int L=max(0,2*prima-12*extra);
            assert(12*T+72*g+11>=A+L-h-J0-8*y);
            if(g && alfa<6*g)assert(T>=5);
        }
    }
}
void rec(int w,int k,V& v,int falta){
    assert(falta>=0 && !(falta%2));
    ensayar(v,w,k,falta/2);
    int tope=min(falta,v.empty()?max(16,3*(w-1)/5):v.back());
    for(int c=2;c<=tope;c+=2){
        v.push_back(c);
        rec(w,k,v,falta-c);
        v.pop_back();
    }
}
int main(){
    ancho();cout<<"Comparaciones grandes "<<grandes<<endl;
    V v;
    for(int w=15;w<=75;w+=2)for(int k=3;k<=w+1;k++)
        rec(w,k,v,w-k+1-k%2);
    cout<<"Sufijos "<<sufijos<<", pares "<<duplas<<", posiciones "<<capacidad<<endl;
}
