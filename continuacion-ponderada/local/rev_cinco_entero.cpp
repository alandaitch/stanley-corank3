// Auditoría por particiones enteras de rayos y programación recursiva por longitudes exteriores.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
int c2(int x){return x<2?0:x*(x-1)/2;}
int positive_part(int x){return max(x,0);}
int mindeg(int n,int s){if(!s)return 0;return s*c2(n/s)+(n%s)*(n/s);}
int J,E,k,K,W,r,s,t,H,nr,b,Ev;
long long macros=0,shapes=0,hists=0;
vector<int> rays,ls;
int cap(int a,int b,int c){
 int N[]={0,a,b,c};int T=k/2;for(int m=3;m<=5;++m){
  int col=k;for(int x=1;x<m-1;x++){int p=0;while(p+1+(x+1)*c2(p+1)<=N[x])p++;col+=(m-x-1)*(p+1);}
  T=min(T,col/m);
 }return min(T,(k+1+(int)sqrt(a))/3);
}
int U,Imin,wallMin,H2;
bool wall(){
 int HH=max(r,H),start=1;
 for(int j=1;j<(int)rays.size()&&rays[j]>=3&&start<=W-HH;j++){
  int v=rays[j]-1;
  int n=-positive_part(HH-v);for(int x:rays)n+=positive_part(x-v);for(int x:ls)n+=positive_part(x-v);
  if(n<start)return false;
  start+=rays[j];
 }return true;
}
void verify(){
 if(wall())return;
 for(int j=1;j<=3;j++){
  int x=W,z=0;for(int i=0;i<j;i++)x-=rays[i];
  for(int i=j;i<(int)rays.size();i++)z+=c2(rays[i]);
  for(int l:ls)z+=c2(l-j);
  if(z>c2(x))return;
 }
 vector<int> masses=ls;for(int x:rays)masses.push_back(5+x);sort(masses.rbegin(),masses.rend());
 if(masses[0]!=K||masses[1]!=J+2)return;
 vector<int> need;
 for(int j=1;j<=J;j++){
  int v=-(nr-1)*positive_part(4-j);for(int i=1;i<(int)masses.size();i++)v+=positive_part(masses[i]-j-1);assert(v>=0);need.push_back(v);
 }
 if(need[b-1]<k)return;
 vector<int> rows;for(int j=1;j<k;j++)rows.push_back(j);rows.insert(rows.end(),K,k);
 while(!need.empty()){
  if(!need.back()){need.pop_back();continue;}int h=need.size();assert((int)rows.size()>h);
  int base=rows[rows.size()-h-1];vector<int> ch;int q=0;
  for(int j=0;j<h;j++){int off=min(k,base+h-j-1);if(q==j&&need[j]>=off){q++;ch.push_back(off);need[j]-=off;}else ch.push_back(need[j]);}
  for(int j=1;j<h;j++)assert(ch[j-1]>ch[j]||(ch[j-1]==k&&ch[j]==k));
  if(q)rows.resize(rows.size()-q-1);
  for(int j=q;j<h;j++)for(int d=0;d<1+(j==0);d++){auto it=lower_bound(rows.begin(),rows.end(),ch[j]);assert(it!=rows.end());rows.erase(it);}
  need.resize(q);
 }
 hists++;
}
void hist(int l,int n,int pairs,int inc,int budget,int req){
 if(n==0){if(!pairs&&inc<=0&&req<=0)verify();return;}
 if(l<2||pairs<n||pairs>n*c2(l)||max(2*n,inc)>l*n||req>n*positive_part(l-b-1)||budget<0)return;
 if(mindeg(max(n*2,inc),n)>pairs||inc-n*(t-1)>budget)return;
 if(2*pairs>2*n*c2(t-1)+(l+t-2)*budget)return;
 if(l==2){if(pairs==n&&inc<=2*n&&req<=0){ls.insert(ls.end(),n,2);verify();ls.resize(ls.size()-n);}return;}
 for(int a=0;a<=n&&a*c2(l)<=pairs;a++){
  hist(l-1,n-a,pairs-a*c2(l),inc-a*l,budget-a*positive_part(l-t+1),req-a*positive_part(l-b-1));ls.push_back(l);
 }
 int last=min(n,pairs/c2(l));ls.resize(ls.size()-last-1);
}
void one(){
 int pair=c2(W),limit=W-max(r,H)-1+positive_part(max(r,H)-t+1);
 int threshold=k+positive_part(K-b-1)+(nr-1)*positive_part(4-b);
 for(int x:rays){pair-=c2(x);limit-=positive_part(x-t+1);threshold-=positive_part(x+4-b);}
 if(2*(pair-c2(H))>2*Ev*c2(t-1)+(H2+t-2)*(limit-positive_part(H-t+1)))return;
 if(mindeg(Imin,E)>pair)return;
 shapes++;ls={H};hist(H2,Ev,pair-c2(H),Imin-H,limit-positive_part(H-t+1),threshold-positive_part(H-b-1));
}
void tail(int remain,int num,int hi){
 if(!num){if(!remain)one();return;}
 if(remain<num||remain>num*hi)return;
 for(int v=min(hi,remain-num+1);v>=(remain+num-1)/num;v--){rays.push_back(v);tail(remain-v,num-1,v);rays.pop_back();}
}
void macro(int hfirst,int hhigh,int A,int B,int C){
 r=A;s=B;t=C;int rem=W-r-s-t,core=r*s+r*(W-r);
 if(rem<0||core-W*t>=(E-W-1)*(t-1))return;
 for(H=hfirst;H<=hhigh;H++){
  if(max(H,r+5)!=K||min(H,r+5)>J+2||max({min(H,r+5),s+5,(H==K?H:0)})<J+2)continue;
  H2=(H==K?min(J+2,H):H);Ev=E-1;
  for(nr=max(H,3+(rem+t-1)/t);nr<=3+rem;nr++){
   Imin=max(core,(H-1)*(W-H)+E+nr-1);
   if(Imin>H*E||Imin-W*t>=(E-W-1)*(t-1))continue;
   int n=nr-3;if(!n&&rem)continue;
   int Amax=c2(W)-c2(r)-c2(s)-c2(t)-mindeg(rem,n);
   if(mindeg(Imin,E)>Amax)continue;
   int high=(n?(rem-n)/(t-1):0),rest=(n?(rem-n)%(t-1):0);
   int Amin=c2(W)-c2(r)-c2(s)-c2(t)-high*c2(t)-c2(1+rest);
   int maxQ=max(H,r),budget=W-maxQ-1+positive_part(maxQ-t+1)-(r+s-2*t+3)-positive_part(rem-n*(t-1))-positive_part(H-t+1);
   if(budget<0||Imin-H>Ev*(t-1)+budget||2*(Amin-c2(H))>2*Ev*c2(t-1)+(H2+t-2)*budget)continue;
   if(Amin>Ev*c2(H2)+c2(H))continue;
   int D[4];for(int j=1;j<=3;j++){
    D[j]=min(E,1+(Amax-c2(H)-Ev)/(c2(j+2)-1));
    if(j+3>t)D[j]=min(D[j],1+budget/(j+3-t));
   }
   int gap=cap(D[1],D[2],D[3])+c2(J)-E;if(gap<=0)continue;
   b=1;while(b<=J&&c2(J-b)>=gap)b++;assert(b<=J);
   int req=k+positive_part(K-b-1)+(nr-1)*positive_part(4-b)-positive_part(r+4-b)-positive_part(s+4-b)-positive_part(t+4-b)-positive_part(H-b-1);
   req-=high*positive_part(t+4-b)+(n-high)*positive_part(5-b);
   if(rest)req-=positive_part(5+rest-b)-positive_part(5-b);
   if(req>Ev*positive_part(H2-b-1)||(b+2>=t&&req>budget))continue;
   macros++;rays={r,s,t};tail(rem,n,t);
  }
 }
}
int main(){
 for(J=1;J<=19;J++){
  for(E=max(9,positive_part(J-3)*positive_part(J-3));E<2*c2(J)+4;E++)for(k=J+1;k<=E-J+1;k++){
   if(cap(E,E,E)+c2(J)<=E)continue;
   for(K=J+2;K<=E-k+3;K++){
    W=k+K-5;for(int A=3;A<=K-5;A++)for(int B=3;B<=min({A,E/A,J-3});B++)for(int C=3;C<=B;C++)
     macro(max(8,K==A+5?0:K),min({K,W-11,(E-1)/(A-1)+1}),A,B,C);
   }
  }cout<<"J="<<J<<" parámetros "<<macros<<" rayos "<<shapes<<" histogramas con cadenas "<<hists<<endl;
 }}
