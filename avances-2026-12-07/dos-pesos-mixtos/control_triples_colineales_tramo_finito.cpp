// TRIPLES_COLINEALES_TRAMO_FINITO.md. Control exhaustivo C++17.
// 29 de diciembre de 2026. Codex (OpenAI) para Alan Daitch.
#include <vector>
#include <numeric>
#include <cassert>
#include <algorithm>
#include <cstdlib>
#include <iostream>
using namespace std;
int ceildiv(int x,int y){return x/y+(x%y>0);}
int P(int n){return n*(n-1)/2;}
int mas(int n){return max(n,0);}
using V=vector<int>;
int s,a,b,g,X,n,G,W,S,r;
V T,L,Dels;
// Interpolación para los objetivos (D,y) aún pendientes.
using Ob=vector<pair<int,int>>;
void interpolar(const V& h,int area,Ob& objetivos){
 int ancho=h.size(),alto=h.front(),largo=alto+2,N=largo*(ancho+2);
 V es(N),marca(N),id(N),tapa(N),empleado(N),dobles,desc(1+area),low(1+area),high(1+area);
 auto xy=[&](int x,int y){return (x+1)*largo+y+1;};
 for(int i=0;i<ancho;i++)for(int j=0;j<h[i];j++)es[xy(i,j)]=1;
 auto aplicar=[&](auto patron){
   fill(marca.begin(),marca.end(),0);fill(id.begin(),id.end(),0);fill(tapa.begin(),tapa.end(),0);
   fill(empleado.begin(),empleado.end(),0);fill(desc.begin(),desc.end(),0);dobles.clear();
   int M=0;
   for(int i=ancho-1;i>=0;i--)for(int j=h[i]-1;j>=0;j--){
      int k=xy(i,j);
      bool sombra=marca[k+1]||marca[k+largo];
      bool dos=(j+2<h[i]&&marca[k+2])||marca[k+largo+1]||(i+2<ancho&&marca[k+2*largo]);
      if(patron(i,j)||(!sombra&&!dos)){marca[k]=1;M++;}
      else if(!sombra){
        dobles.push_back(k);id[k]=dobles.size();
      }
   }
   int bonos=0;
   for(int i=0;i<ancho;i++)for(int j=0;j<h[i];j++){
      int k=xy(i,j),num=0,primero=area+1;
      if(empleado[k]||empleado[k-1]||empleado[k-largo])continue;
      for(int y:{k,k-1,k-largo})if(id[y]){num++;primero=min(primero,id[y]);}
      if(num>=2){
        bonos+=num-1;
        desc[primero]+=num-1;
        for(int y:{k,k-1,k-largo})if(id[y])empleado[y]=1;
      }
   }
   int u=0;
   for(int d=0;d<=int(dobles.size());d++){
      if(d){
        int k=dobles[d-1];bonos-=desc[d];
        for(int y:{k,k+1,k+largo})if(es[y]&&!tapa[y]){tapa[y]=1;u++;}
      }
      low[d]=M+int(dobles.size())+2*d-area-bonos;
      high[d]=3*d-u;
      assert(low[d]<=high[d]);
   }
   objetivos.erase(remove_if(objetivos.begin(),objetivos.end(),[&](pair<int,int> t){auto [d,y]=t;return d<=int(dobles.size())&&low[d]<=y&&y<=high[d];}),objetivos.end());
 };
 for(int r=0;r<3&&!objetivos.empty();r++)aplicar([=](int i,int j){return(i+j)%3==r;});
 for(int r=0;r<3&&!objetivos.empty();r++)for(int q=0;q<3&&!objetivos.empty();q++)
    aplicar([=](int i,int j){return (i+r)%3==(j+q)%3&&(i+r)%3>0;});
 for(int r=0;r<3&&!objetivos.empty();r++){
    aplicar([=](int i,int){return i%3==r;});
    aplicar([=](int,int j){return j%3==r;});
 }
 for(int r=0;r<4&&!objetivos.empty();r++)
    aplicar([=](int i,int j){return (i+j)%4==r||(i+j+1)%4==r;});
 for(int k=0;k<=min(ancho,alto)/3&&!objetivos.empty();k++)
    aplicar([&](int i,int j){
      int x=i-i%3+2,y=j-j%3+2;
      if(i/3+j/3<k&&x<ancho&&y<h[x])return i%3==j%3&&i%3>0;
      return (i%2||i+1==ancho||h[i+1]<=j)&&(j%2||j+1==h[i]);
    });
}

long long allct,direct,misc,fail,interp,pares,cambio;
bool suficiente(int F,int Y){
 int U=W+min(s,W), margen=G>=3?3:5;
 return F>=U-2 && ((Y<=0 && F-3*Y>=2*U-7) || F-Y>=2*(U+margen));
}
// ts, ls son las sumas de cuadrados de T y de L más Dels.
// Lc es la suma de las longitudes de L y Dels, denominada C en la nota.
void profile(int ts,int ls,int Lc){
 allct++;
 int q=a+r,H=s*G+(s*(s+1)-ts-q-ls-Lc)/2;
 int Fc=ceildiv(X*(s-1+2*b+2*g)-ts-q-ls-4*Lc+2*a,3);
 int F=max({X*(b+g)+g,Fc,X*(a+b+g)-a*S});
 int Y=Lc-mas(b*X-2*P(n));
 int U=W+min(W,s);
 if(suficiente(F,Y)){direct++;return;}
 int cl=accumulate(L.begin(),L.end(),0);
 int dc=0;
 for(int j:Dels)dc+=j+3-min(a,(j+4)/2);
 int pmax=2+(X-cl-r-dc)/a;
 assert(pmax>=3);
 int cx=max(L.empty()?0:L[0],Dels.empty()?0:Dels[0]);
 if(T[0]>=4){
   int fbest=99999,ybest=-99999;
   for(int z=0;z<=min(a,(T[0]+1)/2);z++){
      int u=T[0]+1-2*z;
      int w=n+b+g-(u+z);
      if(w+pmax-1<6||u>X)continue;
      int fx=u*w-P(w)+(X-u+g)*(u+z);
      int m3=(a-z+b)*mas(u-w+1)+(X-u+g)*mas(z-w+1);
      fbest=min(fbest,fx);ybest=max(ybest,Lc-m3);
   }
   if(fbest==99999)return;
   F=max(F,fbest);Y=min(Y,ybest);
 }
 int fbest=99999,ybest=-99999;
 if(cx>0){
  for(int q=0;q<=2;q++){
    if((q==1&&!g)||(q==2&&!b))continue;
    if(Dels.size()&&cx==Dels[0]&&q!=0)continue;
    int l=cx+4-q;
    for(int z=0;z<=min(a,l/2);z++){
      int u=l-z*2;
      int w=n+b+g+1-(u+z+(q!=0));
      if(w+pmax-1-int(Dels.size()&&cx==Dels[0])<6||u>X)continue;
      int fx=u*w-P(w)+(X-u+g-(q==1))*(u+z+(q!=0)-1);
      int m3=(a-z+b-(q==2))*mas(u+(q==1)-w+1)+(X-u+g-(q==1))*mas(z+(q==2)-w+1);
      fbest=min(fbest,fx);ybest=max(ybest,Lc-m3);
    }
  }
  if(fbest==99999)return;
  F=max(F,fbest);Y=min(Y,ybest);
 }
 if(suficiente(F,Y)){direct++;return;}
 misc++;
 int Dmin=Lc+int(L.size()+Dels.size());
 int Dmax=min((2*H-F+3*Y)/8,(s*(s-1+5*b+2*g)+5*(q+Lc)-ts-ls-6*q+2*a*(n-1+b+g))/12);
 int Rmin=max(1,ceildiv(b*s-Lc,2));
 if(Dmax<Dmin)return;
 int emin=min(W,s),z=(Dels.size()+1)/2;
 V extra;
 for(int i=z;i<int(Dels.size());i++)extra.push_back(Dels[i]);
 extra.insert(extra.end(),T.begin(),T.end());extra.insert(extra.end(),L.begin(),L.end());
 int libres=W-(q+Lc+mas(G)+4*z)+int(G<0&&z>0);
 assert(libres>=0);
 sort(extra.rbegin(),extra.rend());
 V col;
 auto poner=[&](int x){
   if(!x)col.push_back(W-int(col.size()));
   else col.insert(col.end(),x,W-int(col.size())-x);
 };
 for(int t:extra)poner(t);
 for(int i=0;i<libres;i++)poner(0);
 for(int i=z-1;i>=0;i--){poner(Dels[i]);for(int j=0;j<4-int(i==0&&G<0);j++)poner(0);}
 assert(int(col.size())==emin&&accumulate(col.begin(),col.end(),0)==H);
 assert(col[s-5]>=3);
 int N=0;
 for(int i=1;i<emin;i+=2)N+=col[i]/2;
 int Mlow=min(Dmax,(2*H-F+3*min(0,Y))/8);
 int sigma=0;
 for(int i=0;i<emin;i+=2){
   int h=col[i],h2=i+1<emin?col[i+1]:0;
   if(h!=h2)sigma+=2*(h%2+h2%2);
 }
 bool errlow=Mlow>=Dmin&&(Mlow>N||(F<U-2&&sigma>X*g+Lc));
 bool errhigh=false;
 for(int y=1;y<=Y;y++){
    int md=min(Dmax,(2*H-F+3*y)/8);
    if(md<max(Dmin,y+Rmin))continue;
    int cap=0;
    for(int i=1;i<emin;i+=2)cap+=mas(col[i]-3*(i-1<y+2))/2;
    if(md<=cap+y+1)continue;
    if(G>=3){
       int cap2=0;
       for(int i=1;i<emin;i+=2)cap2+=mas(col[i]-3*(i>=emin-y))/2;
       if(md<=cap2+y)continue;
    }
    errhigh=true;break;
 }
 if(!errlow&&!errhigh)return;
 Ob casos;
 for(int d=Dmin;d<=Dmax;d++){
    int yl=max(ceildiv(8*d-2*H+F,3),ceildiv(8*d-2*H+X*g+Lc,4));
    int yh=min(Y,d-Rmin);
    for(int y=yl;y<=yh;y++){
       int f=2*H-8*d+3*y;
       if(y<=0){
         if(d<=N&&(f>=U-2||f+y>=sigma))continue;
       }else{
         int p=0;for(int i=1;i<emin;i+=2)p+=mas(col[i]-3*(i-1<y+2))/2;
         if(d<=p+y+1)continue;
         if(G>=3){p=0;for(int i=1;i<emin;i+=2)p+=mas(col[i]-3*(i>=emin-y))/2;if(d<=p+y)continue;}
       }
       casos.push_back({d,y});
    }
 }
 if(casos.empty())return;
 interp++;pares+=casos.size();
 interpolar(col,H,casos);
 if(casos.empty())return;
 cambio+=casos.size();
 if(z==0){
    for(int j=1;j<=libres&&!casos.empty();j++){
       col.clear();
       for(int x=0;x<j;x++)poner(0);
       for(int x:extra)poner(x);
       for(int x=j;x<libres;x++)poner(0);
       interpolar(col,H,casos);
    }
 }
 if(casos.empty())return;
 fail+=casos.size();
}
// Añade todas las particiones adicionales de L hasta rem, con partes <= tope.
void uno(int ts,int ls,int Lc,int rem,int tope){
 int cap=min(rem,tope);
 int F=max(X*(b+g)+g,ceildiv(X*(s-1+2*b+2*g)-ts-a-r-ls-4*Lc-(cap+4)*rem+2*a,3));
 int Y=Lc+rem-mas(b*X-2*P(n));
 if(suficiente(F,Y))return;
 profile(ts,ls,Lc);
 for(int j=1;j<=min(rem,tope);j++){
   L.push_back(j);uno(ts,ls+j*j,Lc+j,rem-j,j);L.pop_back();
 }
}
// Dels. El coste h mide la contribución demostrada al presupuesto.
void dos(int ts,int ls,int Lc,int h,int tope){
 int cap=min({S-r-h,s-a-r-Lc-max(4,3*int(Dels.size()))});
 if(cap<0)return;
 uno(ts,ls,Lc,cap,s);
 for(int j=1;j<=min(tope,s);j++){
   int cost=j+3-min(a,(j+4)/2);
   if(h+cost>S-r||j+Lc+3*int(Dels.size()+1)>s-a-r)break;
   Dels.push_back(j);dos(ts,ls+j*j,Lc+j,h+cost,j);Dels.pop_back();
 }
}
// T. r es el exceso de su suma sobre a, llamado e en la nota.
void tres(int ts,int rem,int tope,int maxd){
 if(!rem){
   if(maxd<a||a+r+int(T.size())>s)return;
   if(s==8&&!b&&!g&&T[0]==1)return; // Inserción directa desde seis exteriores.
   dos(ts,0,0,0,max(0,T[0]-3));return;
 }
 for(int j=1;j<=min(tope,rem);j++){
   T.push_back(j);tres(ts+j*j,rem-j,j,maxd+(j+1)/2);T.pop_back();
 }
}
int main(){
 for(X=3;X<=6;X++)for(a=2;a<=X;a++){
   n=X+a; s=X+2*a;
   if(n<6)continue;
   for(b=0;b<=41;b++){
     g=41-b; G=2*b+g-1; W=s+G;
     assert(suficiente(X*(b+g)+g,n-4-mas(b*X-2*P(n))));
   }
 }
 cout<<"s perfiles directos especiales interpolacion pares cambios pendientes"<<endl;
 for(s=8;s<=42;s++){
  allct=direct=misc=interp=pares=cambio=fail=0;
  for(a=2;3*a<=s;a++){
   X=s-2*a;n=X+a;if(n<6)continue;
   for(b=0;b<=40;b++)for(g=0;b+g<=40;g++){
     S=s-3*a;G=2*b+g-1;W=s+G;
     int F=max(X*(b+g)+g,ceildiv(X*(s-1+2*b+2*g)-(X+a)*S,3));
     int Y=n-4-mas(b*X-2*P(n));
     if(suficiente(F,Y))continue;
     for(r=0;r<=S;r++)tres(0,a+r,a+r,0);
   }
  }
  cout<<s<<" "<<allct<<" "<<direct<<" "<<misc<<" "<<interp<<" "<<pares<<" "<<cambio<<" "<<fail<<endl;
  assert(fail==0);
 }
}
