// Cinco excepciones: tres órdenes de grupos en una pila, seguida por un cubo terminal.
// Prueba perfiles que provienen de sistemas de triples verdaderos antes de explorar el espacio formal.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <random>
#include <set>
#include <vector>
using namespace std;
using N=int64_t;
using Vec=vector<N>;
constexpr N mask=0x404040404040LL;
bool le(N a,N b){return ((mask+b-a)&mask)==mask;}
map<Vec,vector<Vec>> memo; // todas las palabras con partes de los pesos indicados
const vector<Vec>& orders(Vec v){
    sort(v.begin(),v.end());auto [it,add]=memo.try_emplace(v);if(!add)return it->second;
    do{Vec c;N x=0;for(N y:v){x+=y;c.push_back(x);}c.pop_back();it->second.push_back(c);}
    while(next_permutation(v.begin(),v.end()));return it->second;
}
bool covered(const Vec& low,const Vec& up,N margin){
    for(N x:up){bool good=false;for(N y:low)if(le(x,y)&&le(y,x+margin)){good=true;break;}
        if(!good)return false;}
    return true;
}
struct Data{
    int L;
    array<int,5> count;
    array<array<int,5>,5> attached{};
    vector<int> triples;
};
bool genuine(Data& data,int L,mt19937& rand){
    int m=L+5;vector<array<int,3>> options;
    for(int i=0;i<5;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++)options.push_back({i,j,k});
    shuffle(options.begin(),options.end(),rand);vector<vector<bool>> used(m,vector<bool>(m));
    if(rand()%2)stable_sort(options.begin(),options.end(),[](auto a,auto b){
        return (a[1]<5)+(a[2]<5)>(b[1]<5)+(b[2]<5);});
    data=Data{};data.L=L;
    for(auto [i,j,k]:options){
        if(used[i][j]||used[j][k]||used[i][k]||rand()%3)continue;
        used[i][j]=used[j][k]=used[i][k]=true;
        if(k<5)data.triples.push_back((1<<i)|(1<<j)|(1<<k));
        else if(j<5)data.attached[i][j]=data.attached[j][i]=1;
        else data.count[i]++;
    }
    return true;
}
struct Rows{Vec lo,mid,up;N first,last;};
bool solve(const Data& d, array<int,5> o,array<int,6> rank){
    int p=o[0],q=o[1],r=o[2],s=o[3],t=o[4];
    if(find(d.triples.begin(),d.triples.end(),(1<<r)|(1<<s)|(1<<t))!=d.triples.end())return false;
    array<N,6>w{};for(int i=0;i<6;i++)for(int j=0;j<=rank[i];j++)w[i]+=N(1)<<(8*j);
    // La fila inferior ya no contiene p; su rango respecto de las demás masas puede ignorarse.
    int K=(d.L-4)/2,L=d.L-2*K;
    Rows z;Vec* parts[]={&z.lo,&z.mid,&z.up};
    for(int level=0;level<3;level++){
        int center=o[level],left=0,used=0;
        for(int v=level+1;v<5;v++)left|=1<<o[v];
        Vec &row=*parts[level];N b=w[5];
        for(int triple:d.triples)if((triple>>center&1)&&__builtin_popcount(triple&left)==2){
            int g=triple&left;N x=0;for(int i=0;i<5;i++)if(g>>i&1)x+=w[i];row.push_back(x);left^=g;
        }
        for(int i=0;i<5;i++)if((left>>i)&1){
            int a=d.attached[center][i];used+=a;
            if(level<2)row.push_back(w[i]+a*b);
            else if(i==s)z.first=w[i]+a*b;else z.last=w[i]+a*b;
        }
        int paired=max(0,d.count[center]-K);
        for(int a=0;a<paired;a++)row.push_back(2*b);
        for(int a=0;a<L-used-2*paired;a++)row.push_back(b);
    }
    // Una clave compacta no depende de los nombres de los puntos.
    using Key=array<Vec,4>;static map<Key,bool> known;
    for(Vec* a:parts)sort(a->begin(),a->end());
    Key key{z.lo,z.mid,z.up,{z.first,z.last,w[q],w[r]}};
    auto it=known.find(key);if(it!=known.end())return it->second;
    vector<Vec> ups;
    do{Vec cuts{z.first};for(auto v:z.up)cuts.push_back(cuts.back()+v);ups.push_back(cuts);}
    while(next_permutation(z.up.begin(),z.up.end()));
    const auto& mids=orders(z.mid);
    for(auto& v:mids){
        if(none_of(ups.begin(),ups.end(),[&](const Vec& a){return covered(v,a,w[r]);}))continue;
        const auto& lows=orders(z.lo);
        if(any_of(lows.begin(),lows.end(),[&](const Vec& a){return covered(a,v,w[q]);}))return known[key]=true;
    }
    return known[key]=false;
}
bool run(const Data& d,array<int,6> rank,bool all=false){
    array<int,5> o{0,1,2,3,4};do{
        if(!all && !(d.count[o[0]]<=d.count[o[1]]&&d.count[o[1]]<=d.count[o[2]]))continue;
        if(solve(d,o,rank))return true;
    }while(next_permutation(o.begin(),o.end()));return false;
}
// Con dos ejes distintos la segunda pared debe cubrir también un rectángulo de la primera.
vector<N> groups(const Data& d,const array<N,6>& w,int center,int later){
    vector<N> row;int used=0;
    for(int triple:d.triples)if((triple>>center&1)&&__builtin_popcount(triple&later)==2){
        int g=triple&later;N x=0;for(int i=0;i<5;i++)if(g>>i&1)x+=w[i];row.push_back(x);later^=g;
    }
    for(int i=0;i<5;i++)if(later>>i&1){int a=d.attached[center][i];used+=a;row.push_back(w[i]+a*w[5]);}
    int K=(d.L-4)/2,L=d.L-2*K,paired=max(0,d.count[center]-K);
    for(int j=0;j<paired;j++)row.push_back(2*w[5]);
    for(int j=0;j<L-used-2*paired;j++)row.push_back(w[5]);
    return row;
}
vector<Vec> centered(const Data& d,const array<N,6>& w,int norm,int f,int l){
    int u=d.attached[norm][f],v=d.attached[norm][l],K=(d.L-4)/2,L=d.L-2*K;
    int paired=max(0,d.count[norm]-K);Vec mid(L-u-v-2*paired,w[5]);
    mid.insert(mid.end(),paired,2*w[5]);vector<Vec> out;
    do{Vec cuts{w[f]+u*w[5]};for(auto a:mid)cuts.push_back(cuts.back()+a);out.push_back(cuts);}
    while(next_permutation(mid.begin(),mid.end()));return out;
}
bool crossed(const Data& d,array<int,6> rank){
    array<N,6>w{};for(int i=0;i<6;i++)for(int j=0;j<=rank[i];j++)w[i]+=N(1)<<(8*j);
    array<int,5>o{0,1,2,3,4};do{
        auto [p,q,r,s,t]=o;
        if(d.count[q]>d.count[r]||d.count[p]>d.count[s])continue;
        int core=(1<<r)|(1<<s)|(1<<t);
        if(find(d.triples.begin(),d.triples.end(),core)!=d.triples.end())continue;
        N total=w[r]+w[s]+w[t]+(d.L-2*((d.L-4)/2))*w[5];
        auto qs=groups(d,w,q,core),ps=groups(d,w,p,core|(1<<q));
        auto ups1=centered(d,w,r,t,s),ups2=centered(d,w,s,t,r);
        // Guardamos el mayor extremo final admisible por el orden de umbrales.
        vector<N> tails;
        for(const auto& cut:orders(qs))
            if(any_of(ups1.begin(),ups1.end(),[&](const Vec& u){return covered(cut,u,w[r]);})){
                N last=total-cut.back();
                if(find(tails.begin(),tails.end(),last)==tails.end())tails.push_back(last);
            }
        if(tails.empty())continue;
        for(const auto& a:orders(ps)){
            N stamp=0;
            for(auto z:a)if(le(z,total)&&any_of(tails.begin(),tails.end(),[&](N t){return le(total,z+t);}))stamp=z;
            if(!stamp)continue;
            for(auto& upper:ups2){
                if(!covered(a,upper,w[s]))continue;
                for(auto y:a)if(le(y,stamp)&&le(upper.front(),y)&&le(y,upper.front()+w[s]))return true;
            }
        }
    }while(next_permutation(o.begin(),o.end()));return false;
}
int main(int argc,char**argv){
    int trials=argc>1?stoi(argv[1]):1000;mt19937 random(72103);int holes=0;array<int,3> types{},fail{};
    for(int i=0;i<trials;i++){
        Data d;genuine(d,4+random()%23,random);array<int,6> rank{0,1,2,3,4,5};shuffle(rank.begin(),rank.end(),random);
        types[d.triples.size()]++;if(!run(d,rank)){
            if(crossed(d,rank))continue;
            fail[d.triples.size()]++;
            holes++;if(holes<=8){cout<<"L "<<d.L<<" s ";for(auto x:d.count)cout<<x<<",";
                cout<<" pesos ";for(auto x:rank)cout<<x;cout<<" triple ";for(auto x:d.triples)cout<<x<<",";
                cout<<" aristas ";for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(d.attached[i][j])cout<<i<<j<<",";
                cout<<" cualquier orden "<<run(d,rank,true)<<endl;}
        }
    }
    for(int j=0;j<3;j++)cout<<j<<" triples especiales, casos "<<types[j]<<", pendientes "<<fail[j]<<endl;
    cout<<"geometrias "<<trials<<" sin orden "<<holes<<" familias de palabras "<<memo.size()<<endl;
}
