// Dominancia simultánea de las masas enteras. Cada apéndice unitario suma uno.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
int pc(int x){return __builtin_popcount((unsigned)x);}
int peso(int máscara,int marca){return 2*máscara+marca;}
bool dom[512][512];
void tablas(int mínimo){
    for(int x=0;x<512;x++)for(int y=0;y<512;y++){
        int a=x/2,b=y/2;
        bool ok=mínimo*(pc(b)-pc(a))+(y%2)-(x%2)>=0;
        for(int j=0;j<8;j++)if(pc(a>>j)>pc(b>>j))ok=false;
        dom[x][y]=ok;
    }
}
struct Paso{int q;V cortes;};
V lin; int pareja[8],marcas;
vector<Paso> traza;
long long nodos;
bool solve(int S,int last,V const &arriba){
    if(S==255)return true;
    nodos++;
    // Últimos pesos grandes reservados sólo como orden heurístico.
    for(int q=0;q<8;q++)if(!(S>>q&1)){
        V grupos;
        for(int L:lin)if((L>>q&1)&&(L&S))grupos.push_back(peso(L&S,0));
        int par=pareja[q],bit=1<<par;
        bool contaminado=marcas>>q&1;
        if(S&bit)grupos.push_back(peso(bit,contaminado?1:0));
        sort(grupos.begin(),grupos.end());
        do{
            V pref;int suma=0;
            for(int g:grupos){suma+=g;pref.push_back(suma);}
            bool ok=true;
            for(int c:arriba){
                bool cubierto=false;
                for(int d:pref)
                    if(dom[c][d]&&dom[d][c+2*(1<<last)]){cubierto=true;break;}
                if(!cubierto){ok=false;break;}
            }
            if(ok){
                traza.push_back({q,pref});
                if(solve(S|(1<<q),q,pref))return true;
                traza.pop_back();
            }
        }while(next_permutation(grupos.begin(),grupos.end()));
    }
    return false;
}
int main(){
    tablas(2);
    array<int,8> ids={0,1,2,3,4,5,6,7};
    set<V> estructuras;
    do{
        V s;
        for(int i=0;i<8;i++)
            s.push_back((1<<ids[i])|(1<<ids[(i+1)%8])|(1<<ids[(i+3)%8]));
        sort(s.begin(),s.end()); estructuras.insert(s);
    }while(next_permutation(ids.begin(),ids.end()));
    fprintf(stderr,"estructuras por relabel %zu\n",estructuras.size());
    long long otros=0,casos=0,fallas=0;
    for(auto const &ls:estructuras){
        lin=ls; V reps;
        for(int i=0;i<8;i++){
            int forb=0;
            for(int L:lin)if(L>>i&1)forb|=L;
            int mu=(255^forb);
            assert(pc(mu)==1);pareja[i]=__builtin_ctz(mu);
            if(i<pareja[i])reps.push_back(i);
        }
        assert(reps.size()==4);
        for(int mask=0;mask<16;mask++){
            marcas=0;
            for(int i=0;i<4;i++)if(mask>>i&1)marcas|=(1<<reps[i])|(1<<pareja[reps[i]]);
            traza.clear();casos++;
            if(!solve(0,0,{})){
                fallas++;
                printf("FALLO");for(int L:lin)printf(" %d",L);
                printf(" marca %d\n",marcas);
                continue;
            }
            printf("cert");for(int L:lin)printf(" %d",L);printf(" %d",marcas);
            for(auto const &p:traza){
                printf(" / %d",p.q);
                for(int c:p.cortes)printf(" %d",c);
            }
            puts("");
        }
    }
    fprintf(stderr,"firmas %lld fallos %lld nodos %lld\n",casos,fallas,nodos);
}
