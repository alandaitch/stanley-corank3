// Ventanas entre composiciones de partes <=4 dejando un máximo al final.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;using Bits=unsigned long long;
struct State{array<int,4> qty;Bits cuts;};
int main(){
 vector<State> p[59]; using I=long long;I seen=0,up=0;
 for(int n=1;n<=58;n++)for(int i=0;i*4<=n;i++)for(int j=0;i*4+j*3<=n;j++)for(int k=0;i*4+j*3+k*2<=n;k++){
  array<int,4> a={n-i*4-j*3-k*2,k,j,i},b=a;int M=4;while(!b[M-1])M--;b[M-1]--;
  int s=0;Bits cuts=0;for(int d=4;d>=1;d--)for(int z=0;z<b[d-1];z++){s+=d;cuts|=1ULL<<s;}
  p[n].push_back({a,cuts});
 }
 for(int W=2;W<=52;W++)for(int u=2;u<=5;u++)for(auto a:p[W])for(auto b:p[W+u]){
  int t=a.qty[3],r=b.qty[3];if(r>t+1||(r==t+1&&!a.qty[1]))continue;
  Bits can=0;for(int i=0;i<=u;i++)can|=b.cuts>>i;
  assert(!(a.cuts&~can));seen++;up+=r==t+1;
 }
 cout<<"Pares de filas "<<seen<<", incrementos "<<up<<".\n";
}
