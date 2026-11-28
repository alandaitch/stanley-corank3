// Relajación geométrica con tres puntos dobles. Conserva sólo parámetros escalares.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
using namespace std;
using I=long long;
I C(I a){return a<2?0:a*(a-1)/2;}
I ceilpos(I n,I k){return n>0?(n+k-1)/k:0;}
int waste(int J,int K,int k,int e){
 int V=K+k-6,best=k/2;
 for(int m=3;m<=min(J+2,12);m++){
  int val=k;
  for(int j=1;j<=m-2;j++){
   I count=min<I>(e, C(V)/C(j+2))+3+3*V/j;
   count=min(count,(K*(I)k+C(k)+3*(V+1))/C(j+2));
   int h=0;while(h+1+(j+1)*C(h+1)<=count)h++;
   val+=(m-j-1)*(1+h);
  }
  best=min(best,val/m);
 }
 return best;
}
int main(int argc,char** argv){
 for(int J=1;J<=47;J++){
  I cases=0,scenarios=0;int maxv=0,mink=100000,minv=100000;
  for(int k=J+1;k<32*(J+2)*(J+2);k++){
   int top=k/2+C(J);int U=max(0,k-6);
   if(U*(I)(U-1-3*(J-1))>top*(I)(J+2)*(J+1))continue;
   for(int K=J+2;K<=top+6;K++){
    int V=K+k-6, lower=top+1;
    for(int a=0;a<=3;a++)for(int b=0;b<=3;b++)
    for(int h=0;h<=min({1,a,b});h++){
     if(a+b-h>3||k-(3-a)<=4)continue;
     for(int s=0;s<=1-h;s++){
      int un=K-2*a-s,v=J+2-2*b-s,off=k-6+2*a,blocked=3-a-b+h;
      if(min(un,v)<0||un+v+s>V)continue;
      int must=max<I>({0,un*(I)v-blocked*min(un,v)+(a==0)+(b==0),
             ceilpos(off*(K-3-a),J+1)+(a==0),K-3-a+(a==0),
             (K-2*a)*ceilpos(off-(3-a)*(J-1),J+1)+(a==0),
             ceilpos(off*(I)(off-1-3*(J-1)),(J+1)*(J+2))});
      lower=min(lower,must);
     }
    }
    if(lower>top)continue;
    int limit=waste(J,K,k,top)+C(J);
    if(lower>limit)continue;
    for(int e=lower;e<=limit;e++)if(e<=waste(J,K,k,e)+C(J)){
       cases++;maxv=max(maxv,V);minv=min(minv,V);mink=min(mink,k);
       if(cases==1||e==lower)scenarios++;
       if(argc>1)cout<<"s "<<J<<" "<<k<<" "<<K<<" "<<e<<endl;
    }
   }
  }
  cout<<"J "<<J<<" cuádruplas "<<cases<<" unidades entre "<<minv<<" y "<<maxv<<endl;
 }
}
