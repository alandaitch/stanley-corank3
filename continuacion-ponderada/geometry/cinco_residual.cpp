#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <functional>
#include <numeric>
#include <vector>
using namespace std;
int C(int n){return n*(n-1)/2;}
int P(int n){return max(0,n);}
long long hist=0,chains=0;
void check(int J,int k,int K,const vector<int>& exterior,const vector<int>& ray){
 vector<int> need(J,0),rows;
 for(int i=1;i<=J;i++){
   int v=-P(K-i-1)-(int(ray.size())-1)*P(4-i);
   for(int j=0;j<(int)exterior.size();j++)v+=exterior[j]*P(j-i-1);
   for(int x:ray)v+=P(x+4-i);
   assert(v>=0);need[i-1]=v;
 }
 for(int i=1;i<k;i++)rows.push_back(i);rows.insert(rows.end(),K,k);
 while(!need.empty()){
   while(!need.empty() && !need.back())need.pop_back();if(need.empty())break;
   int p=need.size();assert((int)rows.size()>p);int minrow=rows[rows.size()-p-1];
   vector<int> vals=need;int q=0;
   for(int j=0;j<p;j++){int off=min(k,minrow+p-j-1);if(j==q && vals[j]>=off){vals[j]=off;q++;}}
   for(int j=1;j<p;j++)assert(vals[j-1]>vals[j] || vals[j-1]==k && vals[j]==k);
   if(q)rows.resize(rows.size()-1-q);
   for(int j=q;j<p;j++)for(int rep=0;rep<1+(j==0);rep++){
     auto it=lower_bound(rows.begin(),rows.end(),vals[j]);assert(it!=rows.end());rows.erase(it);
   }
   need.resize(q);for(int i=0;i<q;i++)need[i]-=vals[i];
 }
 chains++;
}
int main(){int J,e,k,K,A,B,g,H,s,t,x;
 while(scanf("%d%d%d%d%d%d%d%d%d%d%d",&J,&e,&k,&K,&A,&B,&g,&H,&s,&t,&x)==11){
 int W=k+K-5;int Q=max(A,H);int hh=H==K&&K>J+2?J+2:H;
 vector<int> gs={A,B,g},ext(H+1,0);ext[H]=1;
 function<void(int,int)> ray=[&](int rem,int maxray){
    int left=s-gs.size();if(rem<left||rem>left*maxray)return;
    if(left){for(int r=1;r<=maxray;r++){gs.push_back(r);ray(rem-r,r);gs.pop_back();}return;}
    if(find(gs.begin(),gs.end(),x)==gs.end())return;
    int area=C(W)-C(H),wt=W-Q-1+P(Q-g+1)-P(H-g+1),wx=W-Q-1+P(Q-x+1)-P(H-x+1),X=-A-x+P(Q-x+1)-P(H-x+1),req=k+P(K-t-1)+(s-1)*P(4-t)-P(H-t-1);
    for(int r:gs){area-=C(r);wt-=P(r-g+1);wx-=P(r-x+1);X+=(r>=x?r:0)-P(r-x+1);req-=P(r+4-t);}
    wx=min(wx,X);
    int I=max(A*B+A*(W-A),(H-1)*(W-H)+e+s-1)-H;
    function<void(int,int,int,int,int,int,int)> line=[&](int j,int n,int a,int mass,int b,int d,int need){
      if(n<0||a<n||a>n*C(j)||mass>j*n||min(b,d)<0||need>n*P(j-t-1))return;
      if(j==2){if(a!=n||need>0)return;
        ext[2]+=n;hist++;check(J,k,K,ext,gs);
        printf("  caso %lld, rayos",hist);for(int r:gs)printf(" %d",r);
        printf(", exteriores");for(int v=2;v<=H;v++)if(ext[v])printf(" %dx%d",v,ext[v]);puts("");
        ext[2]-=n;return;}
      int orig=ext[j];for(int f=0;f<=n && f*C(j)<=a;f++){
        ext[j]=orig+f;line(j-1,n-f,a-f*C(j),mass-f*j,b-f*P(j-g+1),d-f*P(j-x+1),need-f*P(j-t-1));
      }ext[j]=orig;
    };
    line(hh,e-1,area,I,wt,wx,req);
 };
 ray(W-A-B-g,g);
 printf("J=%d e=%d k=%d s=%d revisados acumulados=%lld\n",J,e,k,s,hist);fflush(stdout);
 }
 printf("histogramas=%lld cadenas construidas=%lld\n",hist,chains);
}
