// Revisión independiente de FILAS_CON_DOS_CORTES.md, prolongando mi revisión de BANDAS_DE_TRIPLES.md. Mantener aserciones activas.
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
#include <map>
#include <vector>
#include <tuple>

constexpr int lo=-160,hi=50;
struct Rango{
    int izq=99999,der=-1;
    bool activo()const{return izq<=der;}
    void agrega(int i,int d){
       if(d+1<izq)return;
       if(der+1<i){izq=i;der=d;return;}
       izq=min(i,izq);der=max(d,der);
    }
};
using Tabla=array<Rango,hi-lo+1>;
map<array<int,4>,Tabla> cache;
const Tabla& filas(int k,int B,int x,int c){
    array<int,4> key{k,B,x,c};
    if(cache.count(key))return cache.at(key);
    vector<int> widths(B,k);
    widths.insert(widths.end(),x,k-x);
    for(int q=k-x-c;q>0;q--)widths.push_back(q);
    int r=widths.size();
    vector<Tabla> dp(r+1);
    dp[0][-lo]={0,0};
    for(int j=1;j<=r;j++){
        int w=widths[j-1];
        for(int i=0;i<j;i++){
            int h=j-i;
            bool edge=(j<=B)||(i>=B&&j<=B+x);
            auto add=[&](int delta,int L,int R){
                if(R<L)return;
                for(int s=max(0,-delta);s<=hi-lo-max(0,delta);s++){
                    auto t=dp[i][s];
                    if(!t.activo())continue;
                    auto &g=dp[j][s+delta];
                    int l=t.izq+L,r=t.der+R;
                    if(!g.activo()){g={l,r};continue;}
                    g.agrega(l,r);
                }
            };
            if(h==1||h==2)for(int n=0;n<=w/2;n++)add(-n,n*(h-1),n*(h-1));
            if(h==3){
                add(-1,1,w-1);
                if(edge)add(0,1,w);
            }
            if(h>=5&&w>=3)add(-1,2,(w/3)*h-1);
            if(h%3==0&&w>=5)add(-1,2,(h/3)*w-1);
            auto base=[&](int d,int sigma,int ancho,bool usa){
                if(ancho>w||(usa&&!edge))return;
                int libre=w-ancho;
                add(sigma,d,d+(!usa&&edge?libre*(h/3):0));
                if(libre>=5)add(sigma-1,d+2,d+libre*(h/3)-1);
            };
            if(edge&&h%6==0)base(h,h/6,3,true);
            if(edge&&j==B&&x>=3&&h%6==3)base(h,1+h/6,3,true);
            if(h>=11&&h%6==5){
                int s=h/6;
                for(int z=1;8*z<=w;z++){
                    int d=z*(17*s+7),delta=2*s*z;
                    base(d,delta,8*z,false);
                    base(d+6*s,delta+s,8*z+3,true);
                }
            }
            if(h==8)for(int s=1;6*s+5<=w;s++){
                base(17*s+7,2*s,6*s+5,false);
                base(17*s+13,2*s+1,6*s+8,true);
            }
        }
    }
    return cache.emplace(key,dp[r]).first->second;
}

long long perfiles,ampliados,detalles,restantes;
array<long long,9> clases{};
int tratar(Perfil R,int tau,int G){
    int u=R.u; int v=R.v; int t=R.t; int m=R.m; int b=R.b; int a=R.a; int W=R.W; int M=R.M; int tau1=R.tau1; int S=R.S; int k=R.k; int p=R.p; int f=R.f; int y=R.y; int D=R.D; int L=R.L; int U=R.U; int k0=R.k0; int h=R.h; int b0=R.b0; int t0=R.t0;
    S=u+t-m-b-2*tau;
    if(S<G)return 0;
    int dmin=m<3?0:mas(b-(S-G)/(m-2));
    if(t0<m&&dmin>h+1)return 0;
    k=max(k,2*(tau+t-m));
    p=min(p,W-3*m+4-2*dmin);
    if(k>p)return 0;
    U+=tau-tau1;
    int U0=u*(u-1+2*b);
    L=max({L,techo(U0-(mas(a-3)+2*b)*S,6)-u-b-t+2,techo(U0-(a+3+2*b)*S,6)+b-2*tau-b*t});
    R.k=k;R.p=p;R.U=U;R.L=L;R.tau0=tau;
    auto directo=[&](int fin){
        R.U=fin;
        if(f<W+p||(L<W+p&&f<2*(W+p)))return false;
        if(y<=0)return true;
        if(L<max(W+2*M,2*p+W+2-M))return false;
        if(fin<=-M||R.bandas(k,p))return true;
        for(int K=k;K<=p;K++)if(!R.bandas(K,K))return false;
        return true;
    };
    if(directo(U))return 1;
    if(f<W+p||(L<W+p&&f<2*(W+p)))return 8;
    if(R.borde())return 2;
    int l=tau-1-pares(v+h)-b0*(v+h)-a*h;
    if(L>=max(W+2*M,2*p+W+2-M)){
        l=max(l,1-M);
        L=max(L,pares(u)-4*(tau+M-1)-(a+1)*S/2-u-b-t+2);
        R.L=L;
        if(directo(U))return 3;
    }
    while(l<=U&&l>-M&&directo(l))l++;
    if(l>U)return 4;
    auto ok=[&](int ancho,int B,int x,int c){
       const auto &table=filas(ancho,B,x,c);
       for(int q=l;q<=U&&D<=y-q;q++){
          if(q<lo||q>hi)return false;
          auto r=table[q-lo];
          if(!r.activo()||r.izq>D||r.der<y-q)return false;
       }
       return true;
    };
    int m2=min(t-1,2*m-2),m3=min(t,3*m-3),Z=tau+t-1-m2;
    if(ok(k,W-p,0,min({W-k,p-2*Z,W/2-Z})))return 5;
    bool exact=false;
    for(int K=k;K<=p;K++){
        int B=W-K,top=min(B,K-2*Z);
        if(top<2)continue;
        if(ok(K,B,0,min(top,W/2-Z)))continue;
        exact=true;
        int B0=W-k0,z0=mas(t0-1);
        for(int x=2;x<=top;x++){
            int c=min(x,K-x-2*(tau+t-1-m3));
            if(c<0||B<B0)continue;
            int V=K-x-2*(tau+t-1-m2-z0);
            if(B==B0){
                if(x>K-2*(tau+t-z0-m)||(t0<m&&x<3*m-4))continue;
                c=min(c,V);
            }else{
                if(x<B0)continue;
                if(x==B0)c=min(c,V);
                else if(B0>min(c,V))continue;
            }
            if(c<0)continue;
            if(!ok(K,B,x,c)&&!ok(W-x,x,B,c))return 8;
        }
    }
    return exact?7:6;
}
int main(){
    for(int u=35;u<=47;u++){for(int t=3;2*t<=u+7;t++)for(int m=2;m<t;m++){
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
                perfiles++;
                int c=P.salida();
                if(c)continue;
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

                    if(!z){
                        restantes++;
                        for(int T=tau;T<=R.tau1;T++){
                            int tipo=tratar(R,T,G);
                            if(tipo==8&&clases[8]<3)cout<<"pendiente "<<u<<" "<<v<<" "<<t<<" "<<m<<" "<<b<<" "<<j<<" "<<h<<" "<<T<<endl;
                            clases[tipo]++;
                        }
                    }
                }
            }
        }
    }
    cout<<"u "<<u<<" perfiles "<<perfiles<<" refinamientos "<<detalles<<" pendientes BT "<<restantes<<" formas "<<cache.size()<<endl;
    }
    for(int i=0;i<=8;i++)cout<<"salida "<<i<<" = "<<clases[i]<<endl;
    assert(!clases[8]);
}
