// Busca un apilado válido en todo un orden de pesos con empates prescritos.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using u64=uint64_t;
struct Fila { int p,num; array<int,13> c; };
int n,full,first;
vector<int> ls;
vector<vector<Fila>> opciones;
vector<bool> terminal,ready;
vector<Fila> pila;
vector<u64> masa;
u64 guardia;
unordered_set<u64> agotados;
void iniciar(int q) {
    ls.clear();
    if(q==2) {
        n=7;
        for(int i=1;i<8;i++)for(int j=i+1;j<8;j++)if((i^j)>j)
            ls.push_back((1<<(i-1))|(1<<(j-1))|(1<<((i^j)-1)));
        first=7;
    }else{
        n=13;vector<array<int,3>> pts;
        for(int i=0;i<27;i++){
            array<int,3> v{i/9,i/3%3,i%3};
            auto it=find_if(v.begin(),v.end(),[](int a){return a!=0;});
            if(it!=v.end()&&*it==1)pts.push_back(v);
        }
        for(auto v:pts){
            int l=0;
            for(int i=0;i<n;i++)if(inner_product(v.begin(),v.end(),pts[i].begin(),0)%3==0)l|=1<<i;
            ls.push_back(l);
        }
        first=(1<<n)-1;
    }
    full=(1<<n)-1;opciones.assign(full+1,{});ready.assign(full+1,false);terminal.assign(full+1,false);masa.resize(full+1);
    for(int line:ls)for(int s=line;s;s=(s-1)&line)terminal[s]=true;
}
void build(int s){
    if(ready[s])return;
    ready[s]=true;
    for(int i=0;i<n;i++)if((s>>i&1)&&(s!=full||(first>>i&1))){
        int rest=s^(1<<i);
        vector<int> g;
        for(int line:ls)if((line>>i&1)&&(rest&line))g.push_back(line&rest);
        sort(g.begin(),g.end());
        do{
            Fila f{i,int(g.size())-1,{0,0,0}};int cut=0;
            for(int j=0;j<f.num;j++)f.c[j]=cut|=g[j];
            opciones[s].push_back(f);
        }while(next_permutation(g.begin(),g.end()));
    }
}
bool llega(int s,const Fila& prev){
    if(terminal[s])return true;
    u64 k=s;for(int j=0;j<prev.num;j++)k=(k<<n)|prev.c[j];
    if(agotados.count(k))return false;
    build(s);
    for(const auto& f:opciones[s]){
        bool ok=true;
        for(int j=0;j<f.num && prev.num && ok;j++){
            u64 low=masa[f.c[j]], high=low+masa[1<<f.p];bool found=false;
            for(int i=0;i<prev.num;i++){
                u64 v=masa[prev.c[i]];
                if((((guardia+v-low)&(guardia+high-v))&guardia)==guardia){found=true;break;}
            }
            ok=found;
        }
        if(ok && llega(s^(1<<f.p),f)){pila.push_back(f);return true;}
    }
    agotados.insert(k);return false;
}
bool solve(const vector<int>& rank,int niveles){
    guardia=0;for(int j=0;j<niveles;j++)guardia|=16ull<<(5*j);
    masa[0]=0;
    for(int i=0;i<n;i++){
        u64 v=0;for(int j=rank[i];j<niveles;j++)v|=1ull<<(5*j);
        masa[1<<i]=v;
    }
    for(int m=1;m<=full;m++)if(m&(m-1))masa[m]=masa[m&(m-1)]+masa[m&-m];
    pila.clear();agotados.clear();return llega(full,Fila{-1,0,{0,0,0}});
}
void init_lines(int count,int mandatory,vector<int> large) {
    n=count;full=(1<<n)-1;first=mandatory;ls=large;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        int pair=(1<<i)|(1<<j);
        if(none_of(ls.begin(),ls.end(),[&](int l){return (l&pair)==pair;}))ls.push_back(pair);
    }
    opciones.assign(full+1,{});ready.assign(full+1,false);terminal.assign(full+1,false);masa.resize(full+1);
    for(int line:ls)for(int s=line;s;s=(s-1)&line)terminal[s]=true;
}
void triples(){
    int total=0;
    for(int anchored:{0,1})for(int links=0;links<=3;links++){
        int next=4;int base=7;if(anchored)base|=1<<next++;
        vector<int> large{base};
        for(int j=0;j<links;j++)large.push_back((1<<3)|(1<<j)|(1<<next++));
        int count=max(6,next), anchor=((1<<count)-1)&~15;large.push_back(anchor);
        init_lines(count,anchor,large);
        vector<int> pattern(count);iota(pattern.begin(),pattern.end(),0);
        int cases=0;
        do{
            if(pattern[3]>*min_element(pattern.begin(),pattern.begin()+3))continue;
            assert(solve(pattern,count));
            cases++;
        }while(next_permutation(pattern.begin(),pattern.end()));
        cout<<"ancla "<<anchored<<" enlaces "<<links<<" órdenes "<<cases<<endl;total+=cases;
    }
    cout<<"total "<<total<<endl;
}
int main(int argc,char**argv){
    if(argc>=2 && string(argv[1])=="triple"){triples();return 0;}
    assert(argc>=2);bool fano=string(argv[1])=="fano";
    iniciar(fano?2:3);int yes=0,no=0;
    ofstream out;if(argc>=3)out.open(argv[2]);
    vector<vector<int>> sets=fano?vector<vector<int>>{{0,1,2,3,4,5,6}}:
        vector<vector<int>>{{0,1,4,2,5},{0,1,4,2,9},{0,1,4,2,3}};
    for(auto h:sets){
        int wins=0;int niveles=h.size()+!fano;
        vector<int> perm(niveles);iota(perm.begin(),perm.end(),0);
        do{
            vector<int> ord(n);
            for(int a=0;a<n;a++){
                auto it=find(h.begin(),h.end(),a);
                ord[a]=perm[it-h.begin()];
            }
            bool ok=solve(ord,niveles);
            if(ok){yes++;wins++;}
            else no++;
            if(out){
                for(int a:ord)out<<a;
                out<<" "<<pila.size();
                for(auto it=pila.rbegin();it!=pila.rend();it++){
                    out<<" "<<it->p<<" "<<it->num;
                    for(int j=0;j<it->num;j++)out<<" "<<it->c[j];
                }
                out<<"\n";
            }
        }while(next_permutation(perm.begin(),perm.end()));
        cout<<"puntos";for(int p:h)cout<<" "<<p;cout<<": "<<wins<<" órdenes con certificado"<<endl;
    }
    cout<<"probados "<<yes<<" pendientes "<<no<<endl;
    return 0;
}
