// Control independiente de Triples de rango tres hasta 43. C++17, aserciones activas.
#include <algorithm>
#include <array>
#include <cassert>
#include <map>
#include <numeric>
#include <unordered_map>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

using Perfil = vector<int>;
struct Caso { int D,J; };
using Casos = vector<Caso>;
long long listas,prelim,tras1,tras2,tras3,coef;
set<Perfil> vistos,tabla;
int W,B,H,l,o;
vector<int> cortes;
int c2(int v){return v>1?v*(v-1)/2:0;}
int techo(int n,int d){ return n>0?(n+d-1)/d:n/d; }
int piso(int n,int d){return -techo(-n,d);}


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
        assert(14<=r&&r<=44);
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
    assert(tabla.size()==340&&coef==7274);
}


struct Intervalo{
    int i=10000, f=-10000;
    void unir(int a,int b){
        if(a<=f+1 && b+1>=i){i=min(i,a);f=max(f,b);}
        else if(a<i){i=a;f=b;}
    }
};
using Serie=vector<Intervalo>;
using Forma=array<int,7>; // hasta seis columnas y la altura inmediatamente siguiente.
using Codigo=unsigned long long;
Codigo clave(const Forma& h){
    Codigo x=0;
    for(int v:h)x=x*64+v;
    return x;
}
struct Paso{int dest,d,j;};
// Entradas indexadas por anchura de la fila superior e inferior y por
// la presencia de vecino a derecha en la fila inferior.
using Movimientos=vector<Paso>;
Movimientos trans[7][7][2][729];
int pot[]={1,3,9,27,81,243,729};

void preparar(){
    for(int sup=0;sup<=6;++sup)for(int w=max(1,sup);w<=6;++w){
        for(int v=0;v<=1;v++)for(int arriba=0;arriba<pot[sup];++arriba)
            for(int num=0;num<pot[w];++num){
                int d=0,j=0;bool ok=true;
                for(int i=0;i<w;i++){
                    int a=num/pot[i]%3;
                    if(!a)continue;
                    int up=i<sup? arriba/pot[i]%3 : 2;
                    int ri=i+1<w? num/pot[i+1]%3 : 2;
                    if(a!=1+min(up,ri)||(v&&i==w-1&&a==2)){ok=false;break;}
                    d+=a==2;
                    j+=a==1;
                }
                if(ok)trans[sup][w][v][arriba].push_back({num,d,j});
            }
    }
}
struct Fila{
    int ancho=0;
    map<int,Serie> estados;
};
Fila base={0,{{0,{{0,0}}}}};
array<unordered_map<Codigo,Fila>,44> prefijos;
unordered_map<Codigo,Serie> tiras;

const Fila& prefijo(Forma h){
    int n=h.front();
    if(!n)return base;
    Codigo k=clave(h);
    auto &tabla=prefijos[n];
    auto encontrado=tabla.find(k);
    if(encontrado!=tabla.end())return encontrado->second;
    int w=0;
    while(w<6&&h[w])++w;
    bool der=h[6]>0;
    for(auto &x:h)x=max(0,x-1);
    const Fila& prev=prefijo(h);
    if(tabla.size()>22)tabla.clear();
    auto &fila=tabla[k];fila.ancho=w;
    for(auto &[arriba,a]:prev.estados){
        auto &mov=trans[prev.ancho][w][der][arriba];
        for(auto [cod,d,j]:mov){
            auto &b=fila.estados[cod];
            if(b.size()<a.size()+d)b.resize(a.size()+d);
            for(int i=0;i<int(a.size());i++)if(a[i].i<=a[i].f)
                b[d+i].unir(a[i].i+j,a[i].f+j);
        }
    }
    return fila;
}

const Serie& franja(const Forma& h){
    Codigo k=clave(h);
    auto it=tiras.find(k);
    if(it!=tiras.end())return it->second;
    auto &s=tiras[k];
    for(auto &[c,a]:prefijo(h).estados){
        if(s.size()<a.size())s.resize(a.size());
        for(int i=0;i<int(a.size());i++)if(a[i].i<=a[i].f)s[i].unir(a[i].i,a[i].f);
    }
    return s;
}
using Alturas=array<int,54>;
Alturas alturas(const Perfil& orden){
    Alturas h{};
    int x=0;
    for(int c:orden){
        if(!c){h[x]=W-x;++x;}
        else {
            int y=W-x-c;
            for(int i=0;i<c;i++)h[x++]=y;
        }
    }
    while(x<W){h[x]=W-x;++x;}
    return h;
}
Serie unir(const Serie& p,const Serie& s){
    Serie a(p.size()+s.size()-1);
    for(int i=0;i<int(p.size());i++)if(p[i].i<=p[i].f)
        for(int j=0;j<int(s.size());j++)if(s[j].i<=s[j].f)
            a[i+j].unir(p[i].i+s[j].i,p[i].f+s[j].f);
    return a;
}
// Conservar las combinaciones del último tablero con ancho inicial seis.
array<Codigo,9> claves;
array<Serie,9> partes;
const Serie& resolver(const Alturas& h,int ancho){
    int d=0;
    bool nueva=ancho!=6;
    for(int x=0;x<W&&h[x];){
        int w=x==0?ancho:6;
        Forma f{};
        copy_n(h.begin()+x,w,f.begin());f[6]=h[x+w];
        Codigo k=clave(f);
        if(claves[d]!=k)nueva=true;
        if(nueva){
            auto &s=franja(f);
            partes[d]=d==0?s:unir(partes[d-1],s);
            claves[d]=k;
        }
        x+=w;++d;
    }
    if(nueva)fill(claves.begin()+d,claves.end(),0);
    return partes[d-1];
}

struct Opcion{
    int u,b,t,m,al,be,q,jmin,jmax,n,f,p;
    bool acepta(Caso c)const{
        return c.D>=n&&c.D-c.J<=be&&2*c.D-c.J<=q&&
               jmin<=c.J&&c.J<=jmax&&2*H-2*c.D-3*c.J>=f;
    }
};

vector<Opcion> opciones[44][44][44];
bool calculadas[44][44][44];
const vector<Opcion>& catalogo(){
    auto &res=opciones[W][B][l];
    if(calculadas[W][B][l])return res;
    calculadas[W][B][l]=true;
    for(int t=3;t<=15;t++)for(int b=0;b<=15;b++){
        int u=W+4-2*b-3*t,M=u+b+t;
        if(u<5||M<11||u+t<9||b+t>u+2-l)continue;
        for(int m=2;m<t&&3*m<=B+4;++m){
            int al=max((m-1)*(t-m),techo((t-1)*(t-m),m));
            int be=min(c2(t-1)-c2(m-1),piso(u+t-b-m-l,2));
            if(be<al)continue;
            int S=u+t-b-m-l-2*al;
            int G=10000;
            for(int j=0;j<=b;j++)for(int h=0;h<=m;h++){
                int i=B+4-2*j-3*h;
                if(i<0||i>u||i>S+4||i+j>=u+b)continue;
                int p=i+j+h,s=M-p;
                if(s<6||(h?max(i-1,0):B)>S)continue;
                int x=(u-i)*(p-1);
                G=min(G,max({u*((W+2)/(B+3)), x+i*s-c2(s), x+(i-1)*(W-B)/3}));
            }
            if(G==10000)continue;
            int n=max(1,(t-m)*u+m*(2*al-t+2)-t-al);
            int q=t*(M-2)-m*(m-2)-l;
            res.push_back({u,b,t,m,al,be,q,0,0,n,G,u*W+5*b*t+12*c2(t)});
        }
    }
    return res;
}
struct Saldo{
    int X,Y,Z,G,V,A,F;
    int ui,bj,th,nn;
};
struct Filtro{
    int u,b,t,m,M,k;
    Perfil alto,bajo;
    Casos &a,&z;
    Filtro(Opcion op,Casos& abiertos,Casos& ok):
        u(op.u),b(op.b),t(op.t),m(op.m),M(u+b+t),k(cortes.size()),
        alto(k+1),bajo(k+1),a(abiertos),z(ok){
        for(int i=k;i-->0;){
            int h=min(m,(cortes[i]+4)/3),maximo=0;
            for(int p=0;p<=h;p++)maximo=max(maximo,p*min(b,(cortes[i]+4-3*p)/2));
            alto[i]=alto[i+1]+c2(h);
            bajo[i]=bajo[i+1]+maximo;
        }
    }
    bool final(Saldo s,Caso c){
        int d0=c.D-k+l+1-s.Y-s.G;
        int a0=s.F-s.Z-2*c.D+c.J;
        return max(0,techo(-a0,2))<=min({d0,s.Z/2,s.X-3*a0-6*d0});
    }
    void dfs(int i,Saldo s,int mincl){
        if(a.empty()||alto[i]<s.A||bajo[i]<s.V)return;
        if(s.th<m&&(i==k||3*m>cortes[i]+4))return;
        if(i==k){
            assert(!s.A&&!s.V&&s.th==m);
            a.erase(remove_if(a.begin(),a.end(),[&](Caso c){
                if(!final(s,c))return false;
                z.push_back(c);return true;
            }),a.end());
            return;
        }
        int c=cortes[i];
        for(int h=0;h<=m&&c2(h)<=s.A&&h+s.th<=t+1;h++)
            for(int j=0;j<=b&&c2(j)<=s.Y&&j+s.bj<=b+1;j++){
                int v=c+4-2*j-3*h;
                if(v<0)break;
                int n=j+h+v,cl=32*h+j;
                if(v>u||v+s.ui>u+1||v+j>=u+b||n<2||n>M-6||n+s.nn>M+1||cl<mincl)continue;
                Saldo r{s.X-c2(v),s.Y-c2(j),s.Z-v*j,s.G-v*h,s.V-j*h,s.A-c2(h),s.F-h*(n-2),
                    max(s.ui,v),max(s.bj,j),max(s.th,h),max(n,s.nn)};
                if(min({r.X,r.Z,r.G,r.V})<0)continue;
                dfs(i+1,r,i+1<k&&cortes[i+1]==c?cl:0);
            }
    }
    void correr(){dfs(0,{c2(u),c2(b),u*b,u*t,b*t,c2(t),t*(M-2)-l,0,0,0,0},0);}
};

array<int,30> porRonda;
void segunda(Casos &ok){
    for(int p=0;p<30&&!ok.empty();p++){
        Perfil ord=cortes;
        ord.resize(ord.size()+l,0);int k=ord.size();
        if(p>=14)for(int i=0;i<k;i++)swap(ord[i],ord[(13*p+29*i+p*i)%k]);
        if(p%2==0)reverse(ord.begin(),ord.end());
        rotate(ord.begin(),ord.begin()+(p/2)%k,ord.end());
        auto h=alturas(ord);
        for(int w=6;w>=1&&!ok.empty();--w){
            const Serie& s=resolver(h,w);
            ok.erase(remove_if(ok.begin(),ok.end(),[&](Caso c){
                return c.D<int(s.size())&&s[c.D].i<=c.J&&s[c.D].f>=c.J;
            }),ok.end());
        }
        porRonda[p]+=ok.size();
    }
    if(ok.empty())return;
    auto h=alturas(cortes);
    Perfil v;
    for(int d=0;d<W;d++){
        int a=0;
        for(int i=0;i<=d;i++)a+=h[i]>d-i;
        v.push_back(a+(d?v.back():0));
    }
    assert(v.back()==H);
    for(auto c:ok){
        auto r=v;
        r.push_back(H-c.D);
        r.push_back(H-c.D-c.J);
        vistos.insert(r);
    }
}
void revisar(){
    const auto &cat=catalogo();
    if(cat.empty())return;
    int restante=(W-l-B-cortes[1])/2;
    array<int,16> suma{};
    H=c2(W+1);o=0;
    for(int c:cortes){
        H-=c2(c+1);
        ++suma[(c+4)/3];
        o+=c%2;
    }
    int base=W*(W+1)-2*H+3*(W-l);
    int z=0;
    for(int i=14;i>=1;i--)suma[i]+=suma[i+1];
    for(int i=1;i<=15;i++){z+=suma[i]*(i-1);suma[i]=z;}
    static vector<Opcion> ops;ops.clear();
    int D0=10000,F0=10000,X0=0,Y0=0,J0=10000,J1=0;
    for(Opcion o1:cat){
        o1.be=min(o1.be,restante);
        if(o1.be<o1.al||suma[o1.m]<c2(o1.t))continue;
        int U=o1.u+o1.t;
        o1.jmin=max(0,techo(2*H-o+l-U*(U-2),4));
        o1.jmax=(2*H-o+l-U)/4;
        o1.f=max(o1.f,techo(o1.p-base,3));
        ops.push_back(o1);
        D0=min(D0,o1.n);F0=min(F0,o1.f);X0=max(X0,o1.be);
        Y0=max(Y0,o1.q);J0=min(J0,o1.jmin);J1=max(J1,o1.jmax);
    }
    if(ops.empty())return;
    ++listas;
    auto &s=resolver(alturas(cortes),6);
    Casos abiertos,ok;
    auto anotar=[&](int d,int j1,int j2){
        for(int j=j1;j<=j2;++j){
            Caso c{d,j};
            for(auto o1:ops)if(o1.acepta(c)){abiertos.push_back(c);break;}
        }
    };
    int dmax=(2*H+3*X0-F0)/5;
    for(int d=D0;d<=dmax;d++){
        int jmin=max({J0,d-X0,2*d-Y0}),jmax=min(J1,piso(2*H-2*d-F0,3));
        if(jmin>jmax)continue;
        prelim+=jmax-jmin+1;
        if(d>=int(s.size())||s[d].i>s[d].f)anotar(d,jmin,jmax);
        else{
            if(jmin<s[d].i)anotar(d,jmin,min(jmax,s[d].i-1));
            if(jmax>s[d].f)anotar(d,max(jmin,s[d].f+1),jmax);
        }
    }
    tras1+=abiertos.size();
    for(auto op:ops){
        if(abiertos.empty())break;
        Casos a;
        for(Caso c:abiertos)if(op.acepta(c))a.push_back(c);
        if(a.empty())continue;
        Casos nuevos;
        Filtro(op,a,nuevos).correr();
        for(auto c:nuevos){
            ok.push_back(c);
            abiertos.erase(remove_if(abiertos.begin(),abiertos.end(),[&](Caso q){
                return q.D==c.D&&q.J==c.J;
            }),abiertos.end());
        }
    }
    tras2+=ok.size();
    segunda(ok);
    tras3+=ok.size();
}
void ramificar(int queda){
    int m=min(queda,cortes.back());
    if(cortes.size()>=3){l=queda;revisar();}
    for(int c=m;c>=(cortes.size()<3?2:1);c--){
        cortes.push_back(c);
        ramificar(queda-c);
        cortes.pop_back();
    }
}
int main(int argc,char**argv){
    assert(argc==2||argc==3);
    leer(argv[1]);
    preparar();
    cout<<"Tabla "<<tabla.size()<<" vectores y "<<coef<<" coeficientes\n";
    cout<<"W listas cotas serie1 parejas serie2 distintos franjas (acumulados)\n";
    int fin=argc==3?atoi(argv[2]):43;
    for(W=13;W<=fin;W++){
        for(B=2;B<=W-8;B++){
            cortes={B};
            ramificar(W-B);
        }
        cout<<W<<" "<<listas<<" "<<prelim<<" "<<tras1<<" "<<tras2<<" "<<tras3<<" "<<vistos.size()<<" "<<tiras.size()<<endl;
    }
    if(fin==43){
        cout<<"Tras cada ronda";
        for(auto n:porRonda)cout<<" "<<n;
        cout<<endl;
        int fuera=0;
        for(auto &v:vistos)fuera+=!tabla.count(v);
        cout<<"Ausentes en tabla "<<fuera<<endl;
        assert(!fuera&&tabla==vistos&&tras2==1624);
        assert(listas==2047910&&prelim==76996313270LL&&tras1==18627);
    }
}
