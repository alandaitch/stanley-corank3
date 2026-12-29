// Recorrido del tramo 48..139. Compilar con C++17 y aserciones activas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
using namespace std;

struct Datos {
    int u,v,t,m,b, tau0,tau1, F,y,D,L, km,kM, sup;
    int a() const {return u-v;}
    int W() const {return u+2*b+3*t-4;}
};
int pares(int n){return n*(n-1)/2;}
int techo(int n,int d){
    assert(d>0);
    return n/d+(n%d>0);
}
long long perfiles,detalles;
array<long long,7> cuenta;

// Zona de bandas para un intervalo [k,K] de anchos del tablero.
bool bandas(const Datos &f, int k, int K){
    int W=f.W(), M=W/3, B=W-K, U=f.sup;
    int Z=f.tau0+max(0,f.t+1-2*f.m);
    int c=min({W-k,K-2*Z,(W-2*Z)/2});
    if(c<0)return true; // El intervalo no puede contener el ancho real.
    int bajos=B/3;
    int area=k*(W+max(0,B-c))/2;
    int total=0;
    for(int z=0;z<=min(6,k/8);++z){
        if(z){
            int altura=max(B,W-8*z+1-c);
            if(altura<11)break;
            total+=(altura-5)/6;
        }
        int s=min(max(0,techo(M-bajos+U,2)),total);
        int s0=min(s,(max(f.D,(f.m-1)*k)-7*z)/17);
        if(s0<z||2*s0<=U)continue;
        int e=max(f.L-U,area-3*(f.y+M))-2*K-W+3*s-27*z;
        if(e<0||f.L<W+20*z+s+2*M)continue;
        auto capacidad=[&](int n){
            int res=0;
            for(int i=1;i<=min(n,M);++i){
                int base=i<=bajos?k:min(k-1,W-3*i-c);
                res+=max(0,base-8*z);
            }
            return res;
        };
        if(s0<s&&capacidad(2*s0-U+bajos)<16)continue;
        int n=2*s-U+bajos, resto=max(0,f.y+M-17*s-7*z);
        if(3*max(0,M-n)*max(0,resto-capacidad(bajos))<=(n-bajos)*e||
           capacidad(n)>=f.y-U-17*s-7*z)return true;
    }
    return false;
}

// Salida directa o bandas. 0 indica que hacen falta más datos.
int directo(const Datos &f,bool separar){
    int W=f.W(),k=f.km,K=f.kM;
    if(k>K)return 1;
    if(f.F<W+K||(f.F<2*(W+K)&&f.L<W+K))return 0;
    if(f.y<=0)return 2;
    if(f.L<max(W+2*(W/3),2*K+W+2-W/3))return 0;
    if(f.sup<=-(W/3))return 3;
    if(bandas(f,k,K))return 4;
    if(!separar)return 0;
    for(int i=k;i<=K;++i)if(!bandas(f,i,i))return 0;
    return 5;
}

// Borde de la recta A con más unitarios. j,h cuentan exteriores triples y dobles.
bool borde(const Datos &f,int j,int h){
    int k=f.v+3*j+2*h, B=f.W()-k;
    if(k<8||B<=0)return false;
    const int resto=B%3, t0=f.t-j;
    int rmax=1+pares(f.v+h)+(f.b-h)*(f.v+h)+f.a()*h;
    int bajo=f.tau0-rmax;
    if(k*(B-2)>=3*f.y&&f.L>=f.W()+3*k-3*max(1,techo(f.D+bajo,k)))
        bajo=max(1,bajo);
    int tA=max(0,t0-1);
    int alto=k-2*(f.tau0+f.t-1-tA-(f.m-1));
    int otro=alto+2*min(f.m-1,f.t-f.m);
    for(int sig=bajo;sig<=f.sup;++sig){
        bool hecho=false;
        for(int c=max(0,-sig);c<=min(11,k/3);++c){
            int P=sig+1+c;
            int suma=0;
            bool disponible=true;
            for(int i=1;i<=c;++i){
                int n=k+resto-3*i-alto;
                if(n<1)disponible=false;
                suma+=n;
            }
            if(disponible&&6*P<=B&&f.D>=6*P+2+c&&
               f.y-sig<=k*(B/3)-1+suma){hecho=true;break;}
            if(f.m<=t0)continue;
            // Colocar una recta de m triples justo a la izquierda de A.
            int salto=resto?1:0;
            int libres=max(0,min({c-salto,(3*f.m-4+resto)/3-salto,P-1}));
            P-=libres;
            if(6*P>B||f.D<6*P+2+c)continue;
            disponible=true;
            for(int x=3*f.m-4;x<=alto&&disponible;++x){
                int tramo=0;
                for(int i=1;i<=c;++i){
                    int n=3*i<=x+resto?k-x-1:k+resto-3*i-(otro-x);
                    if(salto<i&&i<=salto+libres)++n;
                    if(n<1)disponible=false;
                    tramo+=n;
                }
                if(f.y-sig>k*(B/3)-1+tramo)disponible=false;
            }
            if(disponible){hecho=true;break;}
        }
        if(!hecho)return false;
    }
    return true;
}

void recorrido(int u){
    for(int v=0;v<=u-2;++v){
        int a=u-v;
        for(int t=3;2*t<=v+9;++t)for(int m=2;m<t;++m){
            int tau0=max((m-1)*(t-m),techo((t-1)*(t-m),m));
            int tope=pares(t-1)-pares(m-1);
            for(int b=0;2*t+b<=v+9;++b){
                int S=u+t-m-b-2*tau0;
                if(S<max(0,a-4))continue;
                int tau1=min(tope,tau0+(S-max(0,a-4))/2);
                if(tau0>tau1)continue;
                ++perfiles;
                int W=u+2*b+3*t-4;
                int F=techo(W*v,3);
                int y=t*(u+b+t-2)-m*(m-2);
                int L=max(techo(u*(u-1)-max(0,a-3)*S,6),techo(2*a*v,3))-u-b-t+2;
                int k=max({8,v+3*(t-m),2*(tau0+t-m)});
                int K=W-max(a-4,3*m-4);
                int D=max((m-1)*k,(t-m)*u+m*(2*tau0-t+2)-t-tau0);
                Datos f={u,v,t,m,b,tau0,tau1,F,y,D,max(L,techo(F-y,2)),k,K,tau1};
                int res=directo(f,false);
                if(res){++cuenta[res];continue;}
                ++cuenta[0];
                for(int j=t-m;j<=t;++j)for(int h=0;h<=b;++h){
                    int t0=t-j,b0=b-h,s=v+j+h,k0=v+3*j+2*h;
                    if(s<6)continue;
                    int G=t0?a-1:max(0,a+2*b0-4);
                    if(G>S)continue;
                    ++detalles;
                    Datos g=f;
                    g.km=max(k,min(k0,a-1+3*(t-m)));
                    g.kM=min(K,k0);
                    g.tau1=min(tau1,tau0+(S-G)/2);
                    g.F=max(F,a*s-pares(s)+v*(a+b0+t0-1));
                    g.y=t0*s+j*(a+b0+t0+s-2)-(m>t0?m*(m-2):0)-h*max(0,a-s+1);
                    g.D=max({D,(m-1)*g.km,t*(u-1)-t0*(a-1)-m*(S-G)-g.tau1});
                    g.L=max(L,techo(g.F-g.y,2));
                    g.sup=g.tau1-h*max(0,a-s+1)-(!t0&&a+2*b0>=3);
                    int z=directo(g,true);
                    if(!z&&g.F>=f.W()+g.kM&&
                       (g.F>=2*(f.W()+g.kM)||g.L>=f.W()+g.kM)&&borde(g,j,h))z=6;
                    if(!z){
                        fprintf(stderr,"Pendiente u,v,t,m,b,j,h = %d %d %d %d %d %d %d\n",u,v,t,m,b,j,h);
                        exit(1);
                    }
                    ++cuenta[z];
                }
            }
        }
    }
}
int main(){
    for(int u=48;u<=139;u++){
        recorrido(u);
        if(u==48||u%10==9)printf("Hasta u=%d, perfiles %lld, refinamientos %lld\n",u,perfiles,detalles);
    }
    puts("Desglosados, descartes, y no positivo, suficientes cuadrados, bandas, bandas por ancho, borde");
    for(unsigned i=0;i<cuenta.size();++i)printf("%s%lld",i?" ":"",cuenta[i]);
    puts("");
}
