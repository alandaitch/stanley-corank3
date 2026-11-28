#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <functional>
#include <map>
#include <set>
#include <vector>
using namespace std;
int C(int n){return n*(n-1)/2;}
int p(int v){return max(0,v);}
int budget(int k,int D1,int D2,int D3){
 int T=k/2;
 for(int m=3;m<=5;m++){
  int sum=k;
  for(int j=1;j<=m-2;j++){
   int dd=j==1?D1:j==2?D2:D3;
   int h=0;while(h+1+(j+1)*C(h+1)<=dd)h++;
   sum+=(m-j-1)*(1+h);
  }
  T=min(T,sum/m);
 }
 return min(T,(k+1+(int)sqrt(D1))/3);
}
int maxP(int n,int g,int s){if(!s)return 0;if(g==1)return 0;n-=s;return (n/(g-1))*C(g)+C(1+n%(g-1));}
int minP(int n,int s){if(!s)return 0;return s*C(n/s)+(n%s)*(n/s);}
int main(int argc,char** argv){long long all=0;
 for(int J=1;J<=19;J++){
 long long count=0;
 for(int e=max(9,p(J-3)*p(J-3));e<2*C(J)+4;e++)for(int k=J+1;k<=e-J+1;k++){
  if(budget(k,e,e,e)+C(J)<=e)continue;
  for(int K=J+2;K<=e-k+3;K++){
   int W=K+k-5;
   for(int A=3;A<=K-5;A++)for(int B=3;B<=min({A,e/A,J-3});B++)for(int g=3;g<=B;g++){
    int pivI=A*B+A*(W-A);
    if(pivI-W*g>=(e-W-1)*(g-1))continue;
    int R=W-A-B-g;if(R<0)continue;
    for(int H=max(8,K==A+5?0:K);H<=min({K,W-11,(e-1)/(A-1)+1});H++){
    if(max(H,A+5)!=K || min(H,A+5)>J+2)continue;
    if(K==J+2 && H<J+2 && B+5<J+2)continue;
    if(K>J+2 && A+5==K && max(B+5,H)<J+2)continue;
    int wall=W-max(A,H)-1+p(max(A,H)-g+1)-(A+B-2*g+3);
    int h2=H==K && K>J+2?J+2:H;
    for(int s=max(H,3+(R+g-1)/g);s<=3+R;s++){
     int rem=s-3;
     int I=max(pivI, (H-1)*(W-H)+e+s-1);
     if(I-W*g>=(e-W-1)*(g-1))continue;
     int minArea=C(W)-C(A)-C(B)-C(g)-maxP(R,g,rem),maxArea=C(W)-C(A)-C(B)-C(g)-minP(R,rem);
     if(I>e*H || minP(I,e)>maxArea)continue;
     // Las cargas de pared de las demás clases incluyen todos los rayos adicionales de tamaño g.
     int extra=p(R-rem*(g-1));
     int wall2=wall-extra-p(H-g+1);
     int ev=e-1;
     if(wall2<0 || 2*(minArea-C(H))>2*ev*C(g-1)+(h2+g-2)*wall2)continue;
     int I2=max(I-H,2*ev);
     if(I2>ev*(g-1)+wall2)continue;
     int D[6];for(int j=1;j<=3;j++){
      D[j]=min(e,1+(maxArea-C(H)-ev)/(C(j+2)-1));
      if(j+2>=g)D[j]=min(D[j],1+wall2/(j+3-g));
     }
     int T=budget(k,D[1],D[2],D[3]);if(T+C(J)<=e)continue;
     int z=0;while(C(z+1)<T+C(J)-e)z++;int req=J-z;
     // Requiere R_req >= k. Maximizamos la suma de bisagras de rayos fijando s.
     int low=k+p(K-req-1)+(s-1)*p(4-req)-p(A+4-req)-p(B+4-req)-p(g+4-req);
     if(rem){int q=(R-rem)/(g-1),tail=(R-rem)%(g-1);
      low-=q*p(g+4-req)+(rem-q)*p(5-req);
      if(tail)low-=p(5+tail-req)-p(5-req);
     }
     low-=p(H-req-1);
     if(low>ev*p(h2-req-1))continue;
     if(req+1>=g-1 && low>wall2)continue;
     if(minArea>ev*C(h2)+C(H))continue;
     count++; if(argc>1)printf("s %d %d %d %d %d %d %d %d %d %d\n",J,e,k,K,A,B,g,H,s,req);
    }
   }}
  }
 }
 printf("J %d residuales %lld\n",J,count);fflush(stdout);all+=count;
 }
 printf("Total %lld\n",all);
}
