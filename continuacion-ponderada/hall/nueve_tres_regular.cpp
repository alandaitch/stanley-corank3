// Eliminación con contaminación por cualquier subconjunto de parejas excepcionales no cubiertas.
#include <algorithm>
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
        do{
            V pref;int z=0;
            for(int g:gs){z+=g;pref.push_back(z);}
            if(trans(old,prev,pref,q)){
                traza.push_back({q,pref});
                if(busca(S|1<<q,q,pref))return true;
                traza.pop_back();
            }
        }while(next_permutation(gs.begin(),gs.end()));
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
using Bits=bitset<512>;
array<int,Q> maskp;
array<pair<int,int>,9> ar;
array<Bits,3000> act;
int idxact[512][512];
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
        int key=idxact[relevante][a];
        if((falta&act[key]).any()){
          fs.fill(0);
          for(int z=a;z;z&=z-1){
            auto [x,y]=ar[__builtin_ctz((unsigned)z)];fs[x]|=1<<y;fs[y]|=1<<x;
          }
          fijos=opt=fs;
          if(!trans(old,prev,p.pref,q))falta&=~act[key];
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
    V base=affine();V to_remove;
    assert(mode>=0&&mode<=9);
    if(mode)to_remove.push_back(base[0]);
    if(mode>=2){
        for(int m:base)if(m!=base[0] && ((mode==2)==!(base[0]&m))){
            to_remove.push_back(m);break;
        }
    }
    if(mode==4)for(int m:base)if(m!=to_remove[0]&&m!=to_remove[1]&&!(m&to_remove[0])){
        to_remove.push_back(m);break;
    }
    for(int rm:to_remove)base.erase(find(base.begin(),base.end(),rm));
    if(mode==5)base={265,145,97,262,138,82,76,164,304,448};
    if(mode==6)base={265,145,97,134,82,290,76,276,56,448};
    if(mode==7)base={265,145,97,138,82,290,76,276,164};
    if(mode==8)base={265,145,97,262,138,82,76,164,304};
    if(mode==9)base={261,145,97,134,266,82,76,56,416};
    V perm(Q),dir(Q,-1);iota(perm.begin(),perm.end(),0);
    set<V> orbit;int vistos=0;long long sucesos=0,errores=0,revividos=0,certs=0;
    vector<vector<Paso>> banco;
    // Los nueve bits de las parejas ausentes serán lexicográficos en cada sistema etiquetado.
    int id=0;
    for(int t=0;t<512;t++)if(pc(t)<=4){
      for(int a=t;;a=(a-1)&t){
        idxact[t][a]=id;act[id].reset();
        for(int z=511^t;;z=(z-1)&(511^t)){act[id].set(a|z);if(!z)break;}
        id++;if(!a)break;
      }
    }
    assert(id<3000);
    while(true){
        int rank[Q],image[512],inv[512];image[0]=inv[0]=0;
        for(int i=0;i<Q;i++)rank[perm[i]]=i;
        for(int L=1;L<=ALL;L++){
            int b=__builtin_ctz((unsigned)L),r=L&(L-1);
            image[L]=image[r]|(1<<rank[b]);inv[L]=inv[r]|(1<<perm[b]);
        }
        lines.clear();for(int L:base)lines.push_back(image[L]);sort(lines.begin(),lines.end());
        if(orbit.insert(lines).second){
            int k=0;maskp.fill(0);
            for(int x=0;x<Q;x++)for(int y=x+1;y<Q;y++){
                int d=(1<<x)|(1<<y);
                if(none_of(lines.begin(),lines.end(),[d](int v){return (v&d)==d;})){
                    ar[k]={x,y};maskp[x]|=1<<k;maskp[y]|=1<<k;k++;
                }
            }
            assert(k==9);
            Bits falta;falta.set();vector<int> used;
            auto emit=[&](Bits cubre){
                certs++;sucesos+=cubre.count();falta&=~cubre;
                if(!imprimir)return;
                printf("cert");for(int v:lines)printf(" %d",v);printf(" :");
                for(int j=0;j<8;j++){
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
                int m=511;while(!falta[m])m--;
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
            if(limit&&++vistos>=limit)break;
        }
        int móvil=-1,pos=-1;
        for(int j=0;j<Q;j++){int v=perm[j],k=j+dir[v];if(k>=0&&k<Q&&v>perm[k]&&v>móvil){móvil=v;pos=j;}}
        if(pos<0)break;
        swap(perm[pos],perm[pos+dir[móvil]]);for(int j=móvil+1;j<Q;j++)dir[j]=-dir[j];
    }
    fprintf(stderr,"Certificados %lld. ",certs);
    fprintf(stderr,"Trazas reutilizadas %lld. ",revividos);
    fprintf(stderr,"Eliminadas %d, órbita %zu, firmas cubiertas %lld, fallos %lld, nodos %lld.\n",mode,orbit.size(),sucesos,errores,nodos);
    return 0;
}
