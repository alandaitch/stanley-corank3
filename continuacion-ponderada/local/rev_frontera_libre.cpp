// Reconstruye las particiones del piso inferior hacia atrás por programas de subconjuntos.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Group=array<int,5>;
const array<pair<int,int>,5> mass{{{1,0},{0,1},{2,0},{0,2},{1,1}}};
vector<Group> profiles(int k,int m){
  vector<Group> v;
  for(int p=0;p<=k/2;p++)for(int q=0;q<=m/2;q++)for(int t=0;t<=min(k-2*p,m-2*q);t++)
    v.push_back({k-2*p-t,m-2*q-t,p,q,t});
  return v;
}
vector<int> upper(Group row,int B,int C){
  int room=2-row[4];vector<int> parts;
  bool doubled=false;
  if(room==2&&row[3]){row[3]--;doubled=true;room=0;}
  while(row[1]&&room){parts.push_back(C);row[1]--;room--;}
  if(room&&row[3]){row[3]--;doubled=true;}
  if(doubled)parts.push_back(2*C);
  for(int i:{4,2,0,1,3})parts.insert(parts.end(),row[i],B*mass[i].first+C*mass[i].second);
  partial_sum(parts.begin(),parts.end(),parts.begin());if(!parts.empty())parts.pop_back();return parts;
}
bool can(const Group& total,const vector<int>& top,int B,int C,int k,int m){
   array<int,5> steps;int count=1;
   for(int t=0;t<5;t++){steps[t]=count;count*=total[t]+1;}
   vector<char> good(count);good[0]=true;
   for(int s=1;s<count;s++){
      int nb=0,nc=0;Group added;
      for(int t=0;t<5;t++){
         added[t]=s/steps[t]%(1+total[t]);
         nb+=added[t]*mass[t].first;nc+=added[t]*mass[t].second;
      }
      // El estado es el SUFIJO ya elegido. El nuevo corte vale la suma de su complemento.
      int x=(k-nb)*B+(m-nc)*C;
      for(int t=0;t<5;t++)if(added[t]&&good[s-steps[t]]){
         auto [u,v]=mass[t];int y=x+u*B+v*C;
         if(k>=12&&v&&nb-u<4)continue;
         if(m>=12&&u&&nc-v<4)continue;
         bool skips=false;
         for(int z:top)if(x<z&&z+B<y){skips=true;break;}
         if(!skips){good[s]=true;break;}
      }
   }
   return good.back();
}
int main(){
 vector<pair<int,int>> vals;
 for(int q=1;q<=14;q++)for(int p=q;p<=14;p++)if(gcd(p,q)==1)vals.emplace_back(p,q);
 sort(vals.begin(),vals.end(),[](auto x,auto y){return x.first*y.second<y.first*x.second;});
 auto reps=vals;for(unsigned j=1;j<vals.size();j++)reps.emplace_back(vals[j-1].first+vals[j].first,vals[j-1].second+vals[j].second);
 reps.emplace_back(51,1);long long pairs=0;
 for(auto [B,C]:reps)for(int k=1;k<=13;k++)for(int m=0;m<=13;m++)if(min(k-1,m)<=2){
   auto lo=profiles(k,m),hi=profiles(k-1,m);
   for(const auto& h:hi){auto c=upper(h,B,C);for(const auto& l:lo){assert(can(l,c,B,C,k,m));pairs++;}}
 }
 cout<<"Pares exactos "<<pairs<<", cámaras y fronteras "<<reps.size()<<endl;
}
