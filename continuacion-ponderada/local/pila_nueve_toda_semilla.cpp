// Certificados de pila, consultados con pesos concretos para separar regiones.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
constexpr int N=9,ALL=511,A=480;
using Word=vector<int>;
unsigned char relation[9][512][512];
int wt[512],lineat[9][9],maxbudget,nodes,seed,priority[9];
struct Stage{int center;Word cuts;};
vector<Stage> saved;
vector<Word> cases;
bool walk(int used,int before,const Word&old);
bool orders(int used,int x,int before,const Word& groups,int done,int mask,int catchmask,const Word&old,Word&cs){
 int limit=(1<<groups.size())-1,target=(1<<old.size())-1;
 if(done==limit){if(catchmask!=target)return false;saved.push_back({x,cs});if(walk(used|(1<<x),x,cs))return true;saved.pop_back();return false;}
 for(int k=0;k<(int)groups.size();k++)if(!(done>>k&1)){
  int next=mask|groups[k],caught=catchmask,ndone=done|(1<<k);
  if(ndone!=limit){
   for(int t=0;t<(int)old.size();t++)if(!(caught>>t&1)){
    if(relation[before][old[t]][next]==2){caught=-1;break;}
    if(relation[before][old[t]][next]==1)caught|=1<<t;
   }
   if(caught<0)continue;cs.push_back(next);
  }
  if(orders(used,x,before,groups,ndone,next,caught,old,cs))return true;
  if(ndone!=limit)cs.pop_back();
 }return false;
}
bool walk(int used,int before,const Word&old){
 if(used==ALL)return true;if(++nodes>maxbudget)return false;
 for(int j=0;j<9;j++){int x=priority[j];if(!(used>>x&1)){
  int seen=0;Word groups;
  for(int h=0;h<9;h++){int y=priority[h];if((used>>y&1)&&!(seen>>y&1)){int part=lineat[x][y]&used;groups.push_back(part);seen|=part;}}
  if(groups.size()<2)continue;Word cs;
  if(orders(used,x,before,groups,0,0,0,old,cs))return true;
 }}
 return false;
}
bool solve(const Word&geom,const array<int,9>&w,int randseed,int budget){
 wt[0]=0;for(int s=1;s<512;s++)wt[s]=wt[s&(s-1)]+w[__builtin_ctz(s)];
 for(int i=0;i<9;i++)for(int j=0;j<9;j++)lineat[i][j]=(1<<i)|(1<<j);
 Word initial=geom;
 for(int L:initial)for(int i=0;i<9;i++)if(L>>i&1)for(int j=0;j<9;j++)if(L>>j&1)lineat[i][j]=L;
 for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if(lineat[i][j]==((1<<i)|(1<<j)))initial.push_back(lineat[i][j]);
 iota(priority,priority+9,0);
 if(randseed){mt19937 rng(randseed);shuffle(initial.begin()+1,initial.end(),rng);shuffle(priority,priority+9,rng);}
 else stable_sort(priority,priority+9,[&](int x,int y){return w[x]<w[y];});
 for(int L:initial){
  maxbudget=budget;nodes=0;seed=L;saved.clear();if(walk(L,0,{}))return true;
 }
 return false;
}
int main(int argc,char**argv){
 ifstream in(argv[1]);ofstream cert(argv[2]),pending(argv[3]);
 for(int q=0;q<9;q++)for(int a=0;a<512;a++)for(int b=0;b<512;b++){
   int lower=0,upper=0;
   for(int j=0;j<9;j++){
     int sub=j<5?(2<<j)-1:1<<j;
     int d=__builtin_popcount(b&sub)-__builtin_popcount(a&sub);
     if(d<0)lower++;
     if(d>bool(sub&(1<<q)))upper++;
   }
   relation[q][a][b]=upper?2:lower?0:1;
 }
 int total=0,count=0;
 string s;while(getline(in,s)){
  istringstream row(s);int id,r;row>>id;Word lines;while(row>>r)lines.push_back(r);
  array<int,9> w{9,8,7,6,5,1,1,1,1};
  bool done=false;for(int k=0;k<2&&!done;k++)done=solve(lines,w,k,100);
  if(done){cert<<id<<" "<<seed;for(auto &t:saved){cert<<" / "<<t.center;for(int c:t.cuts)cert<<" "<<c;}cert<<"\n";count++;}
  else pending<<s<<"\n";
  total++;
 }
 cout<<"geometrias "<<total<<" nuevas "<<count<<" faltan "<<total-count<<endl;
}
