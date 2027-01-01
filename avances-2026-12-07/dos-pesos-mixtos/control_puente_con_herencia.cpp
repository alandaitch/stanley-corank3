#ifdef NDEBUG
#error Este programa requiere aserciones activas.
#endif
#include <unordered_set>

#include <iostream>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
using Bits=uint64_t;
const int n=9;
const int Z=1<<(n-1);
const int C=23;
unsigned char cmp[C][Z][Z];
struct Corte {int a,b,c;};
vector<Corte> planos;

void iniciar(){
    // Las cifras del corte 013 se codifican mediante el entero 13.
    for(int d:{125,136,237,247,246,457,13,24,23,14,36})
        planos.push_back({d/100,(d/10)%10,d%10});

    assert(2*planos.size()<C);
    for(int x=0;x<Z;++x)for(int y=0;y<Z;++y){
        int t[n]={};
        for(int i=n-2;i>=0;--i)t[i]=t[i+1]+((y>>i)&1)-((x>>i)&1);
        cmp[0][x][y]=*min_element(t,t+n)>=0;
        int u=0;
        for(Corte p:planos)for(int s:{1,-1}){
            int l=0,h=n;
            for(int i=0;i<n-1;++i){
                int r=s*((p.a>=i)+(p.b>=i)-(p.c>=i));
                if(r==1)h=min(h,t[i]);
                else if(r==-1)l=max(l,-t[i]);
                else if(t[i]<0)h=-1;
            }
            cmp[++u][x][y]=(l<=h);
        }
    }
}
int grupos[n][n],k[n],a[n][n+1],b[n][n+1],largo[n];
unsigned char (*le)[Z];

unordered_set<uint64_t> visto[n];

bool heredar[n];
// En sentido inverso se conocen los intervalos que debe atender la fila actual.
bool rec(int i,int resto,int t,int x,int q,int h,int uso){

    int g=1<<(i-1);
    bool last=i==n-1;
    assert(t<=i);
    if(t==i && (resto || x!=2*g-1))return false;
    if(!last)while(h<largo[i+1] && a[i+1][h]==b[i+1][h])++h;
    if(!resto && x==2*g-1){
        if(!last && h<largo[i+1])return false;
        largo[i]=t-1;
        if(i==1)return true;
        if(i>=4 && i<n-1){
            uint64_t id=1+uso;
            for(int j=0;j<largo[i];++j) id=(id<<8)|(a[i][j]+(a[i][j]!=b[i][j]?128:0));
            if(!visto[i].insert(id).second)return false;
        }
        return rec(i-1,(1<<k[i-1])-1,0,0,0,0,uso);
    }
    int target=last || h==largo[i+1] ? 0 : a[i+1][h];
    for(int r=resto|(x&g||!heredar[i]?0:1<<k[i]);r;r&=r-1){
        int j=__builtin_ctz(r);
        int G=(j==k[i]?g:grupos[i][j]);
        if(x&G)continue;
        int v=x|G;
        if(v==q || !le[q][v])continue;
        for(int her=0;her<=1;++her){
            int u=v;
            if(her){
                if(uso || !heredar[i] || !(v&g) || G==g)break;
                u^=g;
                if(!le[x][u])break;
            }
            int z=h;
            if(target){
                if(target==u){
                    if(her)continue;
                    ++z;
                }else if(!le[u][target])continue;
            }
            if(!last && u<2*g-1){
                bool bien=false;
                for(int h1=0;h1<largo[i+1];++h1){
                    if(le[u][a[i+1][h1]] && le[b[i+1][h1]][v|(2*g)]){bien=true;break;}
                }
                if(!bien)continue;
            }
            a[i][t]=u;
            b[i][t]=v;
            if(rec(i,resto&~(1<<j),t+1,u,v,z,uso+her))return true;
        }
    }
    return false;
}
struct Fila {
    int bloques[n]={};
    int k=0;
    Bits usado=0;
};

vector<Fila> opciones[n];
int palabra[n][n];
long long todos,otros;
Fila actual[n];

Bits par(int a,int b){
    assert(a<b);
    return Bits(1)<<(b*(b-1)/2+a);
}
void filas(int i,int resto,Fila F){
    if(!resto){
        opciones[i].push_back(F);
        return;
    }
    int a=__builtin_ctz(resto);
    resto^=1<<a;
    int p=F.k++;
    F.bloques[p]=1<<a;
    filas(i,resto,F);
    for(int b=a+1;b<i;++b) if((resto>>b)&1){
        Fila G=F;
        G.bloques[p]|=1<<b;
        G.usado|=par(a,b)|par(a,i)|par(b,i);
        filas(i,resto^(1<<b),G);
    }
}

struct Registro{uint64_t id; int turno;};
Registro cache[1<<18];
int turno;
// Primera búsqueda, con todas las edades nulas.
bool pila(int i,int resto,int k,int pref,int falta){
    if(!resto){
        if(i==n-1)return true;
        if(i<4)return pila(i+1,(1<<actual[i+1].k)-1,0,0,0);
        uint64_t id=1;
        for(int j=0;j<k-1;++j)id=(id<<7)+palabra[i][j];
        id=(id<<4)+i;
        auto &linea=cache[(id*11995408973635179863ULL)>>(64-18)];
        if(linea.id==id && linea.turno==turno)return false;
        if(pila(i+1,(1<<actual[i+1].k)-1,0,0,0))return true;
        linea={id,turno};
        return false;
    }
    int tope=actual[i-1].k-1;
    for(int r=resto;r;r&=r-1){
        int j=__builtin_ctz(r);
        int y=pref|actual[i].bloques[j];
        int f=falta;
        while(f<tope && le[palabra[i-1][f]][y] &&
              le[y][palabra[i-1][f]|(1<<(i-1))]) ++f;
        if(f<tope && !le[y][palabra[i-1][f]|(1<<(i-1))])continue;
        if((resto==(1<<j)) && f<tope)continue;
        palabra[i][k]=y;
        if(pila(i,resto^(1<<j),k+1,y,f))return true;
    }
    return false;
}

// Relectura del certificado devuelto por cada búsqueda.
// Un valor no nulo de c restringe las comparaciones a un semicono.
void comprobar(int c,bool pura){
    int heredadas=0;
    for(int i=1;i<n;++i){
        int g=1<<(i-1);
        int pedidos[n+1],usados[n+1],nd=0;
        for(int j=0;j<actual[i].k;++j)pedidos[nd++]=actual[i].bloques[j];
        if(pura){
            largo[i]=actual[i].k-1;
            for(int j=0;j<largo[i];++j)a[i][j]=b[i][j]=palabra[i][j];
        }
        int x=0,q=0;
        for(int j=0;j<=largo[i];++j){
            int u=j<largo[i]?a[i][j]:2*g-1;
            int v=j<largo[i]?b[i][j]:2*g-1;
            assert((u&v)==u && v<2*g && (x&v)==x);
            assert(u!=x && cmp[c][x][u] && v!=q && cmp[c][q][v]);
            usados[j]=v^x;
            if(v!=u){
                ++heredadas;
                assert(v==(u|g) && actual[i-1].k<i-1);
                pedidos[nd++]=g;
                bool ok=false;
                for(int h=0;h<largo[i-1];++h)
                    ok|=a[i-1][h]==u && b[i-1][h]==u;
                assert(ok);
            }
            x=u;
            q=v;
        }
        assert(largo[i]+1==nd);
        sort(pedidos,pedidos+nd);
        sort(usados,usados+nd);
        assert(equal(pedidos,pedidos+nd,usados));
        for(int j=0;j<largo[i-1];++j){
            bool ok=false;
            for(int h=0;h<largo[i];++h){
                ok|=cmp[c][a[i-1][j]][a[i][h]] && cmp[c][b[i][h]][b[i-1][j]|g];
            }
            assert(ok);
        }
    }
    assert(heredadas<=1);
}

bool pura(int c){
    ++turno;
    le=cmp[c];
    if(!pila(1,1,0,0,0))return false;
    comprobar(c,true);
    return true;
}

bool impura(int c){
    le=cmp[c];
    for(int i=1;i<n;++i){
        visto[i].clear();
        int g=1<<(i-1);
        k[i]=actual[i].k;
        heredar[i]=false;
        for(int j=0;j<k[i];++j){
            int G=grupos[i][j]=actual[i].bloques[j];
            if(!(G&g) && le[g][G] && i>2 && actual[i-1].k<i-1)heredar[i]=true;
        }
    }
    if(!rec(n-1,(1<<k[n-1])-1,0,0,0,0,0))return false;
    comprobar(c,false);
    return true;
}

int cuenta[C], conHerencia=0, faltan=0;
void barrer(int i,Bits m){
    if(i<n){
        for(const auto &F:opciones[i])if(!(m&F.usado)){
            actual[i]=F;
            barrer(i+1,m|F.usado);
        }
        return;
    }
    ++todos;

    if(pura(0))return;
    ++otros;
    for(int j=0;j<(int)planos.size();++j){
        if(!pura(2*j+2))continue;
        bool p=pura(2*j+1);
        if(!p && !impura(2*j+1))continue;
        ++cuenta[j];
        if(!p)++conHerencia;
        return;
    }
    ++faltan;
    cout<<"pendiente";
    for(int t=1;t<n;++t)for(int j=0;j<actual[t].k;++j){
        int z=actual[t].bloques[j];
        if(z&(z-1)){
            int v=__builtin_ctz(z);
            cout<<" "<<v<<__builtin_ctz(z^(1<<v))<<t;
        }
    }
    cout<<endl;
}

int main(){
    iniciar();
    for(int i=1;i<n;++i)filas(i,(1<<i)-1,Fila{});
    barrer(1,0);
    cout<<"sistemas "<<todos<<" con división "<<otros<<" con herencia "<<conHerencia<<endl;
    for(int j=0;j<(int)planos.size();++j)if(cuenta[j]){
        Corte p=planos[j];
        cout<<p.a<<p.b<<p.c<<" "<<cuenta[j]<<endl;
    }
    cout<<"pendientes "<<faltan<<endl;
    assert(!faltan);
}
