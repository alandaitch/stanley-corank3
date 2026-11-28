// Auditor independiente. Primero busca fallos formales; luego verifica si violan alguna cota necesaria.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
int pairs(int n){return n<2?0:n*(n-1)/2;}
int crossings(const V& parts){int sum=0,answer=0;for(int a:parts){answer+=sum*a;sum+=a;}return answer;}
struct Suite{
 int n,limit,raw=0;long long count=0,discard=0,exceptions=0;
 V groups,stack,profile;
 bool compatible()const{
  int L=profile.size()-1;while(L>2&&!profile[L])--L;
  const int num=accumulate(profile.begin()+2,profile.end(),0);
  if(num<n-L+1 || num<groups[0]*groups[1])return false;
  for(int q=0;q<(int)groups.size();q++){
   V tail(groups.begin()+q,groups.end());int bound=crossings(tail);
   int needed=0;
   for(int i=q+2;i<=L;i++)needed+=pairs(i-q)*profile[i];
   if(needed>bound)return false;
   // Queda una parte de la transversal máxima en al menos L-q rayos distintos.
   for(int i=0;i<min((int)tail.size(),max(0,L-q));i++)--tail[i];
   needed=0;for(int i=q+3;i<=L;i++)needed+=pairs(i-q-1)*(profile[i]-(i==L));
   if(needed>crossings(tail))return false;
  }
  return true;
 }
 bool succeeds()const{
  int maxlen=profile.size()-1;
  while(maxlen>2&&!profile[maxlen])maxlen--;
  if(maxlen<=2)return true;
  V left(maxlen-2);
  for(int i=0;i<(int)left.size();i++)for(int j=i+3;j<=maxlen;j++)left[i]+=(j-i-2)*profile[j];
  V rows=stack;
  while(!left.empty()){
   while(!left.empty()&&left.back()==0)left.pop_back();
   int p=left.size();if(!p)return true;
   if((int)rows.size()<=p)return false;
   int floor=rows[rows.size()-p-1],cut=0;
   V chain=left;
   for(;cut<p;cut++){
    int available=min(stack.back(),floor+p-cut-1);
    if(left[cut]<available)break;
    chain[cut]=available;
   }
   for(int i=1;i<p;i++)if(chain[i-1]<=chain[i]&&!(chain[i-1]==chain[i]&&chain[i]==stack.back()))return false;
   if(cut)rows.resize(rows.size()-cut-1);
   for(int i=cut;i<p;i++)for(int copy=0;copy<1+(i==0);copy++){
    auto at=lower_bound(rows.begin(),rows.end(),left[i]);if(at==rows.end())return false;
    rows.erase(at);
   }
   left.resize(cut);for(int i=0;i<cut;i++)left[i]-=chain[i];
  }
  return true;
 }
 void profiles(int next,int remain){
  profile[2]=remain;++count;
  if(!succeeds()){if(compatible())++exceptions;else ++discard;}
  for(int j=next;j<(int)profile.size()&&pairs(j)<=remain;j++){
   profile[j]++;profiles(j,remain-pairs(j));profile[j]--;
  }
 }
 void part(int total,int bound){
  if(total){
   for(int h=1;h<=min(total,bound);h++){groups.push_back(h);part(total-h,h);groups.pop_back();}
   return;
  }
  if(groups.size()<2)return;
  int k=n-groups.front();V missing(k+1,0);
  for(int u=1;u<groups[1];u++){
   int c=0;for(int j=1;j<(int)groups.size();j++)c+=max(0,groups[j]-u);
   missing[c]=1;
  }
  stack.clear();for(int x=1;x<k;x++)if(!missing[x])stack.push_back(x);
  stack.insert(stack.end(),groups[0],k);profile.assign(groups.size()+1,0);
  profiles(3,crossings(groups));
 }
};
int main(int argc,char**argv){
 int max=argc>1?atoi(argv[1]):19;
 for(int n=2;n<=max;n++){
  Suite x{};x.n=n;x.part(n,n);
  cout<<"W="<<n<<" perfiles="<<x.count<<" fallos imposibles="<<x.discard<<" fallos compatibles="<<x.exceptions<<endl;
  if(x.exceptions)return 1;
 }
}
