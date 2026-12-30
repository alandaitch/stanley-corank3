// Cinco a ocho impares. Compilar con C++17 y aserciones activas.
#include <fstream>
#include <sstream>
#include <string>
#include <algorithm>
#include <vector>
#include <cassert>
#include <cstdio>
#include <set>
using namespace std;
// u cuenta puntos de peso impar y d cuenta los de peso al menos dos.
int u,d,W,C;
long long total,pendientes;
vector<int> seg;
vector<vector<int>> opciones[40];
// Rectas con dos o más puntos impares, agrupadas por la suma de partes enteras.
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
 return g;
}

int perdidos(int y,int k,int B,int r){
 int v=9999;
 if(y<=k*(B/3)){
  int m=y/(2*k), z=y%(2*k);
  v=3*m*(k/2)+3*((z+3-2*(k%2))/4);
  if(z&&B<6*(m+1))v=9999;
  if(z&&z<=k)v=min(v,3*m*(k/2)+2*((z+1-k%2)/2));
 }
 if(r<=0)return v;
 int S=y+2;
 for(int h=1;3*h<=S;h++){
  int w=(S+h-1)/h;
  if(3*h+w-1<=k || (3*h<=k&&w<=B) || (3*h<=B&&w<=k))
   v=min(v,(w+1)/2*((3*h+1)/2)-1);
 }
 return v;
}

#include <array>
#include <bitset>
using mask=bitset<256>;
mask logradas[600],pend[600];
int hh[52],S[52][52],TT[52][52],Amin,Amax;
int intentos,ordena[52][52],consumido[52][52],ahorro[1500];
int X2[1500],Y2[1500];
// Interpolación por sucesoras de Tableros.
void cubre(int h,int ord){
 int M=0,n=0;
 ++intentos;
 for(int x=W-1;x>=0;x--)for(int y=hh[x]-1;y>=0;y--){
   if(!S[x][y]&&!S[x+1][y]&&!S[x][y+1]){
     if(!(S[x+2][y]||S[x+1][y+1]||S[x][y+2]))S[x][y]=1;
     else {X2[n]=x;Y2[n]=y;n++;}
   }
   M+=S[x][y];
 }
 if(n<Amin)return;
 int U=0;
 int valor=0;
 if(ord){
   for(int x=0;x<=W;x++)fill(ordena[x],ordena[x]+W+1,-1);
   for(int j=0;j<n;j++){
     ordena[X2[j]][Y2[j]]=j;
     ahorro[j]=0;
   }
   for(int x=0;x<W;x++)for(int y=0;y<hh[x];y++){
    int a[3]={ordena[x][y],x?ordena[x-1][y]:-1,y?ordena[x][y-1]:-1};
    int m=0,jj=n;
    for(int j:a)if(j>=0&&consumido[X2[j]][Y2[j]]!=intentos){m++;jj=min(jj,j);}
    if(m<2||(a[0]>=0&&jj!=a[0]))continue;
    for(int j:a)if(j>=0)consumido[X2[j]][Y2[j]]=intentos;
    ahorro[jj]=m-1;valor+=m-1;
   }
 }

 for(int k=0;k<n;k++){
   int x=X2[k],y=Y2[k],D=k+1;
   for(int i=0;i<3;i++){
    int a=x+(i==1),b=y+(i==2);
    if(b<hh[a]&&TT[a][b]!=intentos){TT[a][b]=intentos;U++;}
   }
   if(ord)valor-=ahorro[k];
   if(D<Amin||D>Amax)continue;
   int hi=min(255,3*D-U+90),lo=max(0,M+n-h+2*D+90-valor);
   if(lo<=hi)logradas[D]|=(~mask{}<<lo)&(~mask{}>>(255-hi));
 }
}
bool listo(){
 for(int d=Amin;d<=Amax;d++)if((pend[d]&~logradas[d]).any())return false;
 return true;
}
void formas(int h,int l,int t,int ref=0){
 int B=seg[0];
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
 for(int ii=0;ii<(ref?16:3);ii++){
  if(ii==1){lista=seg;lista.insert(lista.end(),l,0);}
  if(ii==2){reverse(lista.begin(),lista.end());}
  if(ii>=3){
    reverse(lista.begin(),lista.end());
    for(int j=0;j<(int)lista.size();j++)swap(lista[j],lista[(ii*13+j*29+ii*j)%lista.size()]);
  }
  int X=0;fill(hh,hh+52,0);for(auto &z:S)fill(z,z+52,0);
  for(int a:lista){
   if(a==0){hh[X]=W-X;X++;}
   else {int y=W-X-a;for(int j=0;j<a;j++)hh[X++]=y;}
  }
  for(int k=0;k<(ref?21:4);k++){
   if(listo())return;
   for(int x=0;x<W;x++)for(int y=0;y<W;y++){
    int a=(x+k/3)%3,b=(y+k%3)%3;
    bool flag=k<3?(x+y)%3==k:k==3?x%3!=0&&y%3==x%3:k<7?x%3==k%3:k<10?y%3==k%3:k<19?(a==b&&a!=0):k==19?(x+y)%4==1:(x+y)%4==0;
    S[x][y]=y<hh[x]&&flag;
   }
   cubre(h,ref);
  }
  for(int r=W/3;r>=0;r--){
   if(listo())return;
   for(int x=0;x<W;x++)for(int y=0;y<W;y++){
     int a=x/3*3,b=y/3*3;
     bool g=a+b<3*r&&hh[a+2]>b+2;
     S[x][y]=y<hh[x]&&(g?(x%3!=0&&y%3==x%3):
         ((x%2||hh[x+1]<=y)&&(y%2||hh[x]==y+1)));
   }
   cubre(h,ref);
  }
 }
}

struct Cuota{
 int a,b,c,d,e,f,y;
};
int delta;

mask result[600];
// Etiquetado de los cortes con cantidades originales 1, 2 y 3.
void alta(int pos,int code,Cuota a,int u0,int d0,int t0,int um,int dm,int tm,int mm){

 if(pos==int(seg.size())){
  if(a.e||a.f)return;

  for(int p=0;p<=min(a.a,a.c/2);p++)for(int r=0;3*r+p<=a.a;r++){
   int y=a.y-r-a.c+2*p;
   if(y< -80||y>90)continue; // No está entre los pares de la primera fase.
   for(int s=0;6*s+3*r+p<=a.a;s++){
    int D=int(seg.size())-delta-1+a.b+a.d+p+s;
    if(D>=Amin&&D<=Amax&&pend[D][y+90])result[D].set(y+90);
   }
  }
  return;
 }
 int cut=seg[pos];
 for(int t=0;t<=tm&&t*3<=cut+4;t++){
  if(t*(t-1)/2>a.f)continue;
  for(int b=0;b<=dm&&2*b+3*t<=cut+4;b++){
   int i=cut+4-2*b-3*t,m=i+b+t,id=t*50+b;
   if(i>um||m<2||m>mm||id<code||i+t>=u||b+t>=d||i+b>=u0+d0)continue;
   Cuota v={a.a-i*(i-1)/2,a.b-b*(b-1)/2,a.c-i*b,a.d-i*t,a.e-b*t,a.f-t*(t-1)/2,a.y-t*(m-2)};
   if(min({v.a,v.b,v.c,v.d,v.e,v.f})<0)continue;
   alta(pos+1,pos+1<int(seg.size())&&cut==seg[pos+1]?id:0,v,u0,d0,t0,min(um,u0-i+1),min(dm,d0-b+1),min(tm,t0-t+1),min(mm,u0+d0+t0-m+1));
  }
 }
}
void fin(int l){
 delta=l;
 for(int t=1;t<=min(u-1,d-1);t++){
    int m=u+d-t;
    if(m<11)continue;
    int a=u-t,b=d-t;
    alta(0,0,{a*(a-1)/2,b*(b-1)/2,a*b,a*t,b*t,t*(t-1)/2,t*(m-2)-l},a,b,t,a,b,t,m-6);
 }
}

int par(int x){return x*(x-1)/2;}
// Empaquetado de las piezas triangulares.
bool alcanza(int N,int C,int g,int q,int b,int a){
 if(a<0||N<0||q<0||C<0)return false;
 if(b<=0&&-b<=q&&a<=C-b*2)return true;
 if(a<=0||b>9)return false;
 for(auto r:vector<array<int,3>>{{4,1,3},{5,2,4},{6,1,4},{5,3,5},{5,4,6}}){
   if(alcanza(N-2*r[0],C-r[0],g,q-par(r[0]),b-r[2],a-r[1]))return true;
 }
 return false;
}
bool tris(int,int l,int t,int J,int q,int D,int g){
 if(W%2==0||t<=l+1)return false;
 int k=count(seg.begin(),seg.end(),1);
 int N=2*k-t-l;
 int h=J-(t-l-1);
 if(h%4)return false;
 return alcanza(N-1,(t-l-1)/2,g,q,D-q,h/4);
}

set<vector<int>> resto;
long long nlistas, sincriterio, sinmarca;

void anotar(int D,int y){
 vector<int> h;
 for(int k=0;k<W;k++){
   int x=(k+1)*(k+2)/2;
   for(int a:seg){int j=k+1-W+a;if(j>0)x-=j*(j+1)/2;}
   h.push_back(x);
 }
 int H=h.back();
 h.push_back(H-D);h.push_back(H-3*D+y);
 resto.insert(h);
}
set<vector<int>> malas;
int lugares(int T){
 int k=0;
 for(int j=6;j<=T-2;j+=6)k+=max(0,(max(W-T,T-j-1)-2)/6);
 return k;
}
long long previos;
// t local cuenta los cortes impares, O suma sus tamaños.
void contar(int l,int E,int t,int O){
 if(seg.empty())return;
 total++;
 int B=seg.front(),T=W-B;
 int L=0;Amin=500;Amax=0;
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
  int J=t-l+2*r-u; // J local es A=F-g.
  if((2*E-J)%4)continue;

  int g0=limite(r,l,Gn);
  for(int g=g0;g<l;g++){
   int h=2*E-J-4*g;
   if(h<=0)break;
   if(h%8)continue;
   int f=g+J,D=h/8;
   if(f<1)continue;
   if(g>=0&&D<=q&&(J>=sigma||f>=W+T-2))continue;
   int p=max((-g+7)/8,(D-q+2)/3),b=q+3*p-D;
   if(p>0&&p<=lugares(T)&&D>=18*p&&f>=f0+2*b)continue;
   if(tris(L,l,t,J,q,D,g))continue;
   if(g<0&&D+g>=1&&q-D-g>=perdidos(-g,T,B,1))continue;
   assert(D>0&&D<500&&g>=-90&&g<=80);
   pend[D].set(90-g);
   Amin=min(Amin,D);Amax=max(Amax,D);previos++;
  }
 }
 if(Amin<=Amax){
   formas(E,l,t,1);
   if(!listo())fin(l);
   for(int D=Amin;D<=Amax;D++){
    sinmarca+=(pend[D]&~logradas[D]).count();
    pend[D]&=result[D];result[D].reset();
    pend[D]&=~logradas[D];
    for(int y=-80;y<=90;y++)if(pend[D][y+90]){
      pendientes++;
      anotar(D,y);
    }
    pend[D].reset();logradas[D].reset();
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
void tabla(){
 ifstream f("maximales_cinco_a_ocho_impares.txt");
 assert(f);
 string linea;
 int casos=0,suma=0;
 while(getline(f,linea)){
   size_t fin=linea.find('|');
   assert(fin!=string::npos);
   istringstream a(linea.substr(0,fin)),b(linea.substr(fin+1));
   int x,y;
   vector<int> h;
   while(a>>x)h.push_back(x);
   assert(a.eof()&&resto.erase(h)==1);
   int n=int(h.size())-1;
   set<array<int,3>> divisores;
   char coma;
   while(b>>x){
    b>>coma>>y;
    assert(b&&coma==','&&min({x,y,n-x-y})>=0);
    for(int i=0;i<=x;i++)for(int j=0;j<=y;j++)for(int k=0;k<=n-x-y;k++)
     divisores.insert({i,j,k});
   }
   assert(b.eof());
   vector<int> grados(n+1,0);
   for(auto v:divisores)grados[v[0]+v[1]+v[2]]++;
   assert(h==grados);
   casos++;suma+=n+1;
 }
 assert(resto.empty());
 printf("Tabla completa. %d vectores, %d coeficientes.\n",casos,suma);
}

void triangular(int m,int v,int b,vector<int> marcas){
 bool hit[20][20]={};
 for(int t:marcas){
   int x=t/100,y=t%100;
   assert(x+y<2*m&&!hit[x][y]);
   hit[x][y]=true;
 }
 assert(int(marcas.size())==par(m)+2*m+v-b);
 int faltan=0;
 for(int x=0;x<2*m;x++)for(int y=0;x+y<2*m;y++){
   if(!(hit[x][y]||hit[x+1][y]||hit[x][y+1])){
     assert(hit[x+2][y]||hit[x+1][y+1]||hit[x][y+2]);
     faltan++;
   }
 }
 assert(faltan==par(m)+b);
}
void triangulos(){
 triangular(4,1,3,{7,101,104,106,202,205,304,401,403,502,601,700});
 triangular(5,2,4,{1,9,104,106,108,202,207,300,304,306,402,405,504,601,603,702,801,900});
 triangular(5,3,5,{2,9,104,106,108,201,207,300,304,306,402,405,504,601,603,702,801,900});
 triangular(5,4,6,{4,9,101,106,108,203,207,303,306,400,404,405,504,601,603,702,801,900});
 triangular(6,1,4,{11,101,103,106,108,110,204,209,301,306,308,402,404,407,506,601,603,605,704,801,803,902,1001,1100});
}
int main(){
 triangulos();
 printf("u d listas tras_criterios tras_parejas_y_marcas\n");
 for(u=5;u<=8;u++){
   C=u*(u-1)/2;
   for(auto &v:opciones)v.clear();
   unitarias(C,u-1,{},0);
   for(d=max(4,12-u);d<=21;d++){
    W=u+2*d-4;
    total=pendientes=previos=0;
    rec(W,W-6,W*(W+1)/2,0,0);
    nlistas+=total;sincriterio+=previos;
    printf("%d %d %lld %lld %lld\n",u,d,total,previos,pendientes);fflush(stdout);
   }
 }
 printf("Listas %lld, tras criterios %lld, tras interpolar %lld.\n",nlistas,sincriterio,sinmarca);
 tabla();
}
