// Cada máscara codifica los dobles sobre una de las dos rectas elegidas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using I=long long;
I pares(I x){return x*(x-1)/2;}
I ceilpos(I x,I d){return x<=0?0:1+(x-1)/d;}
struct Datos{int a,s,y,z; bool puraB;};
I necesarias(I J,I k,I K,const Datos& t){
    I X=K-2*t.a-t.s, U=k-8+2*t.a;
    I prima=t.a==0;
    return max({0LL, X*t.y-t.z*min<I>(X,t.y)+prima+t.puraB,
      prima+ceilpos(U*(K-t.a-4),J+1),prima+K-t.a-4,
      prima+(K-2*t.a)*ceilpos(U-(4-t.a)*(J-1),J+1),
      ceilpos(U*(U-1-4*(J-1)),(J+2)*(J+1))});
}
I max_rondas(I J,I K,I k,I e){
    I V=K+k-8, ans=k/2, acc=0, parcial=0;
    for(int j=1;j<=min<I>(J,10);j++){
        I q=pares(j+2);
        I D=min(I(K*k+pares(k)+4*(V+2))/q, min(e,pares(V)/q)+6+4*V/j);
        I h=(j-1+(I)sqrt((long double)(j-1)*(j-1)+8*(j+1)*D))/(2*(j+1));
        while(h+(j+1)*pares(h)>D)h--;
        while(h+1+(j+1)*pares(h+1)<=D)h++;
        parcial+=h+1; acc+=parcial;
        ans=min(ans,(k+acc)/(j+2));
    }
    return ans;
}
int pop(int x){return __builtin_popcount((unsigned)x);}
int main(){
  I total=0;
  for(int J=1;J<64;J++){
    set<array<int,5>> configs;
    for(int A=0;A<16;A++)for(int B=0;B<16;B++)
     for(int s=0;s<=1;s++)if(pop(A&B)+s<=1){
       int y=J+2-2*pop(B)-s;
       if(y>=0)configs.insert({pop(A),s,y,4-pop(A|B),B==0});
     }
    vector<Datos> p;for(auto arr:configs)p.push_back({arr[0],arr[1],arr[2],arr[3],bool(arr[4])});
    int contar=0,mx=-1;
    for(int k=J+1;k<40*(J+2)*(J+2);k++){
      I c=pares(J)+2,cap=c+k/2,z=max(0,k-8);
      if(z*(z-1-4*(J-1))>cap*(J+1)*(J+2))continue;
      vector<int> lower(cap+9,cap+1);
      for(auto t:p){
        int U=k-8+2*t.a;
        if(U<=0||k-4+t.a<=4||t.y>U)continue;
        int inicio=max(J+2,2*t.a+t.s),limite=cap+8;
        // La cota por cruces se vuelve monótona al alcanzar X>=y o z<=y.
        // Si z>y, el tramo inicial X<=y sólo puede mejorar respecto al cero.
        if(U>0)limite=min<I>(limite,(J+1)*cap/U+4+t.a);
        if(t.y)limite=min<I>(limite,cap/t.y+2*t.a+t.s+t.z);
        for(int K=inicio;K<=limite;K++)lower[K]=min<I>(lower[K],necesarias(J,k,K,t));
      }
      for(int K=J+2;K<(int)lower.size();K++){
        if(lower[K]>cap)continue;
        int upper=c+max_rondas(J,K,k,cap);
        for(int e=lower[K];e<=upper;e++)if(e<=c+max_rondas(J,K,k,e)){
            contar++;mx=max(mx,k+K-8);
        }
      }
    }
    cout<<"J "<<J<<" registros "<<contar<<" Vmax "<<mx<<endl;
    assert(J<=25||!contar); assert(mx<=643);total+=contar;
  }
  cout<<"total "<<total<<endl;
}
