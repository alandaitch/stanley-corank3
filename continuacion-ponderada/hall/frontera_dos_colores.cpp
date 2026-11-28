// g++ -std=c++17 -O3 frontera_dos_colores.cpp -o /tmp/frontera && /tmp/frontera
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using Groups=array<int,5>; // BB, BC, CC, B, C
vector<Groups> profiles(int k,int m){
    vector<Groups> out;
    for(int t=0;t<=min(k,m);t++)for(int p=0;2*p<=k-t;p++)for(int q=0;2*q<=m-t;q++)
        out.push_back({p,t,q,k-t-2*p,m-t-2*q});
    return out;
}
vector<int> upperTail(Groups g,int B,int C){
    auto [bb,bc,cc,b,c]=g;assert(bc<=2);
    int d=min(cc,(2-bc)/2),s=min(c,2-bc-2*d);
    if(s+2*d<2-bc && d<cc)d++;
    vector<int> parts;
    auto put=[&](int n,int w){parts.insert(parts.end(),n,w);};
    put(s,C);put(d,2*C);put(bc,B+C);put(bb,2*B);put(b,B);put(c-s,C);put(cc-d,2*C);
    partial_sum(parts.begin(),parts.end(),parts.begin());
    if(parts.size())parts.pop_back();return parts;
}
bool solve(Groups start,const vector<int>&cuts,int k,int m,int B,int C){
    const array<int,5>w={2*B,B+C,2*C,B,C};
    array<int,5> stride{};int product=1;
    for(int i=0;i<5;i++){stride[i]=product;product*=start[i]+1;}
    vector<char>dead(product);
    auto visit=[&](auto&& self,Groups&g,int id,int x)->bool{
        if(!id)return true;
        if(dead[id])return false;
        dead[id]=1;
        int nb=2*g[0]+g[1]+g[3], nc=2*g[2]+g[1]+g[4];
        auto it=upper_bound(cuts.begin(),cuts.end(),x);
        int ceiling=it==cuts.end()?k*B+m*C:*it+B;
        constexpr array<int,5> Bs={2,1,0,1,0},Cs={0,1,2,0,1};
        for(int i=0;i<5;i++)if(g[i] && x+w[i]<=ceiling){
            if(k>=12 && Cs[i] && nb-Bs[i]<4)continue;
            if(m>=12 && Bs[i] && nc-Cs[i]<4)continue;
            g[i]--;
            bool ok=self(self,g,id-stride[i],x+w[i]);g[i]++;
            if(ok)return true;
        }
        return false;
    };
    return visit(visit,start,product-1,0);
}
int main(int argc,char**argv){
    bool equal=argc==2 && string(argv[1])=="igual";
    assert(argc==1||equal);
    vector<pair<int,int>> limits;
    for(int b=1;b<=14;b++)for(int c=1;c<=b;c++)if(gcd(b,c)==1)limits.emplace_back(b,c);
    sort(limits.begin(),limits.end(),[](auto x,auto y){return x.first*y.second<y.first*x.second;});
    auto samples=limits;
    for(size_t j=1;j<limits.size();j++)samples.emplace_back(limits[j].first+limits[j-1].first,limits[j].second+limits[j-1].second);
    samples.emplace_back(15,1);
    uint64_t n=0,protectedTails=0;
    for(auto [B,C]:samples)for(int k=equal?0:1;k<=13;k++)for(int m=0;m<=13;m++)if(min(k-int(!equal),m)<=2){
        for(auto high:profiles(k-int(!equal),m)){
            auto cuts=upperTail(high,B,C);
            for(auto low:profiles(k,m)){
                assert(solve(low,cuts,k,m,B,C));n++;
                if(k>=12||m>=12)protectedTails++;
            }
        }
    }
    cout<<"Fronteras de razones "<<limits.size()<<", cámaras abiertas "<<samples.size()-limits.size()<<"\n";
    cout<<"Pares de particiones con testigo "<<n<<", con guarda de cuatro unidades "<<protectedTails<<"\n";
}
