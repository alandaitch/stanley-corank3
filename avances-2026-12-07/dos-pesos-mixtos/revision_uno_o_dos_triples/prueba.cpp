// Control independiente de la nota UNO_O_DOS_TRIPLES. Mantener activas las aserciones.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
using namespace std;

int techo(int x,int y){assert(y>0);return x/y+int(x%y>0);}
int elige(int n){return n*(n-1)/2;}
int mas(int n){return max(n,0);}

struct Limites{int f,g,G;};

struct Datos{
    int u,d,t,a,b,p,v,z,e,W,s,k,K,Z,G,M;
    Datos(int U,int D,int T,int A,int B,int P): u(U),d(D),t(T),a(A),b(B),p(P){
        v=u-a;z=d-b;e=t-p;
        W=u+2*d+3*t-4;
        s=v+z+e;k=s+z+2*e;K=min(W,k);
        Z=K-(d*t-b*p)-2*(elige(t)-elige(p));
        G=p*s+e*(u+d+t-2);
        M=u*(d+t-1)-a*(b+p-1);
    }
    Limites cotas(int c,int B=0) const{
        // Criterio de pérdidas. Se redondea hacia abajo la pérdida, siempre no negativa.
        int perdida=max(2,c)*K/2;
        if(B){
            perdida=K;
            for(int i=3;i<=min(B,c);i++){
                int m=(B-i)/2+2;
                perdida=max(perdida,i*K*(m-1)/(2*m+i-4));
            }
        }
        auto P=[&](int n){return max((n+1)*(n+1)/4,n*max(2,c)/2);};
        int perdidaZ=P(Z);
        if(e==2)for(int i=1;i<=min(c,Z);i++){
            int j=min(z+1,d);
            if(B){
                if(i+2>B)break;
                j=min(j,(B-i-2)/2);
            }
            perdidaZ=max(perdidaZ,i*(j+1)+P(Z-i));
        }
        int base=v*(a+b+p-1);
        int f=max({M-min(perdida,perdidaZ),base+a*s-elige(s),base+a*(z+e)-K,
                   base+techo((a-1)*k,3),techo(v*W+(a-c)*K,3)});
        int g=mas(f+v-Z-2*(elige(u)-elige(a))-(u*t-a*p))-G;
        return {f,g,G};
    }
};

bool simple(int W,int T,Limites l,int diferencia=22){
    return l.f+2>=W+T && ((l.g>=0 && l.f+3*l.g+7>=2*W+T) ||
            l.f+l.g>=2*W+T+diferencia || (!(W%2) && l.f-l.G>=2*W+diferencia));
}
bool zonas(int W,int B,Limites l){
    int T=W-B;
    if(l.f+2<W+T)return false;
    // Se calcula por la cantidad máxima de cuadrados faltantes, primero entera.
    int y=mas(-l.g);
    int faltan=mas(2*W+T-l.f+3*y)/8;
    int p=max(techo(faltan,3),techo(y,8));
    if(!p)return true;
    int h=W*(W+1);
    for(int n=W;n>0;n-=B)h-=min(B,n)*(min(B,n)+1);
    if(h<144*p+2*W+T+22)return false;
    int disponibles=0;
    for(int j=0;j+8<=T;j+=6)
        for(int y=0;y+8<=max(B,T-j-7);y+=6)disponibles++;
    return disponibles>=p;
}

void confirmar(int t,int umbral){
    long long extremos=0, puntos=0, pendientes=0, segundas=0, zonasUsadas=0;
    long long sinResolver=0;
    for(int e=0;e<=t;e++)for(int v=0;v<=16;v++){
        if(v+e==0)continue;
        int p=t-e,zmin=max(int(!e),6-v-e);
        auto maxB=[&](int z){
            int k=v+2*z+3*e;
            return !e?k+elige(v)+3:(k-z*t-2*(elige(t)-elige(p)))/e;
        };
        for(int u=max(9,v+2);u<=90;u++){
            int a=u-v,c=min(a,v+1);
            for(int extremo=0;extremo<=1;extremo++){
                ++extremos;
                auto margenes=[&](int z){
                    int b=extremo*maxB(z);
                    Datos D(u,z+b,t,a,b,p);
                    int W=D.W,k=D.k;
                    if(u==90){
                        int f=a*(z+e)-k+v*(a+b+p-1);
                        return array<int,3>{f-D.G-3*W-22,0,0};
                    }
                    // Se duplican las desigualdades para evitar redondeos.
                    int F=2*D.M-max(2,c)*k;
                    int g=F+2*(v-k+t*z-2*(elige(u)-elige(a))-(u*t-a*p)-D.G);
                    return array<int,3>{F-2*(W+k-2)+80*int(u==9&&v==4),g,F+3*g-2*(2*W+k-7)};
                };
                int z=(u==90?zmin:128);
                auto ini=margenes(z),fin=margenes(z+1);
                for(int j=0;j<3;j++)assert(ini[j]>=0 && fin[j]>=ini[j]);
            }
            if(u==90)continue;
            for(int z=zmin;z<128;z++)for(int b=0;b<=maxB(z);b++){
                Datos D(u,b+z,t,a,b,p);
                int d=D.d,W=D.W;
                if(W<umbral||d+t<3)continue;
                if(!e && b>=D.k+elige(v) && W>=umbral+2)continue;
                assert(D.Z>=0);
                puntos++;
                auto L=D.cotas(c);
                if(simple(W,D.K,L))continue;
                pendientes++;
                for(int h=0;h<=t;h++)for(int i=0;i<=a;i++)for(int j=0;j<=d;j++){
                    int B=i+2*j+3*h-4, T=W-B;
                    if(B<max(t,W-D.K)||T<7||i+j+h<2)continue;
                    Datos Q(u,d,t,i,j,h);
                    if(Q.Z<0 || Q.s<6 || Q.v+Q.e==0 || Q.z+Q.e==0)continue;
                    if(i!=a||j!=b||h!=p)
                        if(B>D.k || mas(i-v)+mas(j-z)+mas(h-e)>1)continue;
                    segundas++;
                    auto LS=Q.cotas(min(a,Q.v+1),B);
                    Limites l{max(L.f,LS.f),max(L.g,LS.g),min(L.G,LS.G)};
                    if(simple(W,T,l,mas(-l.g)<=2*T*(B/6)?18:22))continue;
                    if(zonas(W,B,l)){zonasUsadas++;continue;}
                    if(sinResolver++<10)cout<<"pendiente "<<u<<" "<<v<<" "<<p<<" "<<z<<" "<<b<<" W="<<W<<" B="<<B<<
                     " i,j,h="<<i<<","<<j<<","<<h<<" f,g,G="<<l.f<<","<<l.g<<","<<l.G<<endl;
                }
            }
        }
    }
    cout<<"t="<<t<<" extremos="<<extremos<<" tuplas="<<puntos<<" pendientes="<<pendientes<<" opciones="<<segundas
        <<" resueltas por zonas="<<zonasUsadas<<" sin resolver="<<sinResolver<<endl;
    if(umbral==44)assert(sinResolver==0);
}
// Muestras sistemáticas de las franjas del apartado 3.
void franjas(){
    int interiores=0, borde=0;
    for(int h=1;h<=4;h++){
        int n=1;
        for(int j=0;j<h;j++)n*=12;
        for(int mascara=0;mascara<n;mascara++){
            int S=0, dato=mascara;
            bool presente[13][16]{}, marca[13][16]{};
            // x mide distancia al extremo derecho, comienza en 1.
            for(int j=0;j<h;j++){
                int w=3+(dato%12);dato/=12;S+=w;
                for(int y=3*j;y<3*j+3;y++)for(int x=1;x<=w;x++){
                    presente[y][x]=true;
                    marca[y][x]=(x==1 || (x==2&&y==3*h-1) || (x>3&&y%3==2));
                }
            }
            int unos=0,doses=0;
            for(int y=0;y<3*h;y++)for(int x=1;x<15;x++){
                if(!presente[y][x]||marca[y][x])continue;
                if(marca[y][x-1]||marca[y+1][x])unos++;
                else {
                    assert(x>=2 && y+2<=3*h);
                    assert(presente[y][x-1] && presente[y+1][x]);
                    assert(marca[y][x-2]||marca[y+1][x-1]||marca[y+2][x]);
                    doses++;
                }
            }
            assert(unos==S && doses==S-1);interiores++;
        }
    }
    for(int T=7;T<=150;T++)for(int v=1;v<=2*T;v++){
        int inhabilitados=0;
        for(int x=0;x+1<T;x+=2)for(int y=0;y<6;y+=2){
            if(x+1>=T-(v+int(y<3))/2)inhabilitados++;
        }
        assert(4*inhabilitados<=3*v+9);borde++;
    }
    cout<<"muestras de franjas interiores="<<interiores<<" de borde="<<borde<<endl;
}
int main(){
    franjas();
    confirmar(1,44);
    confirmar(2,44);
}
