// Revisión de Cinco a ocho impares usando los controles propios de PU y TD. C++17, aserciones activas.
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
long long recortes,listas,prelim,tras1,tras2,coef;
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
        assert(r<=47&&r>=10);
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
    assert(tabla.size()==143&&coef==2519);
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

#include <map>
#include <functional>
namespace original {
constexpr int cap=72, impossible=-100000;
int choose2(int n){return n*(n-1)/2;}
int pos(int n){return max(0,n);}
using counts=array<int,8>;

struct Units {
    map<int,vector<counts>> groups;
    Units(int u) {
        // Número de rectas con 3..7 impares. Las parejas restantes
        // determinan directamente la multiplicidad del tipo 2.
        for(int a=0;a<=9;++a) for(int b=0;b<=4;++b)
        for(int c=0;c<=1;++c) for(int d=0;d<=1;++d) for(int e=0;e<=1;++e){
            counts q={0,0,choose2(u)-3*a-6*b-10*c-15*d-21*e,a,b,c,d,e};
            if(q[2]<0)continue;
            int big=0,prev=0,num=0,R=0;
            for(int i=2;i<=7;++i){
                if(q[i]){prev=q[i]>1?i:big; big=i;}
                num+=q[i];
                R+=(i/2)*q[i];
            }
            if(big>=u || prev+big>u+1 || num<u)continue;
            groups[R].push_back(q);
        }
    }
};

struct Cuts {
    // Listas descendentes por paridad y sumas de prefijos.
    int n=0, c[cap]={}, sum[cap+1]={};
    void add(int k){c[n]=k;sum[n+1]=sum[n]+k;++n;}
    int first(int higher)const {
        int j=0;
        while(j<n && c[j]>higher)++j;
        return j;
    }
    int top(int start,int many)const {
        return sum[min(n,start+many)]-sum[start];
    }
    // Suma de los mayores m elementos desde start que quedan
    // después de borrar un intervalo [p,p+k).
    int omit(int start,int many,int p,int k)const {
        if(p>=start+many)return top(start,many);
        return sum[p]-sum[start]+top(p+k,many-(p-start));
    }
};

struct Study {
    int u,d,W,pairs;
    const Units& units;
    Cuts blocks[2];
    Study(int u,int d,const Units& units):u(u),d(d),W(u+2*d-4),pairs(choose2(u)),units(units){}
    int maxmass(int i)const {return W+u-12-i;}
    int score(int parity,const counts& q,const int* offset)const{
        const auto& list=blocks[parity];
        const int m=q[2+parity],lo=offset[2+parity];
        int h=parity?(q[7]?7:q[5]?5:0):(q[6]?6:0);
        int k=q[4]*(1-parity);
        // Si hay una recta especial de 5, 6 o 7 impares, todas
        // las demás de esa paridad exceden a lo sumo 3 impares.
        if(h){
            assert(!k);
            int j=offset[h];
            if(j==list.n || list.c[j]<h-4)return impossible;
            int best=(h/2)*list.c[j]+list.omit(lo,m,j,1);
            return best-parity*pos(m-list.n+lo+1);
        }
        if(k){
            int p=offset[4];
            k=min(k,list.n-p);
            return 2*list.top(p,k)+list.omit(lo,m,p,k);
        }
        return list.top(lo,m)-parity*pos(m-list.n+lo);
    }


    int preparar(){
        int O=0;
        blocks[0].n=blocks[1].n=0;
        for(int c:cortes){
            blocks[c%2].add(c);
            if(c%2)O+=c;
        }
        return O;
    }
    int mejor(const vector<counts>& opciones,int* indice){
        int valor=impossible;
        for(const auto& q:opciones){
            valor=max(valor,score(0,q,indice)+score(1,q,indice));
        }
        return valor;
    }
};
}
int u0,d0;

set<array<int,4>> combinados;
void generar(){
    using Pieza=vector<int>;
    map<array<int,3>,Pieza> tri;
    tri[{4,1,3}]={7,101,104,106,202,205,304,401,403,502,601,700};
    tri[{5,2,4}]={1,9,104,106,108,202,207,300,304,306,402,405,504,601,603,702,801,900};
    tri[{5,3,5}]={4,9,101,106,108,202,207,303,306,404,405,500,504,601,603,702,801,900};
    tri[{5,4,6}]={4,9,101,106,108,207,302,303,306,400,404,405,504,601,603,702,801,900};
    tri[{6,1,4}]={11,101,103,106,108,110,204,209,301,306,308,402,404,407,506,601,603,605,704,801,803,902,1001,1100};
    for(auto& [key,z]:tri){
        auto [m,v,b]=key;
        set<int> s(z.begin(),z.end());
        assert(int(s.size())==c2(m)+2*m+v-b);
        int falta=0;
        for(int x=0;x<2*m;x++)for(int y=0;x+y<2*m;y++){
            int d=3;
            for(int p:s){
                assert(p/100+p%100<2*m);
                if(p/100>=x&&p%100>=y)d=min(d,p/100-x+p%100-y);
            }
            assert(d<=2);
            falta+=d==2;
        }
        assert(falta==c2(m)+b);
    }
    combinados.insert({0,0,0,0});
    // A lo sumo (W-1)/2 <= 22 parciales disponibles.
    for(auto& [clave,z]:tri){
        auto [m,v,b]=clave;
        for(auto it=combinados.begin();it!=combinados.end();++it){
            auto [j,s,d,h]=*it;
            if(j+m<=22)combinados.insert({j+m,s+v,d+b,h+c2(m)});
        }
    }
    cout<<"Triángulos "<<tri.size()<<", combinaciones "<<combinados.size()<<endl;
}

bool criterio(Caso c){
    int D=c.D,y=c.y,x=q-D+y,f=F(c);
    if(y<=0&&D<=q&&(f+y>=sigma||f>=W+T-2))return true;
    int p=max(techo(y,8),techo(D-q,3));
    if(p>0&&p<=kmax&&D>=18*p&&4*f>=2*L+3*sigma+8*(q+3*p-D))return true;
    if(y<=0||D-y<1)return false;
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

bool corrida(Caso c,int a,int n){
    if(c.D>q+9||W%2==0||o<=l+1||n<=0||(a-sigma)%4)return false;
    int total=(a-sigma)/4,cupo=(o-l-1)/2;
    for(auto &p:combinados){
        auto [m,v,b,w]=p;
        if(2*m>=n)break;
        int des=q+b-c.D;
        if(des<0||des+w>q)continue;
        if(v<=total&&total-v<=cupo-m+2*des)return true;
    }
    return false;
}
Casos inicial(original::Study&r){
    Casos a;
    int O=r.preparar(),npar=r.blocks[1].n,indice[8]={};
    for(int i=2;i<u0;++i)indice[i]=r.blocks[i%2].first(r.maxmass(i));
    bool usado=false;
    int n=0;
    for(const auto& [R,ops]:r.units.groups){
        int M=r.mejor(ops,indice);
        if(M<-10000)continue;
        int A=npar-l+2*R-u0;
        int g0=max(1-A,l+u0*d0-(O+3*npar)/2+r.pairs-3*R-M);
        if(g0>=l)continue;
        if(!usado){
            cuadrar();
            n=2*count(cortes.begin(),cortes.end(),1)-o-l;
            kmax=0;
            for(int j=6;j+2<=T;j+=6)kmax+=max(0,(max(B,T-j-1)-2)/6);
            usado=true;
        }
        for(int g=g0;g<l;g++){
            int d8=2*H-A-4*g;
            if(d8<=0)break;
            if(d8%8)continue;
            Caso c{d8/8,-g};
            assert(F(c)==A+g&&F(c)>=1);
            if(criterio(c)||corrida(c,A,n))continue;
            assert(g>=-90&&g<=80&&c.D<500);
            a.push_back(c);
        }
    }
    return a;
}

struct Saldo{
    int X,Y,Z,G,V,A,P,M;
    int maxu,maxd,maxp,maxt;
};

struct Rectas{
    int u,d,t;
    Casos& abiertos;
    Casos& ok;
    int mc;
    Rectas(int u_,int d_,int t_,Casos& a,Casos& b):
        u(u_),d(d_),t(t_),abiertos(a),ok(b),mc(cortes.size()){}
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
        if(abiertos.empty()||(i==mc&&(s.V||s.A)))return;
        int lim=s.P;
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
            if(n<2||n>u+d+t-6||a+b==u+d||h+s.maxt>t+1)continue;
            if(a+s.maxu>u+1||b+s.maxd>d+1||n+s.maxp>u+d+t+1)continue;
            Saldo r{s.X-c2(a),s.Y-c2(b),s.Z-a*b,s.G-a*h,s.V-b*h,s.A-c2(h),
                    s.P+c*(2*b+3*h),s.M-h*(n-2),
                    max(a,s.maxu),max(b,s.maxd),max(n,s.maxp),max(h,s.maxt)};
            if(min({r.X,r.Z,r.G})<0)continue;
            seguir(i+1,r,i+1<mc&&cortes[i+1]==c?clave:0);
            if(abiertos.empty())return;
        }
    }
    void correr(){
        int P=u*W;
        for(int c:cortes)P-=c*(c+4);
        seguir(0,{c2(u),c2(d),u*d,u*t,d*t,c2(t),P,t*(u+t+d-2)-l,0,0,0,0},0);
    }
};

void tratar(original::Study& r){
    ++listas;
    Casos abiertos=inicial(r);
    prelim+=abiertos.size();
    if(abiertos.empty())return;
    interpolar(abiertos,true);
    tras1+=abiertos.size();
    if(abiertos.empty())return;
    Casos a;
    for(int p=1;p<min(u0,d0)&&u0+d0-p>=11;p++){
        Rectas(u0-p,d0-p,p,abiertos,a).correr();
    }
    tras2+=a.size();
    for(Caso c:a)registrar(c);
}

void ampliar(int libres,original::Study&r){
    l=libres;
    tratar(r);
    for(int v=min(libres,cortes.back());v;--v){
        if(v>W-(12-u0+v%2))continue;
        cortes.push_back(v);
        ampliar(libres-v,r);
        cortes.pop_back();
    }
}

int main(int argc,char**argv){
    assert(argc==2);
    leer(argv[1]);
    generar();
    cout<<"Tabla "<<tabla.size()<<" vectores y "<<coef<<" coeficientes\n";
    cout<<"u d listas inicial interpolación parejas vectores (acumulados)\n";
    for(u0=5;u0<=8;++u0){
        original::Units inc(u0);
        for(d0=12-u0;d0<=21;++d0){
            W=u0+2*d0-4;
            original::Study r(u0,d0,inc);
            for(B=1;B<=W-6;++B){
                if(B>W-(12-u0+B%2))continue;
                T=W-B;cortes={B};
                ampliar(T,r);
            }
            cout<<u0<<" "<<d0<<" "<<listas<<" "<<prelim<<" "<<tras1<<" "<<tras2<<" "<<vistos.size()<<endl;
        }
    }
    int fuera=0;
    for(auto&v:vistos)if(!tabla.count(v)){
        for(int x:v)cout<<x<<" ";
        cout<<endl;fuera++;
    }
    cout<<"Grupos recortados "<<recortes<<endl;
    cout<<"Ausentes en tabla "<<fuera<<endl;
    assert(fuera==0);
    assert(listas==6340283&&prelim==69367&&tras1==12945&&vistos==tabla);
}
