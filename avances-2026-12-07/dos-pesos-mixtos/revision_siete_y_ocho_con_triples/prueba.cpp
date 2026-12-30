// Revisión de Siete y ocho unitarios con triples, adaptada de la de TD. C++17, aserciones activas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

using Perfil = vector<int>;
struct Caso { int D,y; };
using Casos = vector<Caso>;
long long recortes,listas,prelim,tras1,tras2,tras3,coef;
set<Perfil> vistos,tabla;
int W,B,T,H,q,L,l,o,sigma,kmax;
vector<int> cortes,as,cap;
int c2(int v){return v>1?v*(v-1)/2:0;}
int techo(int n,int d){ return n>0?(n+d-1)/d:n/d; }
int piso(int n,int d){return -techo(-n,d);}
int F(Caso c){ return 2*H-8*c.D+3*c.y; }

void leer(const char* fichero){
    ifstream f(fichero); assert(f);
    string linea;
    while(getline(f,linea)){
        size_t p=linea.find('|'); assert(p!=string::npos);
        istringstream a(linea.substr(0,p)),b(linea.substr(p+1));
        Perfil v;
        int i,j;char coma;
        while(a>>i)v.push_back(i);
        assert(a.eof()&&tabla.insert(v).second);
        int r=int(v.size())-1;
        assert(r<=17&&r>=13);
        // División iterativa descendente de maximales.
        set<array<int,3>> monomios;
        while(b>>i){
            b>>coma>>j;
            assert(b&&coma==','&&min({i,j,r-i-j})>=0);
            assert(monomios.insert({i,j,r-i-j}).second);
        }
        assert(b.eof());
        for(i=r;i>=0;--i){
            assert(int(monomios.size())==v[i]);++coef;
            set<array<int,3>> ant;
            for(auto e:monomios)
                for(int j=0;j<3;j++)if(e[j]){
                    --e[j]; ant.insert(e); ++e[j];
                }
            monomios.swap(ant);
        }
    }
    assert(tabla.size()==140&&coef==2296);
}

void registrar(Caso c){
    Perfil v;
    // Contar las celdas del tablero AS hasta cada diagonal.
    for(int d=0;d<W;d++){
        int num=0;
        for(int i=0;i<=d;i++) num+=cap[i]>d-i;
        v.push_back(num+(d?v.back():0));
    }
    assert(v.back()==H);
    v.push_back(H-c.D);
    v.push_back(H-3*c.D+c.y);
    vistos.insert(v);
}

vector<int> alturas(const vector<int>& orden){
    vector<int> h;
    for(int b:orden){
        int z=W-int(h.size());
        if(!b)h.push_back(z);
        else h.insert(h.end(),b,z-b);
    }
    assert(int(h.size())==W);
    h.insert(h.end(),3,0);
    return h;
}

void cuadrar(){
    vector<int> pares, imp;
    for(int i=int(cortes.size());i-->0;){
        if(cortes[i]%2)imp.push_back(cortes[i]);
        else pares.push_back(cortes[i]);
    }
    o=int(imp.size());
    as.clear();
    if(B%2)as=pares;
    if(W%2){
        imp.insert(imp.begin(),l,0);
        int e=(o+l)/2;
        for(int i=0;i<=e;i++){
            as.push_back(imp[i+e]);
            if(i<e)as.push_back(imp[i]);
        }
    }else{
        as.insert(as.end(),max(0,l-o),0);
        for(int i=0;i<o;i++){
            if(i>=o-l)as.push_back(0);
            as.push_back(imp[i]);
        }
    }
    if(B%2==0)as.insert(as.end(),pares.begin(),pares.end());
    assert(as.back()==B);
    cap=alturas(as);
    H=q=sigma=0;
    for(int i=0;i<W;i+=2){
        int a=cap[i],b=cap[i+1];
        H+=a+b;
        q+=b/2;
        if(a!=b)sigma+=2*((a%2)+(b%2));
    }
    assert(sigma==abs(o-l-(W%2)));
    L=H-4*q;
    assert(2*L<=2*W+T&&(2*L+3*sigma)%4==0);
}

// Ensayos sobre el tablero en dos etapas. Las alturas valen cero en x=W.
const int N=48;
struct Tablero{
    vector<int> h;
    vector<int> orden;
    int bloque[N*N]={};
    Tablero(const vector<int>& cortes):h(alturas(cortes)){
        orden.reserve(H);
        for(int i=W;i-->0;)
            for(int j=h[i];j-->0;){
                int z=i*N+j;
                orden.push_back(z);
                int x=i-i%3;
                bloque[z]= h[x+2]>j-j%3+2 ? 1+x/3+j/3 : W;
            }
        assert(int(orden.size())==H);
    }
    // modo -1: franjas cuadradas, 0: diagonales, 1: ambas congruencias,
    // 2 y 3: residuos en ejes, 4: diagonal de periodo cuatro.
    void probar(Casos& abiertos,bool grupos,int modo,int a,int b=0){
        if(abiertos.empty())return;
        int edad[N*N],ind[N*N]={},nc=0,M=0;
        vector<int> faltan;
        fill(edad,edad+N*N,3);
        for(int z:orden){
            int i=z/N,j=z%N;
            bool marca;
            switch(modo){
                case -1:
                    marca= bloque[z]<=a ?
                       i%3==j%3 && i%3!=0 :
                       (i%2||h[i+1]<=j) && (j%2||h[i]==j+1);
                    break;
                case 0:marca=(i+j)%3==a;break;
                case 1:marca=(i+a)%3==(j+b)%3&&(i+a)%3;break;
                case 2:marca=i%3==a;break;
                case 3:marca=j%3==a;break;
                default:marca=(i+j)%4==a;
            }
            int e=marca?0:1+min(edad[z+N],edad[z+1]);
            if(e>2)e=0;
            edad[z]=e;
            if(!e)++M;
            if(e==2){ind[z]=++nc;faltan.push_back(z);}
        }
        int gan[N*N]={},veto[N*N]={};
        if(grupos){
            bool usado[N*N]={};
            for(auto it=orden.rbegin();it!=orden.rend();++it){
                int z=*it;
                int p=ind[z],s=z>=N?ind[z-N]:0,t=z%N?ind[z-1]:0;
                if(usado[p])continue;
                int todos=(p>0)+(s>0)+(t>0);
                if(usado[s])s=0;
                if(usado[t])t=0;
                int n=(p>0)+(s>0)+(t>0);
                if(n<2)continue;
                if(n<todos){assert(p&&p<min(s?s:N*N,t?t:N*N));++recortes;}
                // Se pierde el ahorro de este grupo al retener su primer miembro.
                gan[min({p?p:N*N,s?s:N*N,t?t:N*N})-1]+=n-1;
                if(p)usado[p]=true;
                if(s)usado[s]=true;
                if(t)usado[t]=true;
            }
            for(int i=nc;i>0;--i)gan[i-1]+=gan[i];
        }
        bool marcado[N*N]={};
        int n=0;
        for(int z:faltan){
            for(int v:{z,z+N,z+1})if(h[v/N]>v%N&&!marcado[v]){
                ++veto[n+1];marcado[v]=true;
            }
            ++n;veto[n]+=veto[n-1];
            assert(M+nc-n-gan[n]<=H-veto[n]);
        }
        abiertos.erase(remove_if(abiertos.begin(),abiertos.end(),[&](Caso c){
            if(c.D>nc)return false;
            int m=H-3*c.D+c.y;
            return M+nc-c.D-gan[c.D]<=m&&m<=H-veto[c.D];
        }),abiertos.end());
    }
    void correr(Casos& a,bool grupos){
        for(int k=0;k<3;k++)probar(a,grupos,0,k);
        probar(a,grupos,1,0);
        for(int k=0;k<=W/3;k++)probar(a,grupos,-1,k);
        if(grupos){
            for(int k=0;k<3;k++){
                probar(a,true,2,k);probar(a,true,3,k);
                for(int j=0;j<3;j++)probar(a,true,1,k,j);
            }
            probar(a,true,4,0);probar(a,true,4,1);
        }
    }
};

void interpolar(Casos& a,bool segunda){
    if(a.empty())return;
    Tablero(as).correr(a,segunda);
    vector<int> c=cortes;
    c.insert(c.end(),l,0);
    int n=int(c.size());
    for(int p=1;p<=(segunda?15:2)&&!a.empty();p++){
        if(p>=2)reverse(c.begin(),c.end());
        if(p>=3)for(int j=0;j<n;j++)swap(c[j],c[(13*p+29*j+p*j)%n]);
        Tablero(c).correr(a,segunda);
    }
}

// Cotas del primer filtro. Se acumulan por y+l.
struct Cotas {int f=100000,masa=100000;};
Cotas tablaC[44][44][300];
void acumular(){
    for(int t=1;t<=min(B,2);++t)for(int d=3-t;;++d){
        int u=W+4-2*d-3*t;
        if(u+t<9)break;
        if(u>8||u+d+t<11)continue;
        for(int z=0;z<=d;z++)for(int e=0;e<=t;e++){
            int v=T-2*z-3*e,s=v+z+e;
            if(v<0||v>u||v+e==0||z+e==0||s<6)continue;
            int a=u-v,b=d-z,p=t-e;
            if(e*b+t*z+t*(t-1)-p*(p-1)>T)continue;
            int f=max({u*((W+2)/(B+3)),
                    v*(a+b+p-1)+max(a*s-c2(s),(a? piso((a-1)*T,3) : techo(-T,3))),
                    v*(b+p-1)+u*(z+e)-max(2,min(B+4,v+1))*T/2});
            int masa=u*W+5*d*t+12*(t-1);
            int idx=126+p*s+e*(u+t+d-2);
            assert(idx>=126&&idx<300);
            auto& m=tablaC[W][B][idx];
            m.f=min(m.f,f);m.masa=min(m.masa,masa);
        }
    }
    for(int i=299;i-->0;){
        auto& a=tablaC[W][B][i];
        auto b=tablaC[W][B][i+1];
        a.f=min(a.f,b.f);a.masa=min(a.masa,b.masa);
    }
}

bool criterio(Caso c){
    int D=c.D,y=c.y,x=q-D+y,f=F(c);
    if(y<=0&&D<=q&&(f+y>=sigma||f>=W+T-2))return true;
    int p=max(techo(y,8),techo(D-q,3));
    if(y<=0&&f>=W+T-2){
        if(p==1&&(T>=11||min(T,B)>=8))return true;
        if(p==2&&T>=17)return true;
    }
    if(p>0&&p<=kmax&&D>=18*p&&4*f>=2*L+3*sigma+8*(q+3*p-D))return true;
    if(y<=0)return false;
    if(y<=T*(B/3)){
        int m=y/(2*T),v=y-2*T*m;
        int falta=x-3*m*(T/2);
        // Contar columnas de pares completas que interesan al tramo derecho.
        auto k=[](int ancho){return T/2-(T-ancho)/2;};
        if(v<=T&&2*k(v)<=falta)return true;
        if(B>=6*(m+1)&&3*k((v+1)/2)<=falta)return true;
    }
    for(int h=1;3*h<=y+2;h++){
        int w=techo(y+2,h);
        if((3*h<=B&&w<=T)||(3*h<=T&&w<=B)||(3*h+w<=T+1))
            if(techo(3*h,2)*techo(w,2)<=x+1)return true;
    }
    return false;
}

Casos inicial(){
    Casos a;
    int L0=max(1,techo(W+2,B+2)-2);
    kmax=0;
    for(int j=6;j+2<=T;j+=6)kmax+=max(0,(max(B,T-j-1)-2)/6);
    for(int y=-126;y<=99;y++){
        auto dat=tablaC[W][B][126+y+l]; if(dat.f>10000)break;
        int base=dat.masa-W*(W+1)+2*H-3*(W-l);
        int f=min(100000,max({dat.f,techo(base,3),9+o-l-y}));
        if(y<=0&&f+y>=sigma&&f>=3*y+2*L-7)continue;
        int limite=piso(2*H+3*y-f,8);
        for(int D=max(1,L0+y);D<=limite;D++){
            if(!criterio({D,y}))a.push_back({D,y});
        }
    }
    return a;
}

struct Saldo{
    int X,Y,Z,G,V,A,P,M;
    int maxu,maxd,maxp;
};

struct Rectas{
    int u,d,t;
    Casos& abiertos;
    Casos& ok;
    int mc;
    vector<int> suf;
    Rectas(int u_,int d_,int t_,Casos& a,Casos& b):
        u(u_),d(d_),t(t_),abiertos(a),ok(b),mc(cortes.size()),suf(mc+1){
        for(int i=mc;i-->0;)suf[i]=suf[i+1]+cortes[i];
    }
    bool pasa(Saldo s,Caso c){
        // Se eliminan r y s de los tipos 210, 300, 400.
        int r0=s.M-c.y-s.Z,s0=c.D-mc+l+1-s.Y-s.G;
        int p=max(0,techo(-r0,2));
        if(p>min({s.Z/2,s0,s.X-3*r0-6*s0}))return false;
        int r=r0+2*p,z=s0-p,b=s.Z-2*p,a=s.X-p-3*r-6*z;
        assert(min({a,b,r,z})>=0&&3*F(c)==s.P+4*a+3*r+b);
        return true;
    }
    void seguir(int i,Saldo s,int ultimo){
        if(s.V+2*s.A>suf[i]||abiertos.empty())return;
        int lim=s.P+5*s.V+12*s.A;
        bool continuar=false;
        for(Caso c:abiertos)if(c.y<=s.M&&3*F(c)>=lim){continuar=true;break;}
        if(!continuar)return;
        if(i==mc){
            assert(s.V==0&&s.A==0);
            abiertos.erase(remove_if(abiertos.begin(),abiertos.end(),[&](Caso c){
                if(!pasa(s,c))return false;
                ok.push_back(c);return true;
            }),abiertos.end());
            return;
        }
        int c=cortes[i];
        for(int h=0;h<=t&&c2(h)<=s.A;h++)for(int b=0;b<=d;b++){
            int a=c+4-2*b-3*h;
            if(a<0||b*h>s.V||c2(b)>s.Y)break;
            int clave=h*64+b;
            if(clave<ultimo||a>u||a+h==u+t||b+h==d+t)continue;
            int n=a+b+h;
            if(n<2||n>u+d+t-6)continue;
            if(a+s.maxu>u+1||b+s.maxd>d+1||n+s.maxp>u+d+t+1)continue;
            Saldo r{s.X-c2(a),s.Y-c2(b),s.Z-a*b,s.G-a*h,s.V-b*h,s.A-c2(h),
                    s.P+c*(2*b+3*h),s.M-h*(n-2),
                    max(a,s.maxu),max(b,s.maxd),max(n,s.maxp)};
            if(min({r.X,r.Z,r.G})<0)continue;
            seguir(i+1,r,i+1<mc&&cortes[i+1]==c?clave:0);
            if(abiertos.empty())return;
        }
    }
    void correr(){
        int P=u*W;
        for(int c:cortes)P-=c*(c+4);
        seguir(0,{c2(u),c2(d),u*d,u*t,d*t,c2(t),P,t*(u+t+d-2)-l,0,0,0},0);
    }
};

void tratar(){
    ++listas;cuadrar();
    Casos abiertos=inicial();
    prelim+=abiertos.size();
    interpolar(abiertos,false);tras1+=abiertos.size();
    if(abiertos.empty())return;
    Casos a;
    for(int t=1;t<=min(B,2);t++)for(int d=3-t;;d++){
        int u=W+4-2*d-3*t;
        if(u+t<9)break;
        if(u>8||u+d+t<11)continue;
        Rectas(u,d,t,abiertos,a).correr();
    }
    tras2+=a.size();
    interpolar(a,true);tras3+=a.size();
    for(Caso c:a)registrar(c);
}

void ampliar(int libres){
    l=libres;
    tratar();
    for(int v=min(libres,cortes.back());v;--v){
        cortes.push_back(v);
        ampliar(libres-v);
        cortes.pop_back();
    }
}

// Tramo 44 a 65. Se recorren las tuplas del §4 por número de impares,
// puntos de peso alto, máximo a y partición de T entre l y cortes menores.
void margenes(){
    int n=0,sol[3]={},minG=100000,minQ=100000;
    for(int U:{9,10})for(int V=17;V<=28;++V){
        int w=U+2*V;
        if(w<44||w>65)continue;
        for(int a=2;a<U;++a)for(int b=1;b<=w-7;++b){
            int r=w-b,v=U-a,h=min(a,v+1);
            int z=max({0,6-v,techo(r-v,2)});
            if(a>=3&&z>=V)continue;
            int area=c2(w+1);
            for(int k=w;k>0;k-=b)area-=c2(min(b,k)+1);
            int caben=0;
            for(int x=0;x+8<=r;x+=6){
                int y=max(b,r-x-7);
                for(int arriba=14;arriba<=y;arriba+=12)++caben;
            }
            for(int c=0;c<=r;++c)for(int j=c%2;j<=c+1-b%2;j+=2){
                int l=r-c,o=j+b%2;
                assert((o+l)%2==w%2&&o<=r+1-l);
                ++n;
                int resto=max(0,z+piso(v-l-o+(a%2),2));
                int f=v*V+(a-2)*z+l-(h-2)*resto;
                int Kmax=U*(U-2)-a*(a-2)-a%2;
                int g=f-(o-l+Kmax),A=o-l+U;
                int sig=abs(o-l-w%2),margen=f+3*g-2*w-sig;
                minG=min(minG,g);minQ=min(minQ,margen);
                assert(g>=0&&margen>=0);
                if(r==7){ assert(5*V>=w+r-2);continue; }
                if(f>=w+r-2||A>=sig)continue;
                int p=1+(sig-A-1)/8;
                assert(p<=2&&p<=caben&&g>=8*p);
                assert(margen>=24*p&&techo(2*area-4*(w+r-3)+3*A,8)>=24*p);
                assert(2*area-4*(w+r-3)+3*A>=192*p);
                ++sol[p];
            }
        }
    }
    cout<<"Tuplas 44 a 65 "<<n<<", p=1 "<<sol[1]<<", p=2 "<<sol[2]<<endl;
    cout<<"Mínimo g0 "<<minG<<", mínimo f+3g0-2W-sigma "<<minQ<<endl;
    assert(n==1820929&&sol[1]==273&&sol[2]==36);
}

int main(int argc,char**argv){
    assert(argc==2);
    margenes();
    leer(argv[1]);
    cout<<"Tabla "<<tabla.size()<<" vectores y "<<coef<<" coeficientes\n";
    cout<<"W listas inicial serie1 parejas serie2 vectores (acumulados)\n";
    for(W=11;W<=43;++W){
        for(B=1;B<=W-7;++B){
            T=W-B;acumular();
            cortes={B};
            ampliar(T);
        }
        cout<<W<<" "<<listas<<" "<<prelim<<" "<<tras1<<" "<<tras2<<" "<<tras3<<" "<<vistos.size()<<endl;
    }
    int fuera=0;
    for(auto&v:vistos)if(!tabla.count(v)){
        for(int x:v)cout<<x<<" ";
        cout<<endl;fuera++;
    }
    cout<<"Grupos recortados "<<recortes<<endl;
    cout<<"Ausentes en tabla "<<fuera<<endl;
    assert(fuera==0);
    assert(listas==2124980&&prelim==6803937&&vistos==tabla);
}
