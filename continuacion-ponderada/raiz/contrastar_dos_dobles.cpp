// Cruza las particiones del total de los lápices con un índice de pares exteriores.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Histogram=array<int,28>;
static int pairs(int n){return n*(n-1)/2;}
struct External {
 Histogram freq{};
 int incidence=0;
};
struct Scan {
 int J,k,K,e,f,H,cap,V,N,base;
 Histogram E{},G{};
 map<int,vector<External>> bypairs;
 vector<int> maxInc;
 long long profiles=0,simulated=0,stacks=0;
 void external(int length,int remaining,int accumulated,int incidence){
  if(incidence+length*remaining<base)return;
  if(length==2){
   E[2]=remaining;
   int key=accumulated+remaining, I=incidence+2*remaining;
   if(key<=pairs(V)-pairs(f)){
    bypairs[key].push_back({E,I});
    maxInc[key]=max(maxInc[key],I);
   }
   return;
  }
  for(int number=int(length==H);number<=remaining;number++){
   E[length]=number;
   external(length-1,remaining-number,accumulated+number*pairs(length),incidence+number*length);
  }
 }
 bool allocate(Histogram hist){
  // Se construyen etiquetas y se verifican ambas sumas, orden y disponibilidad.
  hist[K]--;
  vector<int> init(J);
  for(int j=0;j<J;j++)for(int w=j+3;w<=J+2;w++)init[j]+=(w-j-2)*hist[w];
  vector<int> rest=init, labels(J,0), rows;
  for(int i=1;i<k;i++)rows.push_back(i);
  rows.insert(rows.end(),K,k);
  while(!rest.empty()){
   while(!rest.empty()&&rest.back()==0)rest.pop_back();
   int m=rest.size();if(!m)break;
   if((int)rows.size()<=m)return false;
   vector<int> used(m);int q=0;
   for(int i=0;i<m;i++){
    int offer=min(k,rows[rows.size()-m-1]+m-1-i);
    if(i==q&&rest[i]>=offer){used[i]=offer;q++;}
    else used[i]=rest[i];
    if(used[i]<=0)return false;
    if(i>0 && (used[i-1]<used[i] || (used[i-1]==used[i] && used[i]!=k)))return false;
    if(i<q && used[i]>rows[rows.size()-i-2])return false;
    labels[i]+=used[i];
   }
   if(q)rows.resize(rows.size()-q-1);
   for(int i=q;i<m;i++)for(int j=0;j<1+(i==0);j++){
    auto at=lower_bound(rows.begin(),rows.end(),used[i]);
    if(at==rows.end())return false;
    rows.erase(at);
   }
   rest.resize(q);for(int i=0;i<q;i++)rest[i]-=used[i];
  }
  return labels==init;
 }
 void check(int pencilPairs,int count,int largest,int eligible){
  int key=pairs(V)-pairs(f)-pencilPairs;
  if(eligible<4||count<2*(H-int(f>0))||count+e<V||key<0||key>=(int)maxInc.size())return;
  int lower=base+max(0,count+2*int(f>0)-2*H);
  lower=max(lower,e+f*largest+(N-largest)*(largest-1));
  if(e<f*largest)return;
  // Al menos estos puntos no pueden estar en los H rayos que cortan la mayor.
  int tail=0;
  for(int z=cap;z>0;z--){
   lower=max(lower,base+2*N-2*H*z-tail);
   int raysAbove=0;for(int j=z;j<=cap;j++)raysAbove+=G[j];
   tail+=raysAbove;
  }
  if(maxInc[key]<lower)return;
  for(const auto &cand:bypairs[key]){
   if(cand.incidence<lower)continue;
   auto total=cand.freq;
   total[f+4]++;for(int j=1;j<=cap;j++)total[j+2]+=G[j];
   int a=0,b=0;
   for(int j=total.size()-1;j>=2;j--)if(total[j]){
    if(!a){a=j;if(total[j]>=2)b=j;}else if(!b)b=j;
   }
   if(a!=K||b!=J+2)continue;
   profiles++;
   // La primera reserva exacta descuenta C(J-q,2) del coste usual.
   int nonordinary=-int(K>=3);for(int j=3;j<=K;j++)nonordinary+=total[j];
   int bound=k/2;
   if(J>=2){int s=0;while((s+1)*(s+1)<=nonordinary)s++;bound=min(bound,(k+1+s)/3);}
   int q=0;for(int level=1;level<=J;level++){
    int R=-max(0,K-level-1);for(int j=level+2;j<=K;j++)R+=(j-level-1)*total[j];
    if(R<k)break;q=level;
   }
   if(e>=bound+pairs(J)-pairs(J-q))continue;
   simulated++;
   if(!allocate(total)){
    cout<<"Falla "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<f<<" "<<H<<" "<<cap<<" G";
    for(int j=1;j<=cap;j++)cout<<" "<<G[j];
    cout<<" E";for(int j=2;j<=H;j++)cout<<" "<<cand.freq[j];cout<<endl;
    exit(1);
   }
   stacks++;
  }
 }
 void pencils(int length,int mass,int p,int groups,int largest,int eligible){
  if(length==1){G[1]=mass;check(p,groups+mass,max(1,largest),eligible);return;}
  int bucket=pairs(V)-pairs(f)-p;
  if(bypairs.empty()||bucket<bypairs.begin()->first||
     bucket-mass*(length-1)/2>bypairs.rbegin()->first)return;
  for(int number=0;number<=mass/length;number++){
   G[length]=number;
   pencils(length-1,mass-number*length,p+number*pairs(length),
           groups+number,number?max(largest,length):largest,eligible+(length>=3?number:0));
  }
 }
 void run(){
  V=k+K-4;N=V-f;base=H+e-1+(H-2)*(V-H);
  maxInc.assign(pairs(V)+1,-1);
  external(H,e,0,0);pencils(cap,2*N,0,0,0,0);
 }
};
int main(int argc,char**argv){
 assert(argc==4);ifstream f(argv[1]);assert(f);string line;long long count[3]={},s=0;
 while(getline(f,line)){
  istringstream row(line);if(line.empty())continue;
  if(line[0]=='s')row.ignore(2);else if(!isdigit(line[0]))continue;
  Scan x{};if(!(row>>x.J>>x.k>>x.K>>x.e>>x.f>>x.H>>x.cap))continue;
  if(x.J<stoi(argv[2])||x.J>stoi(argv[3]))continue;
  x.run();s++;count[0]+=x.profiles;count[1]+=x.simulated;count[2]+=x.stacks;
 }
 cout<<"Escenarios "<<s<<", perfiles compatibles "<<count[0]<<", cadenas comprobadas "<<count[2]<<" de "<<count[1]<<endl;
}
