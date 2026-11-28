#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <limits>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
int choose(int x){return x*(x-1)/2;}
using V=vector<int>;
long long solved,seen,late;
void check(int H,int U,const V&groups,const V&longs){
 int n=H+U,r=groups[0],k=n-r;
 V sub=groups;
 int area=choose(n);for(int x:groups)area-=choose(x);
 int ordinary=area;
 for(int l:longs)ordinary-=choose(l);
 if(ordinary<0 || (int)longs.size()+ordinary<r*groups[1])return;
 // Primera y segunda eliminación de grupos: pares que sobreviven en cada exterior.
 for(int q=0;q<(int)groups.size()-1;q++){
   int available=0,prev=0;
   for(int j=q;j<(int)groups.size();j++){available+=prev*groups[j];prev+=groups[j];}
   int lhs=q?0:ordinary;
   for(int l:longs)lhs+=choose(max(0,l-q));
   if(lhs>available)return;
 }
 // Primer paso con todas las filas nominales y todas las demandas, sin usar la aritmética del autor.
 V needs(H-2,0),free;
 for(int i=1;i<=H-2;i++)for(int l:longs)needs[i-1]+=max(0,l-i-1);
 set<int> holes;
 for(int s=1;s<groups[1];s++){
    int h=0;for(int j=1;j<(int)groups.size();j++)h+=max(0,groups[j]-s);
    holes.insert(h);
 }
 for(int f=1;f<k;f++)if(!holes.count(f))free.push_back(f);
 free.insert(free.end(),r,k);
 int iter=0;
 while(!needs.empty()){
   while(!needs.empty() && needs.back()==0)needs.pop_back();
   if(needs.empty())break;
   int p=needs.size();
   if((int)free.size()<=p){printf("contraejemplo candidato U=%d H=%d p=%d\n",U,H,p);abort();}
   int floor=free[free.size()-1-p];V labels(p);int q=0;
   for(int i=0;i<p;i++){
      int offer=min(k,floor+p-1-i);
      if(q==i && needs[i]>=offer){labels[i]=offer;q++;}else labels[i]=needs[i];
   }
   for(int i=1;i<p;i++)assert(labels[i-1]>labels[i] || (labels[i]==k && labels[i-1]==k));
   if(q)free.resize(free.size()-q-1);
   for(int j=q;j<p;j++)for(int x=0;x<1+(j==0);x++){
     auto it=lower_bound(free.begin(),free.end(),labels[j]);assert(it!=free.end());free.erase(it);
   }
   for(int j=0;j<q;j++)needs[j]-=labels[j];needs.resize(q);
   iter++;
 }
 solved++;late+=iter>=3;
}
int main(){
 for(int U=1;U<=10;U++){
  int hLimit=max({U+1,U+choose(U),2});
  solved=seen=late=0;
  set<V> tagged;
  // Cada rayo es una pila de puntos exteriores a H, con o sin representante en H.
  auto split=[&](auto&&self,int rest,int hi,V v)->void{
   if(!rest){tagged.insert(v);return;}
   for(int e=min(hi,rest);e>=1;e--)for(int tag:{0,1}){
     // El código e*2+tag ordena simultáneamente ambas clases de bloques.
     int code=e*2+tag;if(!v.empty() && code>v.back())continue;
     v.push_back(code);self(self,rest-e,e,v);v.pop_back();
   }
  };
  split(split,U,U,{});
  for(int H=3;H<=hLimit;H++){
   set<pair<V,int>> shapes;
   for(const V& codes:tagged){
     V v;int used=0,pairs=choose(U);
     for(int z:codes){v.push_back(z/2+z%2);used+=z%2;pairs-=choose(z/2);}
     if(used>H)continue;
     v.insert(v.end(),H-used,1);sort(v.rbegin(),v.rend());shapes.insert({v,pairs});
   }
   for(const auto&[g,budget]:shapes){
    V ls={H};
    auto ext=[&](auto&&self,int maxLength,int cap)->void{
      seen++;check(H,U,g,ls);
      for(int l=3;l<=min({H,maxLength,U+1,(int)g.size()}) && choose(l-1)<=cap;l++){
        ls.push_back(l);self(self,l,cap-choose(l-1));ls.pop_back();
      }
    };
    ext(ext,min(H,U+1),budget);
   }
  }
  printf("U=%d perfiles iniciales=%lld controlados=%lld tercera=%lld\n",U,seen,solved,late);fflush(stdout);
 }
}
