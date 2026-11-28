// g++ -std=c++17 -O3 rev_cuatro_excepciones.cpp -o /tmp/cuatro && /tmp/cuatro
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using V=array<int,4>;
V add(V x,V y){for(int j=0;j<4;j++)x[j]+=y[j];return x;}
bool le(V a,V b){for(int j=0;j<4;j++)if(a[j]>b[j])return false;return true;}
V rep(int rank){V a{};for(int j=0;j<=rank;j++)a[j]=1;return a;}
using Params=array<int,12>;
map<Params,bool> memo;
uint64_t trees=0;
bool bridge(int L,int s,int t,int edge,int trip,array<int,4>rank){
    // aristas PQ,PR,PS,QR,QS; triple 0, PQR, PQS o PRS
    Params key{L,s,t,edge,trip,rank[0],rank[1],rank[2],rank[3]};
    if(memo.count(key))return memo[key];
    const V b=rep(rank[0]),Q=rep(rank[1]),R=rep(rank[2]),S=rep(rank[3]),bb=add(b,b);
    vector<V> atoms{Q,R,S};vector<V> lo;int fused=0;
    for(int i=0;i<3;i++){
        if(trip>>i&1)continue;
        bool attached=edge>>i&1;lo.push_back(attached?add(atoms[i],b):atoms[i]);fused+=attached;
    }
    if(trip){V v{};for(int i=0;i<3;i++)if(trip>>i&1)v=add(v,atoms[i]);lo.push_back(v);}
    lo.insert(lo.end(),s,bb);lo.insert(lo.end(),L-fused-2*s,b);
    const int full=(1<<lo.size())-1;
    vector<V> sum(full+1);
    for(int mask=1;mask<=full;mask++)sum[mask]=add(sum[mask&(mask-1)],lo[__builtin_ctz(mask)]);
    int er=edge>>3&1,es=edge>>4&1;
    vector<V> high{er?add(R,b):R};
    auto tryUpper=[&](auto&& self,int singles,int pairs)->bool{
        if(singles||pairs){
            if(pairs){
                high.push_back(add(high.back(),bb));if(self(self,singles,pairs-1))return true;high.pop_back();
            }
            if(singles){
                high.push_back(add(high.back(),b));if(self(self,singles-1,pairs))return true;high.pop_back();
            }
            return false;
        }
        trees++;vector<int>covered(full+1,-1);covered[0]=0;
        for(int mask=1;mask<full;mask++){
            int t=-1;
            for(int x=mask;x;x&=x-1)t=max(t,covered[mask^(x&-x)]);
            if(t<0)continue;
            for(;t<(int)high.size() && le(high[t],sum[mask]) && le(sum[mask],add(high[t],Q));t++){}
            if(t==(int)high.size())return true;
            // Si una coordenada ya sobrepasa el extremo de la próxima ventana, no se recupera.
            if(le(sum[mask],add(high[t],Q)))covered[mask]=t;
        }
        return false;
    };
    return memo[key]=tryUpper(tryUpper,L-er-es-2*t,t);
}
int main(){
    array<array<int,2>,6> ed{{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}};
    long long profiles=0,without=0;
    for(int L:{4,5})for(int triple:{0,7,11,13,14})for(int edges=0;edges<64;edges++){
        array<int,4> nbr{};bool forbidden=false;
        for(int i=0;i<6;i++)if(edges>>i&1){
            auto [u,v]=ed[i];if((triple>>u&1)&&(triple>>v&1))forbidden=true;
            nbr[u]|=1<<v;nbr[v]|=1<<u;
        }
        if(forbidden)continue;
        for(int ca=0;ca<3;ca++)for(int cb=ca;cb<3;cb++)for(int cc=cb;cc<3;cc++)for(int cd=cc;cd<3;cd++){
            array<int,4> count{ca,cb,cc,cd};bool possible=true;
            for(int i=0;i<4;i++)if(2*count[i]+__builtin_popcount(unsigned(nbr[i]))>L)possible=false;
            if(!possible)continue;
            array<int,5> rank{0,1,2,3,4};
            do{
                bool found=false;
                for(int p=0;p<4&&!found;p++)for(int q=p+1;q<4&&!found;q++){
                    if(triple && !(triple>>p&1))continue;
                    for(int r=0;r<4&&!found;r++)if(r!=p && r!=q){
                        int s=6-p-q-r;array<int,3> other{q,r,s};int tr=0,ee=0;
                        for(int j=0;j<3;j++){
                            if(triple>>p&1 && triple>>other[j]&1)tr|=1<<j;
                            if(nbr[p]>>other[j]&1)ee|=1<<j;
                        }
                        if(nbr[q]>>r&1)ee|=8;
                        if(nbr[q]>>s&1)ee|=16;
                        vector<int> weightRanks{rank[4],rank[q],rank[r],rank[s]};
                        array<int,4> local{};
                        for(int j=0;j<4;j++)local[j]=count_if(weightRanks.begin(),weightRanks.end(),[&](int y){return y<weightRanks[j];});
                        found=bridge(L,count[p],count[q],ee,tr,local);
                    }
                }
                profiles++;if(!found)without++;
            }while(next_permutation(rank.begin(),rank.end()));
        }
    }
    cout<<"Perfiles completos "<<profiles<<", sin certificado "<<without<<"\n";
    cout<<"Problemas locales distintos "<<memo.size()<<", cadenas superiores contrastadas "<<trees<<"\n";
    assert(!without);
}
