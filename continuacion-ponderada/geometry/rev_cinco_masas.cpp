// Dos autómatas de cortes independientes recorren el mismo orden puntual.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using H=array<int,6>;
set<string> necklaces(int colors,int limit){
    set<string> all;
    auto walk=[&](auto&& self,string path)->void{
        if(path.size()>=2 && path.size()%2==0){
            string best=path,r=path;
            for(int dir=0;dir<2;dir++){
                reverse(r.begin(),r.end());
                for(size_t j=0;j<r.size();j++){best=min(r,best);rotate(r.begin(),r.begin()+1,r.end());}
            }
            all.insert(best);
        }
        if(int(path.size())==limit)return;
        for(char v='0';v<'0'+colors;v++){
            bool allowed=true;
            for(size_t i=0;i<path.size();i++)if(path[i]==v && (v=='0'||i%2==path.size()%2))allowed=false;
            if(allowed)self(self,path+v);
        }
    };
    walk(walk,"");return all;
}
H add(H h,int t){for(int i=0;i<=t;i++)h[i]++;return h;}
bool le(const H& u,const H& v){for(int i=1;i<6;i++)if(u[i]>v[i])return false;return true;}
struct Wall{
    vector<H> sums;
    vector<int> advance(const vector<int>& before,H lo,H hi,H guarded,int L,bool force)const{
        vector<int> next;vector<bool> seen(sums.size());
        for(int prev:before)for(int bits=(sums.size()-1)^prev;bits;bits&=bits-1){
            int mask=prev|(bits&-bits);
            if(seen[mask])continue;seen[mask]=true;
            if(le(lo,sums[mask]) && le(sums[mask],hi) && (!force||le(add(sums[mask],L),guarded)))next.push_back(mask);
        }
        return next;
    }
};
bool verify(const string& key,H counts,int L){
    int n=0;for(int a:counts)n+=a;
    array<Wall,2> walls;
    for(int side=0;side<2;side++){
        auto& w=walls[side];w.sums.resize(1<<(n/2));
        for(size_t u=1;u<w.sums.size();u++){
            int v=key[side*(n/2)+__builtin_ctz(u)];
            w.sums[u]=add(add(w.sums[u&(u-1)],v/6),v%6);
        }
    }
    auto take=[&](){int m=5;while(!counts[m])m--;counts[m]--;return m;};
    int M=take(),N=take(),F=5;while(!counts[F])F--;
    for(int hook=L<0?0:1;hook<=(L<0?0:n/2-1);hook++)for(auto [g,h]:{pair{M,N},pair{N,M}}){
        auto dfs=[&](auto&& self,H prefix,int stage,const vector<int>& B,const vector<int>& C)->bool{
            if(stage==n/2)return true;
            for(int a=5;a>=0;--a)if(counts[a] && (stage>1||a==F)){
                counts[a]--;H odd=add(prefix,a);
                for(int b=a;b>=0;--b)if(counts[b]){
                    H even=add(odd,b);
                    auto left=walls[0].advance(B,even,add(odd,g),add(even,g),L,stage==hook);
                    if(left.empty())continue;
                    auto right=walls[1].advance(C,even,add(odd,h),add(even,h),L,stage==hook);
                    if(right.empty())continue;
                    counts[b]--;bool ok=self(self,even,stage+1,left,right);counts[b]++;
                    if(ok){counts[a]++;return true;}
                }
                counts[a]++;
            }
            return false;
        };
        if(dfs(dfs,H{},1,{0},{0}))return true;
    }
    return false;
}
int main(){
    auto cores=necklaces(6,10),small=necklaces(4,6),smaller=necklaces(3,4);
    small.insert("");smaller.insert("");vector<string> extra;
    for(auto r:cores)if(count(r.begin(),r.end(),'4')==1 && r.find_first_of("35")==string::npos)extra.push_back(r);
    int tries=0,sep=0;unordered_set<string> checked;
    for(const string& core:cores){
        int M=count(core.begin(),core.end(),'5'),N=count(core.begin(),core.end(),'4'),F=count(core.begin(),core.end(),'3');
        bool same=(M==2 && (N==1||N==2)) || (M==1&&N==1&&(F==1||F==2));
        bool diff=M==1&&N==0&&(F==1||F==2);
        if(!same&&!diff)continue;
        if(same){
            int p=core.find('5'),q=M==2?core.find('5',p+1):core.find('4');
            if((q-p)%2==0)continue;
        }
        for(const string& other:(same?vector<string>{""}:extra))for(const string& sample:(M==2?small:smaller)){
            string points=core+other+sample;
            if(count(points.begin(),points.end(),'0')>1)continue;
            int L=sample.empty()?-1:*max_element(sample.begin(),sample.end())-'0';
            for(int e=0;e<1+!other.empty();e++)for(int t=0;t<1+!sample.empty();t++){
                tries++;sep+=diff;array<string,2> edges;
                for(auto [ring,phase]:{pair{core,0},pair{other,e},pair{sample,t}})
                    for(int s=0;s<2;s++)for(size_t i=phase^s;i<ring.size();i+=2){
                        int u=ring[i]-'0',v=ring[(i+1)%ring.size()]-'0';
                        edges[s]+=char(6*min(u,v)+max(u,v));
                    }
                for(auto& w:edges)sort(w.begin(),w.end());
                if(edges[0]>edges[1])swap(edges[0],edges[1]);
                string key=edges[0]+edges[1]+char(L+1);
                if(!checked.insert(key).second)continue;
                H counts{};for(char p:points)counts[p-'0']++;
                assert(verify(key,counts,L));
            }
        }
    }
    cout<<"Formas "<<tries<<", núcleo separado "<<sep<<", firmas resueltas "<<checked.size()<<"\n";
}
