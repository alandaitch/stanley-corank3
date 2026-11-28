// Fija sucesivamente los puntos de peso excepcional, conservando su estabilizador.
#define main programa_basico
#include "dominancia_etiquetas.cpp"
#undef main
#include <set>
using Aut=array<int,13>;
vector<Aut> grupo;
int exceptional;int64_t good=0,bad=0,orbits_weighted=0;
ofstream certificado;
void generar_grupo(){
    using P=array<int,3>;vector<P> coords;
    for(int i=1;i<27;i++){
        P v{i/9,i/3%3,i%3};if(*find_if(v.begin(),v.end(),[](int x){return x;})==1)coords.push_back(v);
    }
    Aut id{};iota(id.begin(),id.end(),0);vector<Aut> gens;set<Aut> found{id};grupo={id};
    for(int g=0;g<4;g++){
        Aut h{};
        for(int i=0;i<13;i++){
            auto [x,y,z]=coords[i];
            P v=(g==0?P{y,z,x}:g==1?P{2*x,y,z}:g==2?P{x,x+y,z}:P{x,z,y});
            for(auto &d:v)d%=3;
            int inv=*find_if(v.begin(),v.end(),[](int d){return d;});
            for(auto &d:v)d=d*inv%3;
            h[i]=find(coords.begin(),coords.end(),v)-coords.begin();
        }gens.push_back(h);
    }
    for(int j=0;j<int(grupo.size());j++)for(const auto& g:gens){
        Aut h{};for(int i=0;i<13;i++)h[i]=g[grupo[j][i]];
        if(found.insert(h).second)grupo.push_back(h);
    }
    assert(grupo.size()==5616);
}
void comprobar(const vector<int>& path,int orbit_size){
    for(int u=0;u<=exceptional;u++){
        vector<int> rank(13,u);
        for(int j=0;j<exceptional;j++)rank[path[j]]=j+(j>=u);
        bool ok=solve(rank,exceptional+1);
        if(ok)good++;else bad++;
        orbits_weighted+=orbit_size;
        if(certificado){
            for(int r:rank)certificado<<char('a'+r);
            certificado<<" "<<pila.size();
            for(auto it=pila.rbegin();it!=pila.rend();it++){
                certificado<<" "<<it->p<<" "<<it->num;
                for(int j=0;j<it->num;j++)certificado<<" "<<it->c[j];
            }
            certificado<<"\n";
        }
    }
}
void avanzar(int used,vector<int>& path,const vector<int>& stabilizer){
    if(int(path.size())==exceptional){
        comprobar(path,5616/int(stabilizer.size()));return;
    }
    int seen=used;
    for(int p=0;p<13;p++)if(!(seen>>p&1)){
        vector<int> sub;
        for(int j:stabilizer){int b=grupo[j][p];seen|=1<<b;if(b==p)sub.push_back(j);}
        path.push_back(p);avanzar(used|1<<p,path,sub);path.pop_back();
    }
}
int main(int argc,char** argv){
    exceptional=stoi(argv[1]);assert(exceptional>=1&&exceptional<=11);
    if(argc>=3)certificado.open(argv[2]);
    iniciar(3);generar_grupo();vector<int> stab(5616),path;iota(stab.begin(),stab.end(),0);
    avanzar(0,path,stab);
    cout<<"excepcionales "<<exceptional<<" conos probados "<<good<<" sin dominancia "<<bad<<" coloraciones "<<orbits_weighted<<endl;
}
