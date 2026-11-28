// Busca fallas del tablero de rayos para rectas exteriores con hasta siete puntos.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
int choose2(int x){return x<2?0:x*(x-1)/2;}
struct Search{
 int W,H,K,b,want,smin,r,s,m,e,B;
 V g,tab;
 array<int,10> ext{};
 long long boards=0,scenarios=0,lateral=0,conic=0,run=0;
 bool compatible(){
   int incidence=e;
   for(int i=3;i<=H;i++)incidence+=(i-2)*ext[i];
   int gs=accumulate(g.begin(),g.begin()+H,0);
   return incidence>=H*(W-H)+2*H-1-gs;
 }
 bool easy(){
   int total=0;for(int i=3;i<=H;i++)total+=ext[i]*(i-2);
   if(total<=W-r-1){++conic;return true;}
   int x=1;
   for(int j=1;j<(int)g.size()&&g[j]>=3&&x<=W-max(r,H);j++){
     int lo=g[j]-1,need=-max(0,max(r,H)-lo);
     for(int v:g)need+=max(0,v-lo);
     for(int l=3;l<=H;l++)need+=ext[l]*max(0,l-lo);
     if(need<x)return false;
     x+=g[j];
   }
   ++lateral;return true;
 }
 bool d2(){
   V rows=tab,need;
   for(int i=1;i<=H-2;i++){int z=0;for(int l=i+2;l<=H;l++)z+=ext[l]*(l-i-1);need.push_back(z);}
   while(need.size()){
     while(need.size()&&need.back()==0)need.pop_back();
     int p=need.size();if(!p)break;
     if((int)rows.size()<=p)return false;
     int floor=rows[rows.size()-p-1]+p;int q=0;
     for(;q<p;q++){
        int step=min(W-r,floor-q-1);if(need[q]<step)break;need[q]-=step;
     }
     if(q)rows.resize(rows.size()-q-1);
     for(int i=q;i<p;i++)for(int t=0;t<1+(i==0);t++){
       auto it=lower_bound(rows.begin(),rows.end(),need[i]);if(it==rows.end())return false;rows.erase(it);
     }
     need.resize(q);
   }
   return true;
 }
 void profile(int l,int remain,int available){
   if(l==H){
     if(remain||available<1)return;ext[H]=available;
     if(!compatible())return;++scenarios;
     if(easy())return;
     ++run;
     if(!d2()){
       cout<<"FALLO VIRTUAL W="<<W<<" g=";for(auto v:g)cout<<v<<",";cout<<" exteriores ";
       for(int j=2;j<=H;j++)cout<<ext[j]<<",";cout<<endl;exit(1);
     }
     return;
   }
   int delta=choose2(H)-choose2(l),after=choose2(H)-choose2(l+1);
   int start= max(0,(remain-(available-1)*after+(delta-after)-1)/(delta-after));
   for(int z=start;z<=min(available-1,remain/delta);z++){
     ext[l]=z;profile(l+1,remain-z*delta,available-z);
   }
 }
 void make(){
   if((int)g.size()<H)return;
   int k=W-r;B=choose2(W);for(int v:g)B-=choose2(v);
   int upper=k/2+choose2(H-2)+(H-2)*(s-1)-1;
   int lower=max({(B+choose2(H)-1)/choose2(H),r*s,W-H+1,(r-1)*(H-1)+1});
   if(lower>upper)return;
   boards++;
   V hole(k+1,0);for(int j=1;j<s;j++){int q=0;for(int i=1;i<(int)g.size();i++)q+=max(0,g[i]-j);hole[q]=1;}
   tab.clear();for(int a=1;a<k;a++)if(!hole[a])tab.push_back(a);tab.insert(tab.end(),r,k);
   for(e=lower;e<=upper;e++)profile(2,choose2(H)*e-B,e);
 }
 void append(int left,int bound){
   if(!left){make();return;}
   for(int a=1;a<=min(left,bound);a++){g.push_back(a);append(left-a,a);g.pop_back();}
 }
 void scan(){
   for(r=1;r<=W-H+1;r++)for(s=2;s<=min(r,W-r-H+2);s++){
      long long k=W-r,up=k/2+choose2(H-2)+(H-2)*(s-1)-1;
      auto den=H*(H-1);
      int lo=max({W-H+1,r*s,(r-1)*(H-1)+1,int((k*(W+r-s)+den-1)/den)});
      if(lo>up)continue;
      g={r,s};append(W-r-s,s);
   }
 }
};
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):7;int a=argc>2?atoi(argv[2]):2;int b=argc>3?atoi(argv[3]):3*H*(H-1)-1;
 for(int W=a;W<=b;W++){Search q{};q.W=W;q.H=H;q.scan();
  cout<<"W "<<W<<" tableros "<<q.boards<<" perfiles "<<q.scenarios<<" lateral "<<q.lateral<<" conos "<<q.conic<<" D "<<q.run<<endl;}
}
