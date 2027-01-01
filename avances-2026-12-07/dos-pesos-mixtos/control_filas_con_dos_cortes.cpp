// Recorrido del tramo 35..47. Compilar con C++17 y aserciones activas.
#include <algorithm>
#include <array>
#include <map>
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

// Un intervalo alcanzable por diferencia de edades. Los índices
// codifican diferencias desde -160 hasta 50, ambos inclusive.
const int L=160,U=50;
struct Par{int lo=10000,hi=-10000;};
using Row=array<Par,L+U+1>;
map<array<int,4>,Row> cache;

const Row &cubrir(int k,int B,int x,int c){
    auto key=array<int,4>{k,B,x,c};
    auto p=cache.find(key);
    if(p!=cache.end())return p->second;
    Row d[200];
    d[0][L]={0,0};
    int n=B+x+max(0,k-x-c);
    assert(n<200&&x<k&&min({B,x,c})>=0);
    for(int j=1;j<=n;j++){
        int w=(j<=B?k:j<=B+x?k-x:k-j+B-c+1);
        int r=(j<=B?j:j<=B+x?j-B:0);
        bool esquina=j==B&&x>=3;
        auto agregar=[&](int h,int s,int l,int a){
            if(h>j||l>a)return;
            auto &f=d[j-h],&g=d[j];
            for(int i=max(0,-s);i<=L+U-max(0,s);i++)if(f[i].lo<=f[i].hi){
                int lo=f[i].lo+l, hi=f[i].hi+a;
                Par &t=g[i+s];
                if(lo<=t.hi+1&&hi>=t.lo-1)t={min(t.lo,lo),max(t.hi,hi)};
                else if(hi>t.hi)t={lo,hi};
            }
        };
        // Marcas, dominós, cuadrados, franjas ordinarias.
        agregar(1,0,0,0);
        for(int i=1;2*i<=w;i++){
            agregar(1,-i,0,0);agregar(2,-i,i,i);
        }
        agregar(3,-1,1,w-1);
        if(r>=3)agregar(3,0,1,w);
        // Franjas con tres columnas comunes, en las dos orientaciones.
        if(w>=5)for(int i=2;3*i<=j;i++)agregar(3*i,-1,2,w*i-1);
        if(w>=3)for(int h=5;h<=j;h++)agregar(h,-1,2,(w/3)*h-1);
        // Rectángulos solos o con franjas en el sobrante.
        auto bloque=[&](int h,int ancho,int D,int S,bool obligatorio){
            if(h>j||ancho>w)return;
            int rest=w-ancho;
            if(r>=h&&!obligatorio)agregar(h,S,D,D+(h/3)*rest);
            else agregar(h,S,D,D);
            if(rest>=5)agregar(h,S-1,D+2,D+(h/3)*rest-1);
        };
        for(int i=1;6*i<=r;i++)bloque(6*i,3,6*i,i,true);
        if(esquina)for(int i=0;6*i+3<=r;i++)bloque(6*i+3,3,6*i+3,i+1,true);
        for(int s=1;6*s+5<=j;s++)for(int z=1;8*z<=w;z++){
            int h=6*s+5;
            bloque(h,8*z,z*(17*s+7),z*2*s,false);
            if(r>=h)bloque(h,8*z+3,z*(17*s+7)+6*s,z*2*s+s,true);
        }
        for(int s=1;6*s+5<=w;s++){
            bloque(8,6*s+5,17*s+7,2*s,false);
            if(r>=8)bloque(8,6*s+8,17*s+13,2*s+1,true);
        }
    }
    return cache[key]=d[n];
}

array<long long,8> salidas;
long long abiertos;
bool margen(const Datos &f){
    return f.F>=f.W()+f.kM&&(f.F>=2*(f.W()+f.kM)||f.L>=f.W()+f.kM);
}
bool cuadrados(const Datos &f){
    int W=f.W(),M=W/3;
    return f.L>=max(W+2*M,2*f.kM+W+2-M);
}
bool banda_fija(Datos f,int sig){
    f.sup=sig;
    if(bandas(f,f.km,f.kM))return true;
    for(int i=f.km;i<=f.kM;++i)if(!bandas(f,i,i))return false;
    return true;
}

// Índices de salida de cada valor exacto de tau, según el texto.
int probar(Datos g,int j,int h,int tau){
    int W=g.W(),M=W/3,u=g.u,a=g.a(),b=g.b,t=g.t,m=g.m,v=g.v;
    int t0=t-j,b0=b-h,s=v+j+h;
    int S=u+t-m-b-2*tau;
    int G=t0?a-1:max(0,a+2*b0-4);
    if(G>S)return 0;
    int bM=m>=3?max(0,b-(S-G)/(m-2)):0;
    if(t0<m&&bM>h+1)return 0;
    g.tau0=g.tau1=tau;
    g.km=max(g.km,2*(tau+t-m));
    g.kM=min(g.kM,W-3*m+4-2*bM);
    if(g.km>g.kM)return 0;
    int U0=u*(u-1)+2*u*b;
    g.L=max({g.L,
             techo(U0-(max(0,a-3)+2*b)*S,6)-u-b-t+2,
             techo(U0-(a+3+2*b)*S,6)+b-2*tau-b*t});
    g.sup=tau-h*max(0,a-s+1)-(!t0&&a+2*b0>=3);
    if(directo(g,true))return 1;
    if(!margen(g))return -1;
    if(borde(g,j,h))return 2;
    int low=tau-1-pares(v+h)-b0*(v+h)-a*h;
    if(cuadrados(g)){
        low=max(low,1-M);
        g.L=max(g.L,pares(u)-4*(tau+M-1)-(a+1)*S/2-u-b-t+2);
        if(directo(g,true))return 3;
    }
    if(low> -M)while(low<=g.sup&&banda_fija(g,low))low++;
    if(low>g.sup)return 4;

    auto vale=[&](int k,int B,int x,int c){
        if(low<-L||g.sup>U)return false;
        const Row &d=cubrir(k,B,x,c);
        for(int sig=low;sig<=g.sup;sig++){
            int techoD=g.y-sig;
            if(techoD<g.D)continue;
            Par p=d[L+sig];
            if(p.lo>g.D||p.hi<techoD)return false;
        }
        return true;
    };
    int Z=tau+max(0,t+1-2*m),k=g.km,K=g.kM;
    if(vale(k,W-K,0,min({W-k,K-2*Z,W/2-Z})))return 5;
    bool dos=false;
    int B0=W-v-3*j-2*h;
    for(int i=k;i<=K;i++){
        int B=W-i,xMax=min(B,i-2*Z);
        if(xMax<2||vale(i,B,0,xMax))continue;
        dos=true;
        for(int x=2;x<=xMax;x++){
            int c=min(x,i-x-2*(tau-1+max(0,t+3-3*m)));
            if(B0>0){
                int A=max(0,t0-1),m2=min(t-1,2*m-2);
                int resto=i-x-2*(tau+t-1-A-m2);
                if(B==B0){
                    if(x>i-2*(tau+t-A-m)||(t0<m&&x<3*m-4))continue;
                    c=min(c,resto);
                }else if(x<B0)continue;
                else if(x==B0)c=min(c,resto);
                else if(B0>min(c,resto))continue;
            }
            if(c<0)continue;
            if(!vale(i,B,x,c)&&!vale(W-x,x,B,c))return -1;
        }
    }
    return dos?7:6;
}

// Se retoma la enumeración de Bandas de triples, con las mismas pruebas iniciales.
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
                        ++abiertos;
                        for(int tau=g.tau0;tau<=g.tau1;tau++){
                            int salida=probar(g,j,h,tau);
                            if(salida<0){
                                fprintf(stderr,"Pendiente u,v,t,m,b,j,h,tau = %d %d %d %d %d %d %d %d\n",
                                        u,v,t,m,b,j,h,tau);
                                exit(1);
                            }
                            ++salidas[salida];
                        }
                    }
                    else ++cuenta[z];
                }
            }
        }
    }
}
int main(){
    puts("u perfiles refinamientos abiertos valores_tau formas (acumulados)");
    for(int u=35;u<=47;u++){
        recorrido(u);
        long long total=0;
        for(auto i:salidas)total+=i;
        printf("%d %lld %lld %lld %lld %zu\n",u,perfiles,detalles,abiertos,total,cache.size());
    }
    puts("Salidas por valor exacto de tau, de cero a siete");
    for(unsigned i=0;i<salidas.size();++i)printf("%s%lld",i?" ":"",salidas[i]);
    puts("");
}
