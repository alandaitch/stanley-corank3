// Cinco rectas de tamaño >=3. Enumeración independiente por demanda de pares.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
int bin(int x){return x<2?0:x*(x-1)/2;}
long long valid[27]={},passed[27]={},extra[27]={};
int sum(const V& v){return accumulate(v.begin(),v.end(),0);}
bool alloc(const V& raw,const V& longlines,int &steps){
 V rows(raw),need;int k=rows.back(),h=longlines[0]-2;
 for(int j=1;j<=h;j++){int cnt=0;for(auto z:longlines)cnt+=max(0,z-j-1);need.push_back(cnt);}
 while(!need.empty()){
  steps++;int p=need.size();if((int)rows.size()<=p)return false;
  int f=rows[rows.size()-1-p];V in;int q=0;
  for(int a:need){int lim=min(k,f+p-q-1);if(a<lim)break;in.push_back(a-lim);q++;}
  if(q)rows.resize(rows.size()-1-q);
  for(int j=q;j<p;j++)for(int m=0;m<1+(j==0);m++){
   auto it=lower_bound(rows.begin(),rows.end(),need[j]);if(it==rows.end())return false;rows.erase(it);
  }
  while(!in.empty()&&in.back()==0)in.pop_back();need.swap(in);
 }
 return true;
}
void patterns(const V& g,int W,const V& rows,int B,V& h,int bound,int slots){
 if(!slots){
  int H=h[0],cs=sum(h)-W;if(cs<0||cs>10)return;
  int e=5+B;for(int l:h)e-=bin(l);if(e<max(g[0]*g[1],W-H+1)||e<5)return;
  // Sólo se usa la desigualdad de pares después de eliminar la recta más larga.
  int I=e+sum(h)-10; // Σ(|L|−1), incluidas ordinarias.
  int cap=accumulate(g.begin(),g.begin()+H,0);
  if(I<H*(W-H)+2*H-1-cap)return;
  valid[W]++;int steps=0;
  if(!alloc(rows,h,steps)){cerr<<"FALLO "<<W<<"\n";exit(1);}
  passed[W]++;extra[W]+=(steps>=3);return;
 }
 for(int z=3;z<=bound;z++){
  int rem=W+10-sum(h)-z;
  if(rem<3*(slots-1)||sum(h)+z*slots<W)continue;
  h.push_back(z);patterns(g,W,rows,B,h,z,slots-1);h.pop_back();
 }
}
void partition(int W,int left,int last,V& g){
 if(left){for(int i=1;i<=min(left,last);i++){g.push_back(i);partition(W,left-i,i,g);g.pop_back();}return;}
 if(g.size()<3)return;
 int k=W-g[0],B=bin(W);for(int v:g)B-=bin(v);
 V holes,rows;
 for(int j=1;j<g[1];j++){int z=0;for(int i=1;i<(int)g.size();i++)z+=max(0,g[i]-j);holes.push_back(z);}
 for(int v=1;v<k;v++)if(find(holes.begin(),holes.end(),v)==holes.end())rows.push_back(v);
 rows.insert(rows.end(),g[0],k);V h;patterns(g,W,rows,B,h,g.size(),5);
}
int main(){
 for(int W=1;W<=26;W++){V g;partition(W,W,5,g);}
 cout<<"perfiles "<<accumulate(valid,valid+27,0LL)<<" certificados "<<accumulate(passed,passed+27,0LL)<<" tres_o_mas_rondas "<<accumulate(extra,extra+27,0LL)<<"\n";
}
