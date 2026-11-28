// Búsqueda numérica de pilas con pocos cortes ajenos a la comparación por prefijos.
#define main viejo_main
#include "dominancia_etiquetas.cpp"
#undef main
using Usets=vector<unordered_set<u64>>;
const int* nums;
Usets lost;
inline bool encierra(u64 m,u64 low,u64 hi){
    return (((guardia+m-low)&(guardia+hi-m))&guardia)==guardia;
}
bool buscar(int s,const Fila& prev,int budget){
    if(terminal[s])return true;
    u64 key=s;for(int j=0;j<prev.num;j++)key=(key<<n)|prev.c[j];
    if(lost[budget].count(key))return false;
    build(s);
    for(const auto& f:opciones[s]){
        int costo=0;
        for(int j=0;j<f.num && prev.num && costo<=budget;j++){
            int q=f.c[j],wide=q|(1<<f.p);
            bool universal=false,ok=false;
            for(int k=0;k<prev.num;k++){
                int a=prev.c[k];
                if(nums[q]<=nums[a]&&nums[a]<=nums[wide])ok=true;
                if(encierra(masa[a],masa[q],masa[wide])){universal=true;break;}
            }
            if(!universal)costo+=ok?1:budget+1;
        }
        if(costo<=budget && buscar(s^(1<<f.p),f,budget-costo)){
            pila.push_back(f);return true;
        }
    }
    lost[budget].insert(key);return false;
}
extern "C" void init(){iniciar(3);}
extern "C" int prepara(const int* r,int niveles){
    vector<int> rank(r,r+13);return solve(rank,niveles);
}
extern "C" int numerica(const int* ranks,int* out){
    nums=ranks;
    for(int budget=1;budget<=26;budget++){
        lost.assign(budget+1,{});pila.clear();
        if(!buscar(full,Fila{-1,0,{0,0,0}},budget))continue;
        int i=0;out[i++]=pila.size();
        for(auto it=pila.rbegin();it!=pila.rend();it++){
            out[i++]=it->p;out[i++]=it->num;
            for(int j=0;j<it->num;j++)out[i++]=it->c[j];
        }
        return i;
    }
    return 0;
}
