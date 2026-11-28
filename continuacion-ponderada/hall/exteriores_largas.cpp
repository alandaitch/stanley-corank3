// Seis exteriores largas. Enumeración por exceso fijado antes de elegir las cinco menores.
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
int pares(int p){return p<2?0:p*(p-1)/2;}
int delta=6;
long long filtrados=0,visitas=0,cuentas=0;
void completar(const V&g,int W,const V&rows,int area,int K,int c,V& L,int n,int maximo,int falta){
 if(!n){
  if(falta)return;
  visitas++;
  int e=delta+area;for(int z:L)e-=pares(z);
  if(e<delta||e<max(g[0]*g[1],W-K+1))return;
  // Bajo cualquier supresión q de rayos quedan las sombras transversales de las seis líneas.
  for(int q=0;q<(int)g.size();q++){
   int m=0,fuera=0;
   for(int i=q;i<(int)g.size();i++){m+=g[i];fuera+=pares(g[i]);}
   int deuda=0;for(int h:L)deuda+=pares(h-q);
   if(deuda>pares(m)-fuera)return;
   int s=max(K-q,0);int tmp=0;
   for(int i=q;i<(int)g.size();i++)tmp+=pares(g[i]-(i<q+s));
   int dd=0;for(int i=1;i<delta;i++)dd+=pares(L[i]-q-1);
   if(dd>pares(m-s)-tmp)return;
  }
  filtrados++;int rounds=0;
  if(!alloc(rows,L,rounds)){
    cerr<<"FALLO "<<W<<" "<<K<<" "<<c<<endl;exit(1);
  }
  cuentas+=rounds>=3;return;
 }
 for(int j=max(3,(falta+n-1)/n);j<=min(maximo,falta-3*(n-1));j++){
  L.push_back(j);completar(g,W,rows,area,K,c,L,n-1,j,falta-j);L.pop_back();
 }
}
void partition(int W,int left,int last,V& g){
 if(left){for(int i=1;i<=min(left,last);i++){g.push_back(i);partition(W,left-i,i,g);g.pop_back();}return;}
 if(g.size()<3)return;
 int k=W-g[0],A=pares(W);
 for(int z:g)A-=pares(z);
 V holes,rows;
 for(int j=1;j<g[1];j++){int v=0;for(int i=1;i<(int)g.size();i++)v+=max(0,g[i]-j);holes.push_back(v);}
 for(int j=1;j<k;j++)if(find(holes.begin(),holes.end(),j)==holes.end())rows.push_back(j);
 rows.insert(rows.end(),g[0],k);
 for(int K=3;K<=(int)g.size();K++){
  int U=W-K;
  for(int c=0;c<=pares(delta);c++){
   int nu=W+c-2*delta-k+max(0,2-g[0]);
   if(nu<=0||nu<=min(k,U-g[1])||nu<=K-U-1)continue;
   V L={K};completar(g,W,rows,A,K,c,L,delta-1,min(K,U+1),W+c-K);
  }
 }
}
int main(int argc,char**argv){
 if(argc>1)delta=atoi(argv[1]);
 for(int w=3;w<=2*pares(delta)+pares(delta-1);w++){V g;partition(w,w,delta,g);}
 cout<<"Inventarios tras dos rondas "<<visitas<<" pasan cotas "<<filtrados<<" fallos cero; rondas adicionales "<<cuentas<<endl;
}
