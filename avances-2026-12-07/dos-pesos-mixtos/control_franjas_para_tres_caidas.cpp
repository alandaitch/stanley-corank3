// Franjas para tres caídas. C++17 con las aserciones activas.
// Codex (OpenAI) para Alan Daitch, 29 de diciembre de 2026.
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;

int Q(int x){return x*(x-1)/2;}
int T(int x){return x*(x+1)/2;}
int ceildiv(int a,int b){assert(b>0);return a/b+(a%b>0);}
int pos(int a){return max(0,a);}

void angosto(){
    // Caso F<D, desde K=11 hasta K=103.
    int casos=0;
    for(int K=11;K<104;K+=2){
        int d=(K+1)/2,z=d-1,l=max(3*K/2+5,15*d-Q(d)-2*K+5);
        for(int k=1;k<=Q(d);k++){
            int p=max(ceildiv(k,9),ceildiv(k+2*K+5,24));
            int j=ceildiv(pos(8*p-k/3-13+2+2*((K+2)/2)),8);
            assert(19*p+25*j<=l*z-Q(d));
            assert(8*p+14*j<=(K/8)*(10+2*l-13));
            casos++;
        }
    }
    printf("F<D, pares K,k %d\n",casos);
}

// Parámetros para F>=D
int K,W,B,D,u0,Hmin,Hmax,Fmin;
long long total=0,simples=0,perfiles=0,etiquetas=0;
long long franjas=0,mixto1=0,mixto2=0,octavos=0,corto=0,ordenado=0;

int f_por_unitarios(int a){
    int v=u0-a;
    int f=ceildiv(v*W,4);
    if(a<5)return f;
    auto cota=[&](int r){
        return ceildiv((a-1)*r+2*v*(W+3+a-r),4);
    };
    return max(f,min(cota(K),cota(W+5-a)));
}

struct Orden{
    int perdida,h[104],ocho,franja;
    void inicia(bool ordenar){
        perdida=D;
        if(!ordenar){
            perdida=W+(K+2)/2;
            if(W%2)perdida=W-(B%2?B:1)+K/2;
        }
        h[0]=W;ocho=franja=0;
        for(int x=1;x<=K;x++){
            h[x]=max(B,K-x+1);
            if(ordenar&&B){
                int e=x-1;
                for(int y=x;y<=min(K,x+B-1);y++)
                    if(ceildiv(K-y,B)<=(K-y)/(y-x+1))e=y;
                h[x]=W-e;
            }
            assert(h[x]<=h[x-1]);
            if(x%8==0)ocho+=h[x]/8;
            if(x%4==0)franja+=pos(h[x]/2*2-2);
        }
    }
    int mezcla(int p)const{
        int prev=W,y=0,cap=0;
        for(int x=4;x<=K;x+=4){
            if(x%8){
                int r=x+4<=K?min(p,h[x+4]/8):0;
                y=8*r;p-=r;
            }
            int t=min(prev,h[x]/2*2);
            assert(t>=y);
            if(t-y>=4){prev=t;cap+=t-y-2;}
            else prev=y;
        }
        return p?-1:cap;
    }
    bool sirve(int k,int f,int m,int s,int c)const{
        // f,m,s,c son cotas inferiores de F, M, 2S, C.
        int x=max({f,k+s+m,D}),d=k-x;
        int r=ceildiv(2*perdida+d-3*m,8);
        int area=max(Hmin,8*k+ceildiv(3*m+x-k,2));
        int R=max(franja,ceildiv(area-3*D,4));
        int P=max(ocho,ceildiv(area-7*D,64));
        if(r<=0&&d<=2-D-2*(k==1)&&k<=R){franjas++;return true;}
        int j=max({0,ceildiv(r,3),ceildiv(d+D-2,9)});
        if(j>0&&12*j<=k&&P>=j){
            if(R>=k+4*j+2*(K/4-1)){mixto1++;return true;}
            if(mezcla(j)>=k-12*j){mixto2++;return true;}
        }
        int p=max(ceildiv(k,12),j);
        if(P<p)return false;
        if(max(2*k,c)>=19*p){octavos++;return true;}
        int d2=k-max(x,ceildiv(2*Hmin-8*(19*p-1)+k,4));
        int r2=ceildiv(2*perdida+d2-3*m,8);
        if(r2<=0&&d2<=2-D-2*(k==1)&&k<=R){corto++;return true;}
        return false;
    }
};
Orden normal,orden;

bool prueba(int k){
    if(normal.sirve(k,Fmin,0,u0-3-K,2*k)){
        simples++;return true;
    }
    perfiles++;
    if(!B)return false;
    for(int l=0;2*l<=B+5;l++){
        int i=B+5-2*l;
        for(int z=0;2*z<K;z++){
            int v=K-2*z,d=v+z,u=i+v,b=l+z;
            if(u<u0||u>=2*K+16||b<3||d<6||k>Q(d))continue;
            int j=min(v+1,B+5);
            int A=Q(u)-Q(i),G=u*b-i*l,Z=Q(b)-Q(l);
            int s=max(u-2-K-(i==0),i-u+ceildiv(2*A-max(5,j-1)*K,5));
            int f=max({D,Fmin,ceildiv(u*W-i*B-j*K,4),
                       v*(i+l-1)+max(i*d-Q(d),ceildiv((i-1)*K,4)),
                       k+i-u+ceildiv(2*(A+G-2*Z)-pos(B-6)*K,B+6)});
            int m=v*pos(l-d+1)+z*pos(i-d+1);
            int c=max(2*k,k+l*z-Q(d));
            int x=max(f,k+m+s);
            if(8*c+3*m+x-k>2*Hmax||15*k+3*m+x>2*(Hmax-K))continue;
            etiquetas++;
            if(normal.sirve(k,f,m,s,c))continue;
            if(!orden.sirve(k,f,m,s,c))return false;
            ordenado++;
        }
    }
    return true;
}

int main(){
    angosto();
    for(K=6;K<=103;K++){
        for(W=max(21,K);W<21*K;W++){
            u0=W>=70?16:20;D=W+K;B=W-K;
            Hmin=T(W)-(B?(W/B)*T(B)+T(W%B):0);
            Hmax=T(W)-T(B);
            normal.inicia(false);orden.inicia(true);
            Fmin=ceildiv(u0*W,4);
            if(B)for(int a=2;a<=min(u0-1,B+5);a++)
                Fmin=min(Fmin,f_por_unitarios(a));
            int lim=(2*Hmax-u0+3+K)/16;
            if(B)lim=min(lim,K*(K-1)/4);
            for(int k=1;k<=lim;k++){
                total++;
                if(!prueba(k)){
                    printf("Fallo K=%d W=%d k=%d\n",K,W,k);
                    return 1;
                }
            }
        }
    }
    printf("F>=D, ternas K,W,k %lld\n",total);
    printf("Sin etiqueta %lld, a desglosar %lld\n",simples,perfiles);
    printf("Con etiqueta %lld, segundo orden %lld\n",etiquetas,ordenado);
    printf("Franjas %lld, mixto %lld y %lld, ocho por ocho %lld, con alternativa %lld\n",
           franjas,mixto1,mixto2,octavos,corto);
    assert(simples+perfiles==total);
    assert(franjas+mixto1+mixto2+octavos+corto==simples+etiquetas);
}
