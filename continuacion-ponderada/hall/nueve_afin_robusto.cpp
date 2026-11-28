// Eliminación con contaminación por cualquier subconjunto de parejas excepcionales no cubiertas.
#include <algorithm>
#include <array>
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
array<int,Q> opt,orden;
unordered_set<uint64_t> muertos;
bool trans(const V &old,int prev,const V &nuevo,int q){
    if(nuevo.empty())return true;
    int todos=opt[q]&nuevo.back(),u=valor(1<<prev,0);
    for(int rowmask=todos;;rowmask=(rowmask-1)&todos){
        V cuts;
        for(int d:nuevo)cuts.push_back(valor(d,pc(d&rowmask)));
        auto test=[&](int c){
            for(int d:cuts)if(dom(c,d)&&dom(d,c+u))return true;
            return false;
        };
        for(int i=0;i+1<(int)old.size();i++){
            int C=old[i],mx=pc(C&opt[prev]);
            for(int e=0;e<=mx;e++)if(!test(valor(C,e)))return false;
        }
        int full=old.empty()?0:old.back();
        for(int e=(!full);e<pc(rowmask);e++)if(!test(valor(full,e)))return false;
        if(!rowmask)break;
    }
    return true;
}
bool busca(int S,int prev,const V &old){
    if(S==ALL)return true;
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
        opt.fill(0);
        for(auto [x,y]:ad){opt[x]|=1<<y;opt[y]|=1<<x;}
        iota(orden.begin(),orden.end(),0);
        traza.clear();muertos.clear();
        if(busca(0,0,{})){
            sucesos++;
            if(imprimir){
                printf("cert");for(int L:lines)printf(" %d",L);
                for(auto const &p:traza){printf(" / %d",p.q);for(int c:p.pref)printf(" %d",c);}
                puts("");
            }
        }else{
            errores++;
            if(errores<=10){fprintf(stderr,"NO :");for(int L:l)fprintf(stderr," %d",L);fputc('\n',stderr);}
        }
        if(limit&&++n>=limit)break;
    }
    fprintf(stderr,"Eliminadas %d, órbita %zu, firmas cubiertas %lld, fallos %lld, nodos %lld.\n",mode,orbit.size(),sucesos,errores,nodos);
}
