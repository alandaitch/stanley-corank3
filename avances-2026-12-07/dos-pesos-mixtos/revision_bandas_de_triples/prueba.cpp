// Revisión independiente de BANDAS_DE_TRIPLES.md. Mantener aserciones activas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
using namespace std;

int mas(int x){return max(0,x);}
int pares(int n){return n*(n-1)/2;}
int techo(int a,int b){assert(b>0);return a/b+(a%b>0);}

struct Perfil{
    int u,v,t,m,b,a,W,M,tau0,tau1,S,Lini;
    int k,p,f,y,D,L,U;
    // Solo para la comprobación de borde de A.
    int k0=0,h=0,b0=0,t0=0;

    bool bandas(int izq,int der) const{
        int Z=tau0+mas(t+1-2*m);
        int c=min({W-izq,der-2*Z,W/2-Z});
        if(c<0)return true;
        int B=W-der, bmin=B/3;
        int area=izq*(W+mas(B-c))/2;
        int capacidad=0;
        for(int z=0;z<=6 && 8*z<=izq;z++){
            if(z>0){
                int alto=max(B,W-8*z+1-c);
                if(alto<11)break;
                capacidad+=(alto-5)/6;
            }
            int s=min(capacidad,techo(mas(M-bmin+U),2));
            int pisoD=max(D,izq*(m-1));
            if(pisoD<24*z)continue;  // necesario para s0 >= z
            int s0=min(s,(pisoD-7*z)/17);
            if(s0<z||2*s0<=U||L<W+20*z+s+2*M)continue;
            int e=max(L-U,area-3*(y+M))-2*der-W+3*s-27*z;
            if(e<0)continue;
            int n=2*s-U+bmin;
            auto P=[&](int filas){
                int salida=0;
                for(int i=0;i<min(M,filas);i++){
                    int ancho=i<bmin?izq:min(izq-1,W-3*(i+1)-c);
                    salida+=mas(ancho-8*z);
                }
                return salida;
            };
            if(s!=s0&&P(n-2*(s-s0))<16)continue;
            int V=mas(y+M-17*s-7*z);
            if(3LL*mas(M-n)*mas(V-P(bmin))<=1LL*(n-bmin)*e)return true;
            if(P(n)>=y-U-17*s-7*z)return true;
        }
        return false;
    }
    bool borde() const{
        if(k0<8||k0>=W)return false;
        int B=W-k0,rho=B%3;
        int lo=tau0-1-pares(v+h)-b0*(v+h)-a*h;
        int C=k0-2*(tau0+t-m-mas(t0-1));
        int C2=C+2*min(m-1,t-m);
        bool negativos=(3*y<=k0*(B-2)&&L>=W+3*k0-3*max(1,techo(D+lo,k0)));
        auto sigma_valido=[&](int sigma){
            for(int c=mas(-sigma);c<=min(11,k0/3);c++){
                auto intento=[&](int largo,int el){
                    int P=sigma+1+c-el;
                    assert(P>=1);
                    if(6*P>B||D<6*P+2+c)return false;
                    int topo=k0*(B/3)-1;
                    for(int i=1;i<=c;i++){
                        int fin=3*i-rho, q;
                        if(largo<0)q=k0-fin-C;
                        else if(fin<=largo){
                            int i0=(rho>0);
                            q=k0-largo-1+int(i>i0&&i<=i0+el);
                        }else q=k0-fin-C2+largo;
                        if(q<=0)return false;
                        topo+=q;
                    }
                    return topo>=y-sigma;
                };
                if(intento(-1,0))return true;
                if(m<=t0||D<6*(sigma+1+c)+2+c)continue;
                int i0=rho>0;
                int el=mas(min({c-i0,(3*m-4+rho)/3-i0,sigma+c}));
                bool todos=true;
                for(int x=3*m-4;x<=C&&todos;x++)todos=intento(x,el);
                if(todos)return true;
            }
            return false;
        };
        for(int sigma=lo;sigma<=U;sigma++){
            if(sigma<=0&&negativos)continue;
            if(!sigma_valido(sigma))return false;
        }
        return true;
    }
    int salida() const{
        if(k>p)return 1;
        if(f<W+p||(f<2*(W+p)&&L<W+p))return 0;
        if(y<=0)return 2;
        if(L>=max(W+2*M,2*p+W+2-M)){
            if(U<=-M)return 3;
            if(bandas(k,p))return 4;
            if(k0){
                int j=k;
                while(j<=p&&bandas(j,j))j++;
                if(j>p)return 5;
            }
        }
        if(k0&&borde())return 6;
        return 0;
    }
};
void revisar(int inicio,int final){
    long long total=0,ampliados=0,detalles=0;
    array<long long,7> clases{};
    for(int u=inicio;u<=final;u++)for(int t=3;2*t<=u+7;t++)for(int m=2;m<t;m++){
        int tau=max((m-1)*(t-m),techo((t-1)*(t-m),m));
        int tope=pares(t-1)-pares(m-1);
        if(tope<tau)continue;
        for(int v=mas(2*t-9);v<=u-2;v++){
            int a=u-v,G0=mas(a-4);
            for(int b=0;b<=v+9-2*t;b++){
                int W=u+2*b+3*t-4;
                int S=u+t-m-b-2*tau;
                if(S<G0)break;
                int tau1=min(tope,tau+(S-G0)/2);
                int Lini=techo(max(u*(u-1)-mas(a-3)*S,4*a*v),6)-u-b-t+2;
                int f=techo(W*v,3), y=t*(u+b+t-2)-m*(m-2);
                int k=max({8,v+3*(t-m),2*(tau+t-m)}),p=W+4-max(a,3*m);
                int D=max((m-1)*k,(t-m)*u+m*(2*tau-t+2)-t-tau);
                Perfil P{u,v,t,m,b,a,W,W/3,tau,tau1,S,Lini,k,p,f,y,D,max(Lini,techo(f-y,2)),tau1};
                total++;
                int c=P.salida();
                if(c){clases[c]++;continue;}
                ampliados++;
                for(int t0=0;t0<=m;t0++)for(int h=0;h<=b;h++){
                    int j=t-t0,b0=b-h,s=v+h+j;
                    if(s<6)continue;
                    int G=t0?a-1:mas(a+2*b0-4);
                    if(G>S)continue;
                    Perfil R=P;
                    R.t0=t0;R.h=h;R.b0=b0;R.k0=v+2*h+3*j;
                    R.k=max(k,min(a-1+3*(t-m),R.k0));
                    R.p=min(p,R.k0);
                    R.tau1=min(tau1,tau+(S-G)/2);
                    R.f=max(f,a*s-pares(s)+v*(a+b0+t0-1));
                    R.y=t0*s+j*(u+b+t-2)-(m>t0?m*(m-2):0)-h*mas(a-s+1);
                    R.D=max({D,(m-1)*R.k,t*(u-1)-t0*(a-1)-m*(S-G)-R.tau1});
                    R.L=max(Lini,techo(R.f-R.y,2));
                    R.U=R.tau1-h*mas(a-s+1)-int(!t0&&a+2*b0>=3);
                    detalles++;
                    int z=R.salida();
                    if(!z&&clases[0]<5)cout<<"pendiente u v t m b j h = "<<u<<' '<<v<<' '<<t<<' '<<m<<' '<<b<<' '<<j<<' '<<h<<endl;
                    clases[z]++;
                }
            }
        }
    }
    cout<<"perfiles="<<total<<" ampliados="<<ampliados<<" refinamientos="<<detalles<<endl;
    for(int i=1;i<7;i++)cout<<"salida "<<i<<" = "<<clases[i]<<endl;
    cout<<"sin resolver="<<clases[0]<<endl;
    assert(!clases[0]);
}
int main(){revisar(48,139);}
