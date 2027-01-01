// Control por perfiles de tamaños, independiente del constructor de certificados.
#ifdef NDEBUG
#error Este control requiere aserciones activas.
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

using V = vector<int>;
using Seis = array<int,6>;
long long perfiles[2][32];
int n, tipo, triple, cantidad;
Seis ejes;
V largos;
set<V> lista, usados;

int pares(int k){return k*(k-1)/2;}
int mas(int k){return max(k,0);}

// Cada columna de abscisa y ordenada fijas recibe el mayor exponente entre sus cajas.
void leer(const char *ruta) {
    ifstream f(ruta);
    assert(f.is_open());
    string linea;
    int total=0;
    while(getline(f,linea)) {
        auto i=linea.find('|');
        assert(i!=string::npos);
        stringstream a(linea.substr(0,i)), b(linea.substr(i+1));
        V h;
        int x,y;
        char coma;
        while(a>>x)h.push_back(x);
        int r=int(h.size())-1;
        V alturas((r+1)*(r+1), -1);
        while(b>>x>>coma>>y) {
            assert(coma==','&&x>=0&&y>=0&&x+y<=r);
            for(int j=0;j<=y;++j)for(int k=0;k<=x;++k) {
                int &z=alturas[(r+1)*j+k];
                z=max(z,r-x-y);
            }
        }
        V res(r+1);
        for(int j=0;j<=r;++j)for(int k=0;k<=r;++k)
            for(int t=0;t<=alturas[(r+1)*j+k];++t)
                ++res[t+j+k];
        assert(res==h);
        bool nuevo=lista.insert(h).second;
        assert(nuevo);
        total+=r+1;
    }
    cout<<"Certificados leídos "<<lista.size()<<", coeficientes "<<total<<'\n';
}

struct Asig {
    int a,b,d,cap[4],base[3],w,descuento;
};
vector<Asig> planes;
int paridad;
long long imposibles[2],directos[2],individuales[2],sobran[2],expandidos[2],porT[2];
V libres;
int nuevos=0;

// El mínimo de capacidades impares se calcula antes de exigir orientación para insertar.
void preparar() {
    Seis perm=ejes;
    paridad=5;
    planes.clear();
    do {
        int a=perm[0], b=tipo?triple:perm[1], d=tipo?perm[1]:perm[2];
        int f=tipo?perm[2]:perm[3], e=tipo?0:perm[4], c=tipo?0:perm[5];
        Asig t;
        t.a=a;t.b=b;t.d=d;
        t.cap[0]=n-a-b-e; t.cap[1]=n-a-d-f;
        t.cap[2]=n-b-d-c; t.cap[3]=n-(tipo?b:e)-f-c;
        if(*min_element(t.cap,t.cap+4)<0) continue;
        int impar=0;
        for(int s:t.cap)impar+=s%2;
        paridad=min(paridad,impar);
        if(d<f || b<e)continue;
        t.base[0]=e>=3; t.base[1]=f>=3; t.base[2]=c>=3;
        t.w=(d-f)%2+(tipo?0:(b-e)%2);
        t.descuento=(f>=2)+(tipo?(b>0):((c>=2)+(e>=2)));
        planes.push_back(t);
    } while(next_permutation(perm.begin(),perm.begin()+cantidad));
    sort(planes.begin(),planes.end(),[](const Asig &s,const Asig &t){
        if(s.w!=t.w)return s.w<t.w;
        if(s.cap[0]!=t.cap[0])return s.cap[0]>t.cap[0];
        return s.descuento>t.descuento;
    });
}

// h lleva el número de privadas impares adicionales asignadas a la tercera lista.
bool admite(const Asig &p,int z,int T,int extra,int i,int h,int A,int B,int D,
            int l1,int l2,int l3){
    if(i<int(largos.size())-2*z) {
        int k=largos[i];
        return (k<=l1 && admite(p,z,T,extra,i+1,h,A+1,B,D,l1-k,l2,l3))
            || (k<=l2 && admite(p,z,T,extra,i+1,h,A,B+1,D,l1,l2-k,l3))
            || (k<=l3 && h+k%2+p.w<=T &&
                admite(p,z,T,extra,i+1,h+k%2,A,B,D+1,l1,l2,l3-k));
    }
    int minimo=(l1%2)+(l2%2)+2*(l3%2)+h+p.w;
    if(minimo>T) return false;
    assert((T-minimo)%2==0);
    int S=z+p.descuento;
    if(extra>=0) {
        int A12=l1/2+l2/2;
        int a4=(p.cap[3]-3*z-l3%2-h-p.w)/2;
        int paresTotales=A12+l3/2+a4;
        int quedan=paresTotales-(T-minimo)/2;
        assert(a4>=0 && quedan>=0);
        // En orden inverso se retienen antes los doses de la tercera y luego los de la cuarta.
        int siguen=min(a4,mas(quedan-l3/2));
        S+=siguen+extra;
    }
    int activas=(A>0)+(B>0)+(D>0);
    if(activas==3||S>=3)return true;
    if(!D && (S || (A<=1 && B<=1 && p.a<=1 && p.b<=1)))return true;
    return max({p.a,p.b,p.d})>=3 && (S || activas<=1);
}

bool cubre(int T,int extra) {
    int copias=int(largos.size())>=2&&largos[largos.size()-2]==3;
    for(const Asig &p:planes) {
        if(p.w>T)continue;
        for(int z=0;z<=copias;++z) {
            if(p.cap[2]<3*z)continue;
            if(admite(p,z,T,extra,0,0,p.base[0],p.base[1],p.base[2]+z,
                       p.cap[0],p.cap[1],p.cap[2]-3*z))return true;
        }
    }
    return false;
}

// Las libres de tamaño dos consumen las parejas sobrantes Q.
void terminal(int P,int T,int C,int Q,int limite){
    ++expandidos[tipo];
    V masas(2*n+5);
    if(tipo)++masas[3+2*triple];
    for(int i=0;i<cantidad;++i)++masas[2+2*ejes[i]];
    masas[5]+=P;masas[3]+=T;
    for(int k:largos)++masas[2*k+1];
    for(int k:libres)++masas[2*k];
    masas[4]+=Q;
    V h(2*n+2);
    h[0]=1;
    for(int i=0;i<=2*n+1;++i)h[i]-=masas[2*n+4-i];
    for(int r=0;r<3;++r)partial_sum(h.begin(),h.end(),h.begin());
    if(lista.count(h))usados.insert(h);
    else {
        if(nuevos<3) {
            cout<<"Ausente "<<n<<" tipo "<<tipo<<" h";
            for(int x:h)cout<<" "<<x;
            cout<<endl;
        }
        ++nuevos;
    }
    for(int k=3;k<=limite && 2*k-4<=C && pares(k)<=Q;++k) {
        libres.push_back(k);
        terminal(P,T,C-2*k+4,Q-pares(k),min(k,n+1-k));
        libres.pop_back();
    }
}

void revisar(int m,int costo,int usadosPares){
    int C=2*n-costo, Q=pares(n)-usadosPares;
    ++perfiles[tipo][n];
    int q=0;
    for(int k:largos)q+=k%2;
    int u=max(m-2*min({m/2,C,Q}),paridad-q);
    if(u>m || paridad==5){++imposibles[tipo]; return;}
    assert((m-u)%2==0);
    if(cubre(u,-1)){++directos[tipo];return;}
    ++individuales[tipo];
    long long previos=sobran[tipo];
    for(int T=u;T<=m;T+=2){
        int P=(m-T)/2;
        if(cubre(T,(C-P)%2))continue;
        ++sobran[tipo];
        int grande=max(triple,ejes[cantidad-1]);
        if(!largos.empty())grande=max(grande,largos.front());
        terminal(P,T,C-P,Q-P,min(n-2,n+1-grande));
    }
    if(previos==sobran[tipo])++porT[tipo];
}

// Las privadas largas son no crecientes. Los tamaños compartidos se generan al revés.
void lote(int m,int costo,int usos,int maximo){
    revisar(m,costo,usos);
    int limite=min({maximo,m,(2*n-costo+3)/2});
    for(int k=3;k<=limite&&usos+pares(k)<=pares(n);++k){
        largos.push_back(k);
        lote(m-k,costo+2*k-3,usos+pares(k),min(k,n+1-k));
        largos.pop_back();
    }
}

void elegir(int pos,int X,int costo,int usos){
    if(pos==cantidad){
        int m=4*n-2*X-triple;
        int limite=tipo?n+3-X:n-ejes[0]-ejes[1]-ejes[2];
        limite=min({limite,n-3,n+1-max(ejes[cantidad-1],triple)});
        preparar();
        lote(m,costo,usos,limite);
        return;
    }
    int bajo=pos?ejes[pos-1]:0;
    for(int k=bajo;k<=n-4;++k) {
        if(X+(cantidad-pos)*k>n+(tipo?0:3))break;
        if(costo+(cantidad-pos)*2*mas(k-1)>2*n)break;
        if(usos+(cantidad-pos)*pares(k)>pares(n))break;
        if(k+max(triple,bajo)>n+1)break;
        ejes[pos]=k;
        elegir(pos+1,X+k,costo+2*mas(k-1),usos+pares(k));
    }
}

int main(int argc,char **argv){
    assert(argc==2);
    leer(argv[1]);
    for(tipo=0;tipo<2;++tipo) {
        cantidad=tipo?3:6;
        long long A=0;
        for(n=4;n<=31;++n) {
            for(triple=0;triple<=(tipo?n-5:0);++triple)
                elegir(0,triple,mas(2*triple-1),pares(triple));
            cout<<tipo<<" n "<<n<<" perfiles "<<perfiles[tipo][n]<<" residuales acumulados "<<sobran[tipo]<<endl;
            A+=perfiles[tipo][n];
        }
        cout<<"Total "<<tipo<<": "<<A<<" descartados "<<imposibles[tipo]<<" directos "<<directos[tipo]
        <<" individuales "<<individuales[tipo]<<" resueltos por T "<<porT[tipo]<<" sobrantes "<<sobran[tipo]
        <<" con libres "<<expandidos[tipo]<<endl;
    }
    cout<<"Certificados requeridos "<<usados.size()<<", faltantes "<<nuevos<<endl;
    assert(usados==lista && usados.size()==107 && nuevos==0);
    long long total=0;
    for(const auto &row:perfiles)total+=accumulate(row,row+32,0LL);
    assert(total==23145926 && sobran[0]+sobran[1]==89 && expandidos[0]+expandidos[1]==109);
}
