// Interfaz de auditoría, expone únicamente las dos operaciones comparadas.
#define main entrada_produccion
#include "../raiz/subdividir_demandas.cpp"
#undef main
int main(){
    while(std::cin>>J>>k>>K>>e>>col){
        A lo{},hi{};
        for(int j=0;j<J;j++)for(int a=0;a<12;a++)std::cin>>range_[j][a];
        for(int j=0;j<J;j++)std::cin>>lo[j]>>hi[j];
        prepare();
        std::cout<<rows.size();
        for(auto &p:rows){
            std::cout<<" / "<<p.l<<" "<<p.h;
            for(int j=0;j<J;j++)std::cout<<" "<<p.a[j];
        }
        bool success=contract(lo,hi);
        std::cout<<" / "<<success;
        if(success)for(int j=0;j<J;j++)std::cout<<" "<<lo[j]<<" "<<hi[j];
        std::cout<<std::endl;
    }
}
