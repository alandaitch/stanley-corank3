// Cuatro pasos desde una lista concreta, sin usar los criterios de los rayos.
#ifdef NDEBUG
#error Este programa requiere comprobaciones activas
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <ctime>
#include <vector>
using namespace std;
using M=unsigned;
using Lista=vector<M>;
int tam(M u){return __builtin_popcount(u);}
constexpr M b(int i){return 1u<<i;}
constexpr M par(int i,int j){return b(i)|b(j);}
bool gale[4096][4096];
void iniciar(){
    for(M p=0;p<4096;p++)for(M q=0;q<4096;q++){
        if(tam(p)!=tam(q))continue;
        bool vale=true;
        for(int t=0;t<12;t++)if(tam(p>>t)>tam(q>>t))vale=false;
        gale[p][q]=vale;
    }
}
struct Orden{
    M pref[13]={};
    explicit Orden(const Lista &l){
        M p=0;
        for(M f:l){p|=f;pref[tam(p)]=p;}
    }
    bool llega(const Orden &s,int m)const{
        for(int i=1;i<m;i++)if(pref[i] &&
           !gale[pref[i]][s.pref[i]] && !gale[s.pref[i+1]][pref[i]|b(m)])return false;
        return true;
    }
};
// Las dos ramas para un siguiente bloque de E son tomar una suelta o
// una pareja. Se comprueban exactamente los cortes que ya no pueden
// recibir servicio desde un prefijo posterior.
const array<M,9> fichas={1,2,4,8,16,32,par(6,10),par(7,9),par(8,11)};
M visitado[4096],vuelta;
bool destino(const Orden &B,M v){
    if(v==4095)return true;
    if(visitado[v]==vuelta)return false;
    visitado[v]=vuelta;
    int j=tam(v);
    M p=B.pref[j],q=B.pref[j+1];
    for(M u:fichas)if(!(u&v)){
        M s=v|u;
        if(tam(u)==1){
            if(p && !gale[p][v] && !gale[s][p|b(11)])continue;
        }else{
            if(p && !gale[p][v])continue;
            if(q && !gale[s][q|b(11)])continue;
        }
        if(destino(B,s))return true;
    }
    return false;
}
int main(){
    iniciar();
    Lista l={1,2,32,8,64,16,4,128};
    Lista d={par(0,2),2,8,16,par(5,6),128,256};
    Lista c={1,par(1,2),par(3,4),32,64,par(7,8),512};
    Lista a={1,2,4,8,16,32,64,128,256,par(9,10)};
    vector<Orden> ds,cs;
    Orden P(l);
    sort(d.begin(),d.end());
    do{
        Orden D(d);
        if(P.llega(D,8))ds.push_back(D);
    }while(next_permutation(d.begin(),d.end()));
    sort(c.begin(),c.end());
    int pares=0;
    do{
        Orden C(c);
        int k=0;
        for(auto &D:ds)k+=D.llega(C,9);
        pares+=k;
        if(k)cs.push_back(C);
    }while(next_permutation(c.begin(),c.end()));
    printf("D_seguidoras=%zu pares_D_C=%d C_distintas=%zu\n",ds.size(),pares,cs.size());
    fflush(stdout);
    int total=0,continuaciones=0,salidas=0;
    do{
        total++;
        Orden B(a);
        for(auto &C:cs)if(C.llega(B,10)){
            continuaciones++;
            ++vuelta;
            salidas+=destino(B,0);
            break;
        }
    }while(next_permutation(a.begin(),a.end()));
    printf("ordenes_B=%d alcanzadas=%d con_E=%d CPU=%.3f\n",
           total,continuaciones,salidas,double(clock())/CLOCKS_PER_SEC);
    assert(total==3628800 && !cs.empty() && !salidas);
}
