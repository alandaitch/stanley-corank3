// Busca contraejemplos en dos matchings de tamaño variable. Dominancia para el cono completo.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using Set=unsigned;
struct Search{
    int n,binary=0,zero=0;Set low;array<vector<Set>,2> edges;array<Set,2> caps;
    unordered_set<uint64_t> bad;uint64_t seen=0;
    bool le(Set a,Set b){
        for(int s=zero;s<n;s++){
            if(s>zero&&s<binary+zero)continue;
            if(__builtin_popcount(a>>s)>__builtin_popcount(b>>s))return false;
        }
        return true;
    }
    vector<Set> next(int c,Set prev,Set lower,Set upper){
        vector<Set> out;
        for(auto e:edges[c])if(!(prev&e)){
            Set u=prev|e;if(le(lower,u)&&le(u,upper))out.push_back(u);
        }
        return out;
    }
    bool go(Set p,Set b,Set c){
        if(p==low)return true;
        uint64_t key=(uint64_t(p)<<(n+n))|(uint64_t(b)<<n)|c;
        if(bad.count(key))return false;
        seen++;
        for(Set r=low^p;r;r&=r-1){
            Set second=r&-r;
            // Cualquier otro punto de mayor peso debe ir primero en esta pareja.
            for(Set m=(low^p)&~(second|(second-1));m;m&=m-1){
                Set first=m&-m;
                if(!p&&first!=(low+1)/2)continue;
                Set upper=p|first,lower=upper|second;
                auto L=next(0,b,lower,upper|caps[0]);
                if(L.empty())continue;
                auto R=next(1,c,lower,upper|caps[1]);
                for(auto x:L)for(auto y:R)if(go(lower,x,y))return true;
            }
        }
        bad.insert(key);return false;
    }
    bool solve(bool swap){
        bad.clear();
        caps={1u<<(n-2),1u<<(n-1)};if(swap)std::swap(caps[0],caps[1]);
        return go(0,0,0);
    }
};
void family(int left,int lights,int z,int used,int lm,vector<Set>& edges,vector<vector<Set>>& ms){
    if(!left){
       for(int i=0;i<lights;i+=2)edges.push_back((1u<<(z+used+i))|(1u<<(z+used+i+1)));
       ms.push_back(edges);edges.resize(edges.size()-lights/2);
       return;
    }
    int a=left&-left,rest=left^a;
    for(int r=rest;r;r&=r-1){int b=r&-r;edges.push_back(a|b);
        family(rest^b,lights,z,used,lm,edges,ms);edges.pop_back();}
    if(lights){edges.push_back(a|(1u<<(z+used)));
       family(rest,lights-1,z,used+1,lm,edges,ms);edges.pop_back();}
}
int main(int argc,char**argv){
   int h=argc>1?atoi(argv[1]):6,l=argc>2?atoi(argv[2]):7,z=argc>3?atoi(argv[3]):1;
   int n=h+l+z;assert(n%2==0&&n<=20);
   int special=((1u<<h)-1)<<(l+z);if(z)special|=1;
   vector<vector<Set>> ms;vector<Set> e;family(special,l,z,0,l,e,ms);
   Search s;s.n=n;s.low=(1u<<(n-2))-1;s.binary=l;s.zero=z;
   int holes=0;long long pairs=0;
   for(unsigned i=0;i<ms.size();i++)for(unsigned j=i;j<ms.size();j++){
      s.edges={ms[i],ms[j]};bool works=s.solve(false)||s.solve(true);
      if(!works)holes++;
      pairs++;
   }
   cout<<"h="<<h<<" b="<<l<<" cero="<<z<<" paredes="<<ms.size()<<" pares="<<pairs
       <<" abiertos="<<holes<<" estados="<<s.seen<<endl;
   assert(!holes);
}
