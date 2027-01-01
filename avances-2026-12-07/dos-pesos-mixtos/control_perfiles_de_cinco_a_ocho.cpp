// Tramo finito de Perfiles de cinco a ocho unitarios.
// C++17. El control en Python verifica las excepciones que se imprimen.
#include <cstdlib>
#include <vector>
#include <cstdio>
#include <algorithm>
#include <cassert>
using namespace std;
int u,d,W,C;
long long total,pendientes;
vector<int> seg;
vector<vector<int>> opciones[40];
// Rectas con dos o más unitarios, agrupadas por la suma de partes enteras.
void unitarias(int resto,int tope,vector<int>p,int r){
 if(resto==0){
  if(int(p.size())>=u)opciones[r].push_back(p);
  return;
 }
 for(int i=2;i<=tope&&i*(i-1)/2<=resto;i++){
  p.push_back(i);unitarias(resto-i*(i-1)/2,min(i,u+1-i),p,r+i/2);p.pop_back();
 }
}
// Menor cota de g entre las listas del mismo índice.
int limite(int r,int l,int G){
 int g=100000;
 for(auto &lista:opciones[r]){
  int s=0;
  bool valido=true;
  bool usado[90]={};
  for(int i:lista){
   int p=0;
   while(p<(int)seg.size()&&(seg[p]%2!=i%2||seg[p]>W-(12-u+i)||usado[p]))p++;
   if(p>=(int)seg.size()||seg[p]<i-4){
     if(i>4){valido=false;break;}
     if(i==3)s--;
   }else {s+=i/2*seg[p];usado[p]=true;}
  }
  if(valido){
    int x=G-3*r-s;
    g=min(g,x);
  }
 }
 return max(l,g);
}
int lugares(int T){
 int k=0;
 for(int j=6;j<=T-2;j+=6)k+=max(0,(max(W-T,T-j-1)-2)/6);
 return k;
}
// Orden de Ajustes y tres colores en el complemento de cuatro ideales.
bool exacto(int l,int E,int t,int D,int F,int q){
 int B=seg[0],T=W-B;
 int p=max(0,(D-q+2)/3),m=D-3*p;
 if(p>2)return false;
 if(p==1&&T<11&&(T<8||B<8))return false;
 if(p==2&&T<17)return false;
 vector<int> par,impar,lista,ord;
 for(auto j=seg.rbegin();j!=seg.rend();j++)if(*j%2)impar.push_back(*j);else par.push_back(*j);
 if(B%2)lista=par;
 if(W%2){
   int e=(t+l-1)/2;
   vector<int> vec(l,0);vec.insert(vec.end(),impar.begin(),impar.end());
   for(int k=0;k<=e;k++){
    ord.push_back(vec[e+k]);if(k<e)ord.push_back(vec[k]);
   }
 }else{
   int z=min(t,l);
   for(int i=0;i<l-z;i++)ord.push_back(0);
   for(int i=0;i<t-z;i++)ord.push_back(impar[i]);
   for(int i=t-z;i<t;i++){ord.push_back(0);ord.push_back(impar[i]);}
 }
 lista.insert(lista.end(),ord.begin(),ord.end());
 if(!(B%2))lista.insert(lista.end(),par.begin(),par.end());
 int H[90]={},x=0;
 for(int a:lista){
  if(a==0){H[x]=W-x;x++;}
  else {int y=W-x-a;for(int j=0;j<a;j++)H[x++]=y;}
 }
 assert(x==W&&lista.back()==B);
 int qq=0;
 for(int i=0;i<W;i+=2){
   qq+=H[i+1]/2;
 }
 assert(qq==q);
 for(int tipo=0;tipo<4;tipo++){
  int take[90]={},a=0;
  if(p){
    for(int i=0;i<3*p+1;i++){
     int y=i<3*p-1?4:i<3*p?3:2;
     assert(H[2*i+1]>=2*y);
     take[i]=y;a+=y;
    }
  }
  assert(a<=m&&m<=q);
  while(a<m){
    int id=-1,val=100000;
    for(int i=0;i<T/2;i++)if(take[i]<H[2*i+1]/2&&(i==0||take[i]<take[i-1])){
      int v=tipo==0?i+take[i]:tipo==1?i:tipo==2?take[i]:-max(i,take[i]);
      if(v<val){id=i;val=v;}
    }
    assert(id>=0);take[id]++;a++;
  }
  for(int c=0;c<3;c++){
   int cost=0,n=0;
   for(int i=0;i<T;i++)
    for(int j=2*take[i/2];j<H[i];j++){
     n++;
     int v=(i+2*j+c)%3;
     if(!v||(v==2&&H[i+1]<=j)||(v==1&&j+1>=H[i]))cost++;
    }
   assert(n==E-4*m);
   if(3*cost-n<=F)return true;
  }
 }
 return false;
}
// Triángulos de lados doce y diez o un rectángulo de tres colores.
bool piezas(int q,int L,int sigma,int F,int g,int t,int l,int D,int T){
 int dif=D-q;
 int R=(F-g-sigma);
 if(W%2&&dif>0&&R>=0&&R%4==0&&t>l+1){
  int k=R/4,a=(t+l-1)/2;
  int unos=count(seg.begin(),seg.end(),1);
  int ancho=min(a-l,unos-(a-l)-1);
  for(int i=0;i<=3;i++)for(int j=0;j+i<=3;j++){
   int lado=6*i+5*j, b=4*i+4*j-dif;
   if(k>=i+2*j&&b>=0&&q>=15*i+10*j+b&&ancho>=lado&&k-i-2*j<=a-l-lado)return true;
  }
 }
 if(dif>=0||R>=0)return false;
 int f0=(2*L+3*sigma)/4;
 for(int x:{6,8})
  for(int y:{8,12,14,20})if(x%6==y%6){
   int z=x*y/4;
   int inc=y==20?5:y==14?3:1;
   int b=-dif-3*inc;
   if(b<0||g<8*inc||F<f0+2*b||q<b+z+(x+y)/2)continue;
   if((T>=x+2&&W-T>=y+2)||T>=x+y+1)return true;
  }
 return false;
}
void contar(int l,int E,int t,int O){
 if(seg.empty())return;
 total++;
 int B=seg.front(),T=W-B;
 int L=0;
 if(W%2==0)L=O+(3*l-t)/2;
 else{
  int e=(t+l-1)/2, v=min(e,l),r=e-v;
  for(int i=seg.size()-1;r>0;i--)if(seg[i]%2){v+=seg[i];r--;}
  L=W-l-O+2*v+e+l-4*min(e,l);
 }
 int q=(E-L)/4, sigma=abs(t-l-W%2);
 assert(4*q+L==E);
 int Gn=l+u*d-(O+3*t)/2+C;
 int f0=(2*L+3*sigma)/4;
 assert(4*f0==2*L+3*sigma);
 for(int r=u;r<=C;r++){
  if(opciones[r].empty())continue;
  int J=t-l+2*r-u;
  if((2*E-J)%4)continue;
  // Cota rápida sobre la suma ponderada M.
  // Hasta a repeticiones simples o una doble y a-3 simples.
  int a=(C-r)/4;
  assert(a<=5);
  int sum=0,simples=0;
  for(int j=0;j<min(r,(int)seg.size());j++)sum+=seg[j];
  for(int j=0;j<min(a,(int)seg.size());j++)simples+=seg[j];
  if(a>=3){
   int doble=2*B;
   for(int j=1;j<=a-3&&j<(int)seg.size();j++)doble+=seg[j];
   simples=max(simples,doble);
  }
  sum+=simples;
  int g0=max(l,Gn-3*r-sum);
  int F=g0+J;
  if(J>=sigma && F+3*g0>=2*L-7)continue;
  if(F>=W+T-2 && F+3*g0>=2*L-7)continue;
  g0=limite(r,l,Gn);
  for(int g=g0;g<=l+u*d+u*(u-1)/6;g++){
   int h=2*E-J-4*g;
   if(h<=0)break;
   if(h%8)continue;
   int f=g+J,D=h/8;
   if(D<=q && f>=W+T-2)break;
   if(D<=q&&J>=sigma)break;
   if(D>q && f>=W+T-2 && ( (D<=q+3 &&(T>=11||(T>=8&&B>=8)))||(D<=q+6&&T>=17)))continue;
   if(D>q){
    int p=(D-q+2)/3,b=q+3*p-D;
    if(p<=lugares(T)&&q>=b+16*p&&f>=f0+2*b)continue;
   }
   if(piezas(q,L,sigma,f,g,t,l,D,T)||exacto(l,E,t,D,f,q))continue;
   pendientes++;
   printf("H %d %d %d %d %d",u,d,r,g,l);
   for(int c:seg)printf(" %d",c);
   puts("");
  }
 }
}
void rec(int s,int maxx,int E,int t,int O){
 contar(s,E,t,O);
 for(int x=1;x<=min(s,maxx);x++){
  if(x>W-(12-u+x%2))continue;
  seg.push_back(x);
  rec(s-x,x,E-x*(x+1)/2,t+x%2,O+(x%2)*x);
  seg.pop_back();
 }
}
int main(){
 for(u=5;u<=8;u++){
   C=u*(u-1)/2;
   for(auto &v:opciones)v.clear();
   unitarias(C,u-1,{},0);
   for(d=3;d<=31;d++){
    W=u+2*d-4;
    total=pendientes=0;
    rec(W,W-6,W*(W+1)/2,0,0);
    printf("C %d %d %lld %lld\n",u,d,total,pendientes);
   }
 }
}
