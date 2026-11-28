// Verificación autónoma por capacidades de lápices y pares entre rectas.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;using I=long long;
I pares(I n){return n<2?0:n*(n-1)/2;}
I techo(I n,I d){return n<=0?0:(n-1)/d+1;}
I parejas_lapiz(int puntos,int entradas,int largo){
    if(entradas>puntos||largo<1)return -1000000000;
    if(largo==1)return 0;
    int n=max<I>(entradas,techo(puntos,largo));
    int masa=puntos-n,bloques=masa/(largo-1),resto=masa%(largo-1);
    return bloques*pares(largo)+pares(resto+1);
}
I minimo_rectas(int J,int K,int k){
 int V=K+k-6;I best=1000000000;
 // Las tres clases etiquetadas pueden estar en la primera, segunda o ambas rectas.
 for(int A=0;A<8;A++)for(int B=0;B<8;B++){
  int a=__builtin_popcount((unsigned)A),b=__builtin_popcount((unsigned)B),common=__builtin_popcount((unsigned)(A&B));
  if(common>1||k-3+a<=4)continue;int D=3-__builtin_popcount((unsigned)(A|B)),U=k-6+2*a;
  for(int shared=0;shared+common<=1;shared++){
   int x=K-2*a-shared,y=J+2-2*b-shared;if(x<0||y<0||x+y+shared>V)continue;
   I bound=(a==0)+(b==0)+I(x)*y-D*min(x,y);
   bound=max(bound, I(!a)+techo(I(U)*(K-3-a),J+1));
   bound=max(bound, I(!a)+K-3-a);
   bound=max(bound, (K-2*a)*techo(U-(3-a)*(J-1),J+1)+(!a));
   bound=max(bound, techo(I(U)*(U-1-3*(J-1)),I(J+1)*(J+2)));
   best=min(best,bound);
  }
 }
 return best;
}
int presupuesto(int J,int K,int k,int e){
 int V=k+K-6;int bound=k/2;
 for(int m=3;m<=min(12,J+2);m++){
  I total=k;
  for(int j=1;j<m-1;j++){
   I count=min<I>(e,pares(V)/pares(j+2))+3+3*V/j;
   count=min(count,(I(K)*k+pares(k)+3*(V+1))/pares(j+2));
   int lo=0,hi=1;auto ok=[&](int x){return x+(j+1)*pares(x)<=count;};
   while(ok(hi))hi*=2;
   while(hi-lo>1){int mid=(lo+hi)/2;if(ok(mid))lo=mid;else hi=mid;}
   total+=I(m-1-j)*(lo+1);
  }
  bound=min<I>(bound,total/m);
 }
 return bound+pares(J);
}
bool permitido(int J,int k,int K,int e){
 if(!e)return true;int V=k+K-6;
 for(int H=2;H<=min(K,V);H++){
  int cap=min(H,J+2);
  // Se maximiza el número de incidencias por búsqueda entera.
  int L=0,R=H+cap*(e-1)+1;while(R-L>1){int z=(L+R)/2;
   if(I(z)*(z-V)<=I(V)*e*(e-1))L=z;else R=z;
  }
  if(L<H+e-1+max(0,H-3)*(V-H)||L<H+2*(e-1))continue;
  int unidades=L-H-2*(e-1);I ab=pares(H)+e-1;
  if(cap>2){int a=unidades/(cap-2),b=unidades%(cap-2);ab+=a*(pares(cap)-1)+pares(b+2)-1;}
  I blocked=3*parejas_lapiz(V,H,K-2);
  if(K>J+2){
   I top=-1000000000;
   for(int a=0;a<=3;a++){
    int on=K-2*a;if(on<0||on>V||(!a&&H!=K)||(a&&H>J+2))continue;
    I small=parejas_lapiz(V-on,H-1,J);
    if(a&&small<0)continue;
    top=max(top,I(3-a)*parejas_lapiz(V,H,J)+(a?a*small+pares(on):0));
   }
   blocked=min(blocked,top);
  }
  if(ab+blocked>=pares(V))return true;
 }return false;
}
int main(int argc,char**argv){
 bool todo=argc>1;long long tested=0;
 for(int J=1;J<48;J++){
  int n=0,maxV=-1;
  for(int k=J+1;k<32*(J+2)*(J+2);k++){
   int cap=k/2+pares(J),out=max(0,k-6);
   if(I(out)*(out-1-3*(J-1))>I(cap)*(J+1)*(J+2))continue;
   for(int K=J+2;K<=cap+6;K++){
    int V=K+k-6;if(!todo&&J<17&&V<240)continue;
    int lower=minimo_rectas(J,K,k);if(lower>cap)continue;
    int ceiling=presupuesto(J,K,k,cap);
    for(int e=lower;e<=ceiling;e++){
     if(e>presupuesto(J,K,k,e))continue;
     tested++;
     if(permitido(J,k,K,e)){n++;maxV=max(maxV,V);assert(J<=16&&V<=239);}
    }
   }
  }cout<<J<<" registros "<<n<<" máximo V "<<maxV<<'\n';
 }cout<<"Cuádruplas evaluadas por lápices e incidencias "<<tested<<'\n';
}
