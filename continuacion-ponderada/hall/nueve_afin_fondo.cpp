// Eliminación con contaminación por cualquier subconjunto de parejas excepcionales no cubiertas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <set>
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
bool busca(int S,int prev,const V &old){
    if(S==ALL)return true;
    nodos++;
    for(int q=0;q<Q;q++)if(!(S>>q&1)){
        int libres=S;
        V gs;
        for(int L:lines)if((L>>q&1)&&(L&S)){gs.push_back(valor(L&S,0));libres^=L&S;}
        while(libres){
            int x=libres&-libres;libres^=x;
            gs.push_back(valor(x,(sucios[q]&x)?1:0));
        }
        sort(gs.begin(),gs.end());
        do{
            V pref;int z=0;
            for(int g:gs){z+=g;pref.push_back(z);}
            V ant=old;
            if(!old.empty()){
                int etaold=old.back()%SCALE;
                int etanew=z%SCALE;
                // Primeros sitios del antiguo sufijo que todavía no entran en el nuevo.
                for(int h=1;h<etanew-etaold;h++)ant.push_back(old.back()+h);
            }
            bool ok=true;
            for(int c:ant){
                bool sirve=false;
                for(int d:pref) if(dom(c,d)&&dom(d,c+valor(1<<prev,0))){sirve=true;break;}
                if(!sirve){ok=false;break;}
            }
            if(ok){
                traza.push_back({q,pref});
                if(busca(S|1<<q,q,pref))return true;
                traza.pop_back();
            }
        }while(next_permutation(gs.begin(),gs.end()));
    }
    return false;
}
V affine(){
    set<int> L;
    for(int s=0;s<3;s++)for(int t=0;t<3;t++){
        int M=0;for(int x=0;x<3;x++)M|=(1<<(3*x+(s*x+t)%3));L.insert(M);
    }
    for(int x=0;x<3;x++)L.insert(7<<(3*x));
    return {L.begin(),L.end()};
}
int main(int argc,char** argv){
    int mode=argc>1?atoi(argv[1]):0,limit=argc>2?atoi(argv[2]):0;
    bool imprimir=argc>3&&atoi(argv[3]);
    for(int a=0;a<=ALL;a++)for(int b=0;b<=ALL;b++){
        bool ok=true;for(int i=0;i<Q;i++)if(pc(a>>i)>pc(b>>i))ok=false;
        mayores[a][b]=ok;
    }
    V base=affine();V to_remove;
    assert(mode>=0&&mode<=4);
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
    V pts(Q);iota(pts.begin(),pts.end(),0);set<V> orbit;
    do{
        int image[512];image[0]=0;
        for(int L=1;L<=ALL;L++)image[L]=image[L&(L-1)]|(1<<pts[__builtin_ctz((unsigned)L)]);
        V ls;for(int m:base)ls.push_back(image[m]);
        sort(ls.begin(),ls.end());orbit.insert(ls);
    }while(next_permutation(pts.begin(),pts.end()));
    long long sucesos=0,errores=0;int n=0;
    for(auto const &l:orbit){
        lines=l;vector<pair<int,int>> ad;
        for(int x=0;x<Q;x++)for(int y=x+1;y<Q;y++){
            int d=(1<<x)|(1<<y);
            if(none_of(l.begin(),l.end(),[d](int p){return (p&d)==d;}))ad.push_back({x,y});
        }
        for(int mask=0;mask<(1<<(int)ad.size());mask++){
            traza.clear();sucios.fill(0);
            for(int i=0;i<(int)ad.size();i++)if(mask>>i&1){
                auto [x,y]=ad[i];sucios[x]|=1<<y;sucios[y]|=1<<x;
            }
            if(!busca(0,0,{})){
                errores++;if(errores<=10){fprintf(stderr,"NO %d :",mask);for(int L:l)fprintf(stderr," %d",L);fputc('\n',stderr);}
            }else{
                sucesos++;
                if(imprimir){
                    printf("cert");for(int L:lines)printf(" %d",L);printf(" : %d",mask);
                    for(auto const &p:traza){printf(" / %d",p.q);for(auto c:p.pref)printf(" %d",c);}
                    puts("");
                }
            }
        }
        if(limit&&++n>=limit)break;
    }
    fprintf(stderr,"Eliminadas %d, órbita %zu, firmas cubiertas %lld, fallos %lld, nodos %lld.\n",mode,orbit.size(),sucesos,errores,nodos);
}
