// Busca generadores de grado fijo y verifica por divisibilidad todo el vector pedido.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Mono=array<int,3>;
int tri(int d){return d<0?0:(d+1)*(d+2)/2;}
struct Search{
 int D;vector<Mono> top,cells;vector<vector<int>> down;vector<int> target,count,cov,ind,chosen,avail;mt19937 rng;
 Search(int k,int K,const vector<int>&nums,int salt):D(k+K-3),target(D+1),count(D+1),rng(salt){
  int W=k+K;
  for(int d=0;d<=D;++d){
   target[d]=tri(d)-tri(d-W+K);
   for(int i=0;i<int(nums.size());i++)target[d]-=nums[i]*tri(d-W+i+3);
   for(int x=0;x<=d;x++)for(int y=0;y<=d-x;y++)cells.push_back({x,y,d-x-y});
  }
  cov.resize(cells.size());for(Mono a:cells)if(a[0]+a[1]+a[2]==D)top.push_back(a);
  down.resize(top.size());ind.resize(cells.size());
  for(int i=0;i<int(top.size());++i){
   for(int j=0;j<int(cells.size());++j){auto &v=cells[j];ind[j]=v[0]+v[1]+v[2];
    if(v[0]<=top[i][0]&&v[1]<=top[i][1]&&v[2]<=top[i][2])down[i].push_back(j);}
  }
 }
 void change(int i,int s){
  if(s==1){for(int j:down[i])if(cov[j]++==0)count[ind[j]]++;}
  else {for(int j:down[i])if(--cov[j]==0)count[ind[j]]--;}
 }
 int score(){int err=0;for(int d=0;d<D;d++)err+=abs(count[d]-target[d]);return err;}
 bool work(int budget){
  if(target[D]<1||target[D]>int(top.size()))return false;
  for(int run=0;run<20;run++){
   fill(count.begin(),count.end(),0);fill(cov.begin(),cov.end(),0);
   chosen.clear();avail.clear();
   vector<int> ids(top.size());iota(ids.begin(),ids.end(),0);shuffle(ids.begin(),ids.end(),rng);
   for(int i:ids){if(int(chosen.size())<target[D]){chosen.push_back(i);change(i,1);}else avail.push_back(i);}
   int err=score();if(!err)return true;
   if(avail.empty())return false;
   for(int n=0;n<budget/20;n++){
    int ci=rng()%chosen.size(),ai=rng()%avail.size();
    int x=chosen[ci],y=avail[ai];
    change(x,-1);change(y,1);
    int test=score();double temp=.15+1.9*(1-double(n)/(budget/20));
    if(test<=err || double(rng())/rng.max()<exp((err-test)/temp)){
      err=test;swap(chosen[ci],avail[ai]);if(!err)return true;
    }else {change(y,-1);change(x,1);}
   }
  }return false;
 }
};
int main(int argc,char**argv){
 assert(argc>=3);ifstream in(argv[1]);string line;int success=0,total=0;while(getline(in,line)){
  if(line.rfind("f ",0)!=0)continue;
  istringstream s(line);char tag;int J,k,K,e,c;s>>tag>>J>>k>>K>>e>>c;
  vector<int> ns(J);for(int&v:ns)s>>v;
  Search find(k,K,ns,17281+total);total++;
  if(find.work(atoi(argv[2]))){
    assert(find.count==find.target);success++;cout<<"ok "<<line.substr(2)<<" |";
    for(int i:find.chosen){auto m=find.top[i];cout<<" "<<m[0]<<","<<m[1]<<","<<m[2];}
    cout<<"\n"<<flush;
  }else cout<<line<<"\n"<<flush;
 }cerr<<"perfiles "<<total<<" certificados "<<success<<" pendientes "<<total-success<<"\n";
}
