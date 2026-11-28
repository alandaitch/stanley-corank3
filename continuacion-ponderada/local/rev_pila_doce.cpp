// Máscaras de todos los órdenes de eliminación aceptados por cada emparejamiento.
// Después se contrasta la intersección de ambas familias en ambos sentidos.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Word=uint64_t;
constexpr int n=12,low=1023,points=4095;
using EdgeList=array<int,6>;
struct Node{int key=-1;int leaf=-1;vector<int> children;};
vector<Node> trie(1);
vector<pair<int,int>> constraints;
map<pair<int,int>,int> booked;
int leaves;
void build(int vertex,int prefix){
    if(prefix==low){trie[vertex].leaf=leaves++;return;}
    for(int hi=9;hi>=1;hi--){
        if((prefix&(1<<hi))||(prefix==0&&hi!=9))continue;
        for(int lo=hi-1;lo>=0;lo--){
            if(prefix&(1<<lo))continue;
            int upper=prefix|(1<<hi),lower=upper|(1<<lo);
            auto [it,added]=booked.emplace(make_pair(lower,upper),constraints.size());
            if(added)constraints.emplace_back(lower,upper);
            int next=trie.size();trie[vertex].children.push_back(next);
            trie.push_back(Node{it->second,-1,{}});build(next,lower);
        }
    }
}
void get_families(int used,int next,EdgeList& list,vector<EdgeList>& all){
    if(next==6){all.push_back(list);return;}
    int unused=points^used,a=unused&-unused;
    for(int r=unused^a;r;r&=r-1){
        int pair=a|(r&-r);list[next]=pair;get_families(used|pair,next+1,list,all);
    }
}
bool le(int left,int right){
    for(int i=0;i<12;i++)
        if(__builtin_popcount(left>>i)>__builtin_popcount(right>>i))return false;
    return true;
}
int main(){
   build(0,0);assert(leaves==22680);int words=(leaves+63)/64;
   vector<EdgeList> all;EdgeList tmp{};get_families(0,0,tmp,all);assert(all.size()==10395);
   vector<array<vector<unsigned char>,2>> ok(constraints.size());
   for(unsigned i=0;i<ok.size();i++){
      auto [lower,upper]=constraints[i];int card=__builtin_popcount(lower);
      for(int c=0;c<2;c++){
         ok[i][c].resize(4096);
         for(int s=0;s<=points;s++)if(__builtin_popcount(s)==card)
           ok[i][c][s]=le(lower,s)&&le(s,upper|(1<<(10+c)));
      }
   }
   vector<array<vector<Word>,2>> signatures(all.size());
   array<Word,6> one{};
   for(int b=0;b<6;b++)for(int s=0;s<64;s++)if(s&(1<<b))one[b]|=Word(1)<<s;
   auto extend=[&](Word s){return
      ((s<<1)&one[0])|((s<<2)&one[1])|((s<<4)&one[2])|
      ((s<<8)&one[3])|((s<<16)&one[4])|((s<<32)&one[5]);
   };
   vector<array<Word,2>> valid(constraints.size());
   vector<vector<int>> keys_by_card(6);
   for(unsigned i=0;i<constraints.size();i++)keys_by_card[__builtin_popcount(constraints[i].first)/2].push_back(i);
   for(unsigned i=0;i<all.size();i++){
      auto& row=signatures[i];for(auto& r:row)r.resize(words);
      fill(valid.begin(),valid.end(),array<Word,2>{0,0});
      for(int s=1;s<63;s++){
         int cut=0;for(int j=0;j<6;j++)if(s>>j&1)cut|=all[i][j];
         for(int key:keys_by_card[__builtin_popcount(s)])
             for(int c=0;c<2;c++)if(ok[key][c][cut])valid[key][c]|=Word(1)<<s;
      }
      auto dfs=[&](auto&& self,int v,Word a,Word b)->void{
         int leaf=trie[v].leaf;
         if(leaf>=0){
            for(int c=0;c<2;c++)if(c?b:a)row[c][leaf/64]|=Word(1)<<(leaf%64);
            return;
         }
         a=extend(a);b=extend(b);
         for(int w:trie[v].children){auto mask=valid[trie[w].key];Word x=a&mask[0],y=b&mask[1];
            if(x|y)self(self,w,x,y);
         }
      };
      dfs(dfs,0,1,1);
   }
   long long pairs=0,holes=0;
   for(unsigned i=0;i<all.size();i++)for(unsigned j=i;j<all.size();j++){
      auto& a=signatures[i];auto& b=signatures[j];bool works=false;
      for(int k=0;k<words;k++)if((a[0][k]&b[1][k])|(a[1][k]&b[0][k])){works=true;break;}
      if(!works){
          if(holes<3){for(auto id:{i,j}){for(int mask:all[id])cout<<mask<<" ";cout<<"/ ";}cout<<endl;}
          holes++;
      }
      pairs++;
   }
   cout<<"Emparejamientos "<<all.size()<<", palabras "<<leaves<<", condiciones "<<valid.size()
       <<", pares no orientados "<<pairs<<", sin testigo "<<holes<<endl;
   assert(!holes);
}
