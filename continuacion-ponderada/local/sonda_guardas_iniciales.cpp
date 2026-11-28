// Verificación autónoma por órdenes explícitos y máscaras binarias.
// Compilar con c++ -O2 -std=c++17 rev_pila_diez.cpp -o rev_pila_diez.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using EdgeOrder=array<int,5>;
using Word=uint64_t;
struct Masks {Word lo=0,hi=0;};
using Entries=vector<Masks>;
using Face=array<Entries,2>;
bool le(int left,int right){
    while(left&&right){
        int x=31-__builtin_clz(left),y=31-__builtin_clz(right);
        if(x>y)return false;
        left^=1<<x;right^=1<<y;
    }
    return !left;
}
int main(){
    array<int,10> vertices; iota(vertices.begin(),vertices.end(),0);
    set<EdgeOrder> all;
    do{
        EdgeOrder pairs;
        for(int j=0;j<5;j++)pairs[j]=(1<<vertices[j+j])+(1<<vertices[j+j+1]);
        sort(pairs.begin(),pairs.end());all.insert(pairs);
    }while(next_permutation(vertices.begin(),vertices.end()));
    size_t n=all.size();assert(n==945);
    vector<vector<array<int,4>>> cuts;
    for(auto e:all){
       cuts.emplace_back(); auto& rows=cuts.back();
       do{array<int,4> row;int prefix=0;
          for(int j=0;j<4;j++){prefix|=e[j];row[j]=prefix;}
          rows.push_back(row);
       }while(next_permutation(e.begin(),e.end())); assert(rows.size()==120);
    }
    map<pair<int,int>,Face> cache;
    auto get=[&](int odd,int even)->const Face&{
       auto [it,inserted]=cache.try_emplace({odd,even});
       if(!inserted)return it->second;
       auto& f=it->second;
       int level=__builtin_popcount(even)/2-1;
       for(int w=0;w<2;w++){
          int upper=odd|(1<<(8+w)); array<bool,1024> pass{};
          for(int cut=0;cut<1024;cut++)pass[cut]=(cut & (1<<(8+w))) && le(even,cut)&&le(cut,upper);
          f[w].resize(n);
          for(size_t i=0;i<n;i++)
             for(int k=0;k<120;k++)if(pass[cuts[i][k][level]]){
                auto& mask=f[w][i];
                if(k<64)mask.lo|=Word(1)<<k;else mask.hi|=Word(1)<<(k-64);
             }
       }
       return f;
    };
    vector<vector<Word>> success(n,vector<Word>((n+63)/64));
    array<int,7> middle{0,1,2,3,4,5,6};int paths=0;
    do{
        paths++;
        int p=1<<7;
        const Face* conditions[4];
        for(int j=0;j<4;j++){
            int odd=p; p|=1<<middle[j*2];
            conditions[j]=&get(odd,p);
            if(j<3)p|=1<<middle[j*2+1];
        }
        vector<bool> small(n);
        vector<Word> large((n+63)/64);
        for(int w=0;w<2;w++)for(size_t i=0;i<n;i++){
            Masks a=(*conditions[0])[w][i];
            for(int j=1;j<4;j++){
                Masks b=(*conditions[j])[w][i];a.lo&=b.lo;a.hi&=b.hi;
            }
            if(a.lo||a.hi){
                if(w)large[i/64]|=Word(1)<<(i%64);else small[i]=true;
            }
        }
        for(size_t i=0;i<n;i++)if(small[i])
           for(size_t j=0;j<large.size();j++)success[i][j]|=large[j];
    }while(next_permutation(middle.begin(),middle.end()));
    auto has=[&](size_t i,size_t j){return (success[i][j/64]>>(j%64))&1;};
    long count=0,mutual=0;
    for(size_t i=0;i<n;i++)for(size_t j=0;j<n;j++){
        if(!has(i,j))count++;
        if(i<=j&&!has(i,j)&&!has(j,i))mutual++;
    }
    cout<<"Emparejamientos "<<n<<", órdenes por pared 120, caminos "<<paths
        <<", pares orientados "<<n*n<<", abiertos "<<count
        <<", dobles fallas "<<mutual<<endl;
    vector<EdgeOrder> fam(all.begin(),all.end());
    map<array<int,3>,int> residual,totals;
    for(size_t i=0;i<n;i++)for(size_t j=i;j<n;j++){
        auto mate=[&](int v,size_t col){for(int mask:fam[col])if(mask&(1<<v))return __builtin_ctz(mask^(1<<v));return -1;};
        vector<int> arc{9};int x=9;
        for(int h=0;h<10;h++){
           x=mate(x,h%2==0?i:j);if(x==9)break;arc.push_back(x);
        }
        auto it=find(arc.begin(),arc.end(),8);
        int dist=it==arc.end()?-1:min(int(it-arc.begin()),int(arc.end()-it));
        int loc=find(arc.begin(),arc.end(),7)!=arc.end();
        array<int,3> sign{(int)arc.size(),dist,loc};totals[sign]++;
        if(!has(i,j)&&!has(j,i))residual[sign]++;
    }
    for(auto [sig,num]:totals)cout<<sig[0]<<" "<<sig[1]<<" "<<sig[2]<<" "<<residual[sig]<<"/"<<num<<"\n";
}
