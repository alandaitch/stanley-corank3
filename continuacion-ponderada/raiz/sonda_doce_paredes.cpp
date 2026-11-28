#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
constexpr int n=12,full=(1<<n)-1, k=n/2, h=1<<k, wds=163;
using Row=array<uint64_t,wds>;
vector<array<unsigned short,h>> unions;
vector<Row> needs;
vector<unsigned char> dom;
void enumMatch(int avail,vector<int>&edges){
    if(!avail){
        array<unsigned short,h> u{};
        for(int s=1;s<h;s++)u[s]=u[s&(s-1)]|edges[__builtin_ctz(s)];
        unions.push_back(u);return;
    }
    int v=avail&-avail;
    for(int s=avail^v;s;s&=s-1){
        int w=s&-s;edges.push_back(v|w);enumMatch(avail^(v|w),edges);edges.pop_back();
    }
}
bool le(int s,int t){return dom[s*(full+1)+t];}
long long run(const vector<int>&ord){
    // Dos prefijos consecutivos necesitan el mismo corte de cardinalidad par.
    int s0=0;array<vector<char>,2> good;
    for(auto& x:good)x.resize(1<<n);
    for(int j=0;j<k-1;j++){
        int lo1=s0|(1<<ord[2*j]);
        int lo2=lo1|(1<<ord[2*j+1]);s0=lo2;
        for(int u=0;u<=full;u++)if(__builtin_popcount(u)==2*j+2&&le(lo2,u)){
            good[0][u]=le(u,lo1|(1<<(n-2)));
            good[1][u]=le(u,lo1|(1<<(n-1)));
        }
    }
    array<Row,2> can{};int nm=unions.size();
    for(int i=0;i<nm;i++){
        const auto&un=unions[i];
        array<unsigned char,h> reach{};reach[0]=3;
        for(int s=1;s<h-1;s++){
            unsigned v=(good[1][un[s]]?2U:0U)|(good[0][un[s]]?1U:0U);
            if(!v)continue;
            unsigned covers=0;
            for(int t=s;t;t&=t-1){covers|=reach[s^(t&-t)];if((covers&v)==v)break;}
            reach[s]=covers&v;
        }
        unsigned flags=0;for(int j=1;j<h;j<<=1)flags|=reach[h-1-j];
        for(int z=0;z<2;z++)if(flags>>z&1)can[z][i/64]|=1ULL<<(i%64);
    }
    long long cnt=0;
    for(int i=0;i<nm;i++){
        bool a=can[0][i/64]>>(i%64)&1,b=can[1][i/64]>>(i%64)&1;
        for(int t=0;t<wds;t++){
            if(a)needs[i][t]&=~can[1][t];
            if(b)needs[i][t]&=~can[0][t];
            cnt+=__builtin_popcountll(needs[i][t]);
        }
    }
    return cnt;
}
int main(int argc,char**argv){
    int limit=argc>1?stoi(argv[1]):22680;
    dom.resize((full+1)*(full+1));
    for(int s=0;s<=full;s++)for(int t=0;t<=full;t++)
        dom[s*(full+1)+t]=(s==0)||(t&&31-__builtin_clz(s)<=31-__builtin_clz(t)&&
            le(s^(1<<(31-__builtin_clz(s))),t^(1<<(31-__builtin_clz(t)))));
    vector<int> ed;enumMatch(full,ed);int m=unions.size();
    assert(m==10395&&wds==(m+63)/64);
    needs.resize(m);for(auto& bits:needs){
        bits.fill(~0ULL);bits.back()=(1ULL<<(m%64))-1;
    }
    vector<int> ord(n-2);ord[0]=n-3;iota(ord.begin()+1,ord.end(),0);
    long long left=(long long)m*m;int checked=0;
    auto loop=[&](auto&& self,int i,int remaining)->void{
        if(!left||checked>=limit)return;
        if(!remaining){
            auto nw=run(ord);checked++;
            if(checked<=5||checked%1000==0||!nw)cout<<checked<<" abiertas "<<nw<<endl;
            left=nw;return;
        }
        for(int p=remaining;p;p&=p-1){
            int u=__builtin_ctz(p);
            if(i==0&&u!=n-3)continue;
            for(int q=remaining&((1<<u)-1);q;q&=q-1){
                int v=__builtin_ctz(q);ord[i]=u;ord[i+1]=v;
                self(self,i+2,remaining^(1<<u)^(1<<v));
                if(!left||checked>=limit)return;
            }
        }
    };
    loop(loop,0,(1<<(n-2))-1);
    cout<<"pares "<<(long long)m*m<<" pendientes "<<left<<endl;
    return limit>=22680 && left!=0 ? 1 : 0;
}
