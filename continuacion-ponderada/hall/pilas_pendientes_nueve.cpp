// Eliminación con contaminación por cualquier subconjunto de parejas excepcionales no cubiertas.
#include <algorithm>
#include <unordered_map>
#include <fstream>
#include <sstream>
#include <iostream>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <set>
#include <unordered_set>
#include <vector>
namespace extremos{
using namespace std;
using V=vector<int>;
const int N=9,ALL=511;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bitnum(int x){return __builtin_ctz((unsigned)x);}
array<int8_t,512*512> maxextra;
int inc[9][9],deg[9]; // Incidencia pura, sin puntos de fondo.
int pasos[512][9],epoca[512][9],turno=0;
bool menores(int a,int e,int b,int f){return maxextra[a*512+b]>=e-f;}
int grupos(int S,int q,int * out){
 int n=0;
 while(S){
  int v=bitnum(S),gr=(1<<v)|inc[q][v];
  gr&=S;out[n++]=gr;S^=gr;
 }
 return n;
}
bool paso(int S,int p,int q){
 int newg[9],needs[2],plus[2];int ng=grupos(S,q,newg),u=1<<p,n=0;
 for(int v=0;v<ng;v++){
  int G=newg[v];int extra=(pc(G)==1&&!inc[q][bitnum(G)]);
  if(menores(G,extra,u,1))continue;
  if(n==2)return false;
  needs[n]=G;plus[n++]=extra;
 }
 if(!n)return true;
 int before[9];int nb=grupos(S^u,p,before);
 int choix[2]={0,0};
 for(int j=0;j<n;j++){
   for(int i=0;i<nb;i++)if(menores(needs[j],plus[j],before[i]|u,0))choix[j]|=1<<i;
   if(!choix[j])return false;
 }
 return n==1||pc(choix[0]|choix[1])>=2;
}
bool dp(int S,int q){
 if(pc(S)<=1)return true;
 if(epoca[S][q]==turno)return pasos[S][q]>=0;
 epoca[S][q]=turno;pasos[S][q]=-1;
 for(int p=8;p>=0;p--)if(S>>p&1){
  if(paso(S,p,q)&&dp(S^(1<<p),p)){pasos[S][q]=p;return true;}
 }
 return false;
}
bool test(){
 turno++;
 for(int q=0;q<N;q++)if(deg[q]<=2&&dp(ALL^(1<<q),q))return true;
 return false;
}

void iniciar(){for(int a=0;a<=511;a++)for(int b=0;b<=511;b++){
 bool ok=true;for(int j=0;j<9;j++)if(pc(a>>j)>pc(b>>j))ok=false;
 maxextra[a*512+b]=ok?2*(pc(b)-pc(a)):-100;}
}
bool prueba(const V&ls){
 fill(&inc[0][0],&inc[0][0]+81,0);fill(deg,deg+9,0);
 for(int l:ls)for(int i=0;i<9;i++)if(l>>i&1){deg[i]++;for(int j=0;j<9;j++)if(i!=j&&(l>>j&1))inc[i][j]=l^(1<<i)^(1<<j);}
 return test();
}
}
using namespace std;
using V=vector<int>;
int pc(int x){return __builtin_popcount((unsigned)x);}
const int Q=9,ALL=(1<<Q)-1;
const int SCALE=16;
int valor(int máscara,int adicional){return SCALE*máscara+adicional;}
// Para w_i=2+t_0+...+t_i: w(b)-w(a) puede crecer abajo solamente si a precede b.
bool mayores[512][512];
bool dom(int a,int b){
    int s=a/SCALE,t=b/SCALE;
    return mayores[s][t] && 2*(pc(t)-pc(s))+(b%SCALE)-(a%SCALE)>=0;
}
V lines;
array<int,Q> sucios;
struct Paso{int q; V pref;};
vector<Paso> traza;
long long nodos;
array<int,Q> opt,fijos,orden;
long long tope;
unordered_set<uint64_t> muertos;
bool trans(const V &old,int prev,const V &nuevo,int q){
    if(nuevo.empty())return true;
    int todos=(opt[q]&~fijos[q])&nuevo.back(),u=valor(1<<prev,0);
    for(int rowmask=todos;;rowmask=(rowmask-1)&todos){
        int active=rowmask|fijos[q];
        V cuts;
        for(int d:nuevo)cuts.push_back(valor(d,pc(d&active)));
        auto test=[&](int c){
            for(int d:cuts)if(dom(c,d)&&dom(d,c+u))return true;
            if(!dom(c,cuts.back())||!dom(cuts[0],c+u))return false;
            for(size_t j=1;j<cuts.size();j++){
                int a=cuts[j-1],b=cuts[j];
                if(!dom(c,a)&&!dom(b,c+u)&&!dom(b-a,u+1))return false;
            }
            return true;
        };
        for(int i=0;i+1<(int)old.size();i++){
            int C=old[i],mx=pc(C&opt[prev]);
            for(int e=pc(C&fijos[prev]);e<=mx;e++)if(!test(valor(C,e)))return false;
        }
        int full=old.empty()?0:old.back();
        for(int e=max((int)!full,pc(full&fijos[prev]));e<pc(nuevo.back()&active);e++)if(!test(valor(full,e)))return false;
        if(!rowmask)break;
    }
    return true;
}
bool busca(int S,int prev,const V &old){
    if(S==ALL)return true;
    if(nodos>=tope)return false;
    uint64_t clave=prev;
    for(int j=0;j<Q;j++){
        int a=0;
        if(S>>j&1)while(a<(int)old.size()&&!(old[a]>>j&1))a++;
        clave=clave*16+((S>>j&1)?a+1:0);
    }
    if(muertos.count(clave))return false;
    nodos++;
    for(int q:orden)if(!(S>>q&1)){
        int libres=S;
        V gs;
        for(int L:lines)if((L>>q&1)&&(L&S)){gs.push_back(L&S);libres^=L&S;}
        while(libres){int x=libres&-libres;libres^=x;gs.push_back(x);}
        sort(gs.begin(),gs.end());
        // Para una máscara fija, cada brecha depende sólo del prefijo antes y después.
        assert(fijos==opt);V tests;int u=valor(1<<prev,0);
        for(int j=0;j+1<(int)old.size();j++)tests.push_back(valor(old[j],pc(old[j]&fijos[prev])));
        int h=old.empty()?0:old.back();
        for(int j=max(!h?1:0,pc(h&fijos[prev]));j<pc(S&fijos[q]);j++)tests.push_back(valor(h,j));
        int final=valor(S,pc(S&fijos[q]));if(any_of(tests.begin(),tests.end(),[&](int c){return !dom(c,final);}))continue;
        int n=gs.size(),U=1<<n;V pre(U);for(int t=1;t<U;t++)pre[t]=pre[t&(t-1)]|gs[__builtin_ctz((unsigned)t)];
        vector<int> permit(U);
        for(int a=0;a<U-1;a++){
            int ini=valor(pre[a],pc(pre[a]&fijos[q]));
            for(int j=0;j<n;j++)if(!(a>>j&1)){
                int b=a|1<<j,end=valor(pre[b],pc(pre[b]&fijos[q]));
                bool ok=all_of(tests.begin(),tests.end(),[&](int c){
                    return a ? dom(c,ini)||dom(end,c+u)||dom(end-ini,u+1) : dom(end,c+u);
                });
                if(ok)permit[a]|=1<<j;
            }
        }
        V pref;
        auto todas=[&](auto&&rec,int a)->bool{
            if(a==U-1){
                traza.push_back({q,pref});if(busca(S|1<<q,q,pref))return true;
                traza.pop_back();return false;
            }
            if(nodos>=tope)return false;
            int opts=permit[a];while(opts){
                int j=__builtin_ctz((unsigned)opts);opts&=opts-1;int b=a|1<<j;
                pref.push_back(pre[b]);if(rec(rec,b))return true;pref.pop_back();
            }
            return false;
        };
        if(todas(todas,0))return true;
    }
    muertos.insert(clave);return false;
}
V affine(){
    set<int> L;
    for(int s=0;s<3;s++)for(int t=0;t<3;t++){
        int M=0;for(int x=0;x<3;x++)M|=(1<<(3*x+(s*x+t)%3));L.insert(M);
    }
    for(int x=0;x<3;x++)L.insert(7<<(3*x));
    return {L.begin(),L.end()};
}
#ifndef PAREJAS_LIBRES
#define PAREJAS_LIBRES 12
#endif
constexpr int libres_n=PAREJAS_LIBRES,nfirmas=1<<libres_n,ultima=nfirmas-1,tipos=(36-libres_n)/3;
using Bits=bitset<nfirmas>;
array<int,Q> maskp;
array<pair<int,int>,libres_n> ar;
unordered_map<int,Bits> cajas;
const Bits& subcubo(int relevantes,int fijados){
 int key=(relevantes<<libres_n)|fijados;auto it=cajas.find(key);if(it!=cajas.end())return it->second;
 Bits vals;int f=ultima^relevantes;for(int v=f;;v=(v-1)&f){vals.set(v|fijados);if(!v)break;}
 return cajas.emplace(key,vals).first->second;
}
Bits cobertura(const vector<Paso>&camino,Bits falta){
  int prev=-1;V old;array<int,Q> fs{};
  for(auto const &p:camino){
    int q=p.q;
    if(prev>=0){
      int total=(maskp[prev]|maskp[q]),relevante=0,activos=p.pref.back();
      for(int z=total;z;z&=z-1){
        int i=__builtin_ctz((unsigned)z);
        auto [x,y]=ar[i];
        if((x==q&&(activos>>y&1))||(y==q&&(activos>>x&1)) ||
           (!old.empty()&&((x==prev&&(old.back()>>y&1))||(y==prev&&(old.back()>>x&1)))))relevante|=1<<i;
      }
      for(int a=relevante;;a=(a-1)&relevante){
        const auto &cub=subcubo(relevante,a);
        if((falta&cub).any()){
          fs.fill(0);
          for(int z=a;z;z&=z-1){
            auto [x,y]=ar[__builtin_ctz((unsigned)z)];fs[x]|=1<<y;fs[y]|=1<<x;
          }
          fijos=opt=fs;
          if(!trans(old,prev,p.pref,q))falta&=~cub;
          if(falta.none())return falta;
        }
        if(!a)break;
      }
    }
    old=p.pref;prev=q;
  }
  return falta;
}
int main(int argc,char** argv){
    int mode=argc>1?atoi(argv[1]):0,limit=argc>2?atoi(argv[2]):0;
    bool imprimir=argc>3&&atoi(argv[3]);
    for(int a=0;a<=ALL;a++)for(int b=0;b<=ALL;b++){
        bool ok=true;for(int i=0;i<Q;i++)if(pc(a>>i)>pc(b>>i))ok=false;
        mayores[a][b]=ok;
    }
    extremos::iniciar();long long por_extremos=0;V base;string st;ifstream ff("sistemas_triples_9.txt");for(int i=0;i<=mode;i++)assert(getline(ff,st));istringstream fs(st);int lv=0;while(fs>>lv)base.push_back(lv);assert(base.size()==tipos);
    V perm(Q),dir(Q,-1);iota(perm.begin(),perm.end(),0);
    set<V> orbit;int vistos=0;long long sucesos=0,errores=0,revividos=0,certs=0;
    vector<vector<Paso>> banco;
    // Los nueve bits de las parejas ausentes serán lexicográficos en cada sistema etiquetado.
    while(true){
        int rank[Q],image[512],inv[512];image[0]=inv[0]=0;
        for(int i=0;i<Q;i++)rank[perm[i]]=i;
        for(int L=1;L<=ALL;L++){
            int b=__builtin_ctz((unsigned)L),r=L&(L-1);
            image[L]=image[r]|(1<<rank[b]);inv[L]=inv[r]|(1<<perm[b]);
        }
        lines.clear();for(int L:base)lines.push_back(image[L]);sort(lines.begin(),lines.end());
        if(orbit.insert(lines).second){
            if(extremos::prueba(lines))por_extremos++;
            else {
            int k=0;maskp.fill(0);
            for(int x=0;x<Q;x++)for(int y=x+1;y<Q;y++){
                int d=(1<<x)|(1<<y);
                if(none_of(lines.begin(),lines.end(),[d](int v){return (v&d)==d;})){
                    ar[k]={x,y};maskp[x]|=1<<k;maskp[y]|=1<<k;k++;
                }
            }
            assert(k==libres_n);
            Bits falta;falta.set();vector<int> used;
            auto emit=[&](Bits cubre){
                certs++;sucesos+=cubre.count();falta&=~cubre;
                if(!imprimir)return;
                printf("cert");for(int v:lines)printf(" %d",v);printf(" :");
                for(int j=0;j<nfirmas/64;j++){
                    unsigned long long z=0;
                    for(int i=0;i<64;i++)if(cubre[64*j+i])z|=1ULL<<i;
                    printf(" %016llx",z);
                }
                for(auto const &p:traza){printf(" / %d",p.q);for(int v:p.pref)printf(" %d",v);}puts("");
            };
            for(int z=0;z<(int)banco.size()&&falta.any();z++){
                traza.clear();
                for(auto &p:banco[z]){V v;for(int m:p.pref)v.push_back(image[m]);traza.push_back({rank[p.q],v});}
                Bits bien=cobertura(traza,falta);if(bien.any()){emit(bien);revividos++;used.push_back(z);}
            }
            int pos=0;
            for(int z:used)swap(banco[pos++],banco[z]);
            while(falta.any()){
                int m=ultima;while(!falta[m])m--;
                fijos.fill(0);
                for(int z=m;z;z&=z-1){
                    auto [x,y]=ar[__builtin_ctz((unsigned)z)];fijos[x]|=1<<y;fijos[y]|=1<<x;
                }
                opt=fijos;tope=nodos+100000000;iota(orden.begin(),orden.end(),0);traza.clear();muertos.clear();
                if(busca(0,0,{})){
                    Bits bien=cobertura(traza,falta);assert(bien[m]);emit(bien);
                    vector<Paso> fis;
                    for(auto const &p:traza){V v;for(int g:p.pref)v.push_back(inv[g]);fis.push_back({perm[p.q],v});}
                    if(banco.size()==120)banco.pop_back();
                    banco.insert(banco.begin(),fis);
                }else{
                    if(++errores<=25){fprintf(stderr,"NO %d :",m);for(int l:lines)fprintf(stderr," %d",l);fputc('\n',stderr);}
                    falta.reset(m);
                }
            }
            }
            if(limit&&++vistos>=limit)break;
        }
        int móvil=-1,pos=-1;
        for(int j=0;j<Q;j++){int v=perm[j],k=j+dir[v];if(k>=0&&k<Q&&v>perm[k]&&v>móvil){móvil=v;pos=j;}}
        if(pos<0)break;
        swap(perm[pos],perm[pos+dir[móvil]]);for(int j=móvil+1;j<Q;j++)dir[j]=-dir[j];
    }
    fprintf(stderr,"Por dos extremos %lld. ",por_extremos);fprintf(stderr,"Certificados %lld. ",certs);
    fprintf(stderr,"Trazas reutilizadas %lld. ",revividos);
    fprintf(stderr,"Eliminadas %d, órbita %zu, firmas cubiertas %lld, fallos %lld, nodos %lld.\n",mode,orbit.size(),sucesos,errores,nodos);
    return 0;
}
