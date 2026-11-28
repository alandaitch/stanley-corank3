#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <vector>
#include <numeric>
#include <map>
#include <functional>
using namespace std;
int C(int n){return n*(n-1)/2;}
int main(){
 long long num=0,ray=0;
 for(int J=1;J<=11;J++)for(int e=0;e<=2*J*J+10;e++){
  if(J>=3 && e<(J-2)*(J-2))continue;
  for(int k=J+1;k<=e-J;k++){
   int T=min(k/2,(k+1+(int)sqrt(e))/3),def=T+C(J)-e;
   if(def<=0)continue;
   int zmax=0;while(zmax<J && C(zmax+1)<def)zmax++;int req=J-zmax;
   for(int K=J+2;K<=e-k+2;K++){
    int W=k+K-4;
    for(int A=3;A<=K-4;A++)for(int B=3;B<=A && A*B<=e;B++)
    for(int g=3;g<=B;g++){
     if(A+4>J+2 && B+4>J+2)continue;
     if(A*B+A*(W-A)-W*g>=(e-W-1)*(g-1))continue;
     const int na=W-A-B-g;
     if(na<0)continue;
     vector<int> gs={A,B,g};
     function<void(int,int)> parts=[&](int rem,int maxval){
      if(rem){
       for(int a=min(rem,maxval);a>=1;a--){gs.push_back(a);parts(rem-a,a);gs.pop_back();}
       return;
      }
      const int s=gs.size();
      for(int H=2;H<=min(K,s);H++){
       if(max(H,A+4)!=K || e<(A-1)*(H-1)+1)continue;
       if(H>J+2 && A+4>J+2)continue;
       if(K==J+2 && H<J+2 && B+4<J+2)continue;
       if(K>J+2 && max({A+4==K?B+4:A+4,H==K?J+2:H})<J+2)continue;
       ray++;
       const int pairs=C(W)-accumulate(gs.begin(),gs.end(),0,[](int t,int g){return t+C(g);});
       int minInc=A*(W-A)+A*B;
       // Máximos de Hilbert y primer nivel regular son cotas lineales sobre las exteriores.
       int hi= W-max(A,H)-1+max(0,max(A,H)-g+1);
       int low = k+max(0,K-req-1)+(s-1)*max(0,3-req);
       for(int G:gs){hi-=max(0,G-g+1);low-=max(0,G+3-req);}
       // Combinaciones de tipos exteriores; primero probamos todos los filtros sobre sus recursos.
       // Cada rayo corta cualquier exterior en hasta un punto.
       int h2=H==K&&K>J+2?J+2:H;
       vector<int> cnt(H+1,0);cnt[H]=1;
       function<void(int,int,int,int,int,int)> rec=[&](int l,int nl,int area,int vol,int floor,int inc){
        if(nl<0 || area<nl || area>nl*C(l) || vol<0 || floor>nl*max(0,l-req-1) || inc>nl*l)return;
        if(l==2){
         if(area!=nl || floor>0 || inc>2*nl)return;

         // Los dos primeros pesos dan exactamente K y J+2.
         vector<int> all;
         for(int x:gs)all.push_back(x+4);
         for(int L=3;L<=H;L++)for(int j=0;j<cnt[L];j++)all.push_back(L);
         sort(all.rbegin(),all.rend());if(all[0]!=K || all[1]!=J+2)return;
         // Verifica directamente la asignación D″ con sus filas nominales.
         vector<int> needs;
         for(int i=1;i<=J;i++){
           int v=-(s-1)*max(0,3-i);
           for(int rr=1;rr<(int)all.size();rr++)v+=max(0,all[rr]-i-1);
           needs.push_back(v);
         }
         vector<int> rest;for(int x=1;x<k;x++)rest.push_back(x);
         rest.insert(rest.end(),K,k);
         while(!needs.empty()){
           while(!needs.empty() && !needs.back())needs.pop_back();
           if(needs.empty())break;
           const int count=needs.size();
           assert((int)rest.size()>count);
           int last=rest[rest.size()-1-count];vector<int> heights;
           for(int i=1;i<=count;i++)heights.push_back(min(k,last+count-i));
           int q=0;while(q<count && needs[q]>=heights[q])q++;
           vector<int> chain=needs;
           for(int i=0;i<q;i++)chain[i]=heights[i];
           for(int i=1;i<count;i++)assert(chain[i-1]>chain[i] || (chain[i]==k && chain[i-1]==k));
           if(q)rest.resize(rest.size()-q-1);
           for(int i=q;i<count;i++)for(int j=0;j<1+(i==0);j++){
             auto it=lower_bound(rest.begin(),rest.end(),needs[i]);assert(it!=rest.end());rest.erase(it);
           }
           needs.resize(q);for(int i=0;i<q;i++)needs[i]-=heights[i];
         }
         if(++num<=20){printf("perfil J=%d e=%d k=%d K=%d H=%d grupos",J,e,k,K,H);
          for(int x:gs){printf(" %d",x);} printf("; rectas");
          for(int L=3;L<=H;L++){if(cnt[L])printf(" %dx%d",L,cnt[L]);} puts("");}
         return;
        }
        int m0=cnt[l];
        for(int f=0;f<=nl && f*C(l)<=area;f++){
         cnt[l]=m0+f;
         rec(l-1,nl-f,area-f*C(l),vol-f*max(0,l-g+1),floor-f*max(0,l-req-1),inc-f*l);
        }
        cnt[l]=m0;
       };
       rec(h2,e-1,pairs-C(H),hi-max(0,H-g+1),low-max(0,H-req-1),minInc-H);
      }
     };
     parts(na,g);
    }
   }
  }
 }
 printf("rayos %lld perfiles completos verificados %lld\n",ray,num);
}
