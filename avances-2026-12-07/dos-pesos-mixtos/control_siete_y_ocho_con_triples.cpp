// C++17, sin NDEBUG. Nueve o más unitarios y uno o dos triples.
// t global es el número de triples. En perfil y formas el argumento t
// es local y cuenta los cortes impares.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <sstream>
#include <string>
#include <map>
using namespace std;
int u,t,d,W;

// Cuadrados bloqueados por las franjas, descontando una unidad
// para las interiores. Se usa solo con R positivo.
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
#include <vector>
#include <set>
using namespace std;
int altas[46][46][226];
int Fmin[46][46][226];
vector<int> c;
long long todos;
set<vector<int>> malas;
void registrar(int f,int G,int T,int B){
 for(int l=0;l<=T;l++){
  assert(G<=99);
  for(int y=-126;y<=G-l;y++){
    int &a=altas[B][l][y+126];
    int v=u*W+5*d*t+12*(t-1);
    a=a?min(a,v):v;
    int &r=Fmin[B][l][y+126];
    r=r>0?min(r,f):f;
  }
 }
}
#include <bitset>
using mask=bitset<256>;
mask logradas[600],pend[600];
int hh[52],S[52][52],TT[52][52],Amin,Amax;
int intentos,ordena[52][52],consumido[52][52],ahorro[1500];
int X2[1500],Y2[1500];
// Construcción por sucesoras. Se recorren columnas y luego filas.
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
   int hi=min(255,3*D-U+126),lo=max(0,M+n-h+2*D+126-valor);
   if(lo<=hi)logradas[D]|=(~mask{}<<lo)&(~mask{}>>(255-hi));
 }
}
bool listo(){
 for(int d=Amin;d<=Amax;d++)if((pend[d]&~logradas[d]).any())return false;
 return true;
}
void formas(int h,int l,int t,int ref=0){
 int B=c[0];
 vector<int> par,impar,lista,ord;
 for(auto j=c.rbegin();j!=c.rend();j++)if(*j%2)impar.push_back(*j);else par.push_back(*j);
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
  if(ii==1){lista=c;lista.insert(lista.end(),l,0);}
  if(ii==2){reverse(lista.begin(),lista.end());}
  if(ii>=3){
    reverse(lista.begin(),lista.end());
    for(int j=0;j<(int)lista.size();j++)swap(lista[j],lista[(ii*13+j*29+ii*j)%lista.size()]);
  }
  int X=0;
  for(int a:lista){
   if(a==0){hh[X]=W-X;X++;}
   else {int y=W-X-a;for(int j=0;j<a;j++)hh[X++]=y;}
  }
  assert(X==W);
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

mask ciertas[600];
int Hh;
int par2(int a){return a*(a-1)/2;}
int fmaxi[226];

long long nodes,lows;
int cy;
// Restan parejas 11,22,12,13,23,33. F acumula la parte ya pagada
// de 3F. El campo y contiene una cota superior para y.
struct cuota{
 int X,Y,Z,G,V,A,F,y,D;
};
int fuerza[48],cum[48];
bool fin;
// Completamos las rectas de masa hasta cuatro.
void baja(cuota a){
 lows++;
 // X,Y,Z,G pares no declarados, V de doble con triple, A parejas de triples
 // F = uW-menos, y=t(m-2)-l-menos, D = #cortes-l-1
 // m30 = y-Z+2p-y0
 // m40 = D0-D-Y-G-p
 int k=a.D+a.Y+a.G;
 for(int p=0;p<=min(a.X,a.Z/2);p++){
  int j=a.Z-2*p;
  for(int r=0;r<=min((a.X-p)/3,a.y-j-cy);r++){
    int b=a.y-j-r,N=(a.X-p-3*r)/6;
    if(fmaxi[b+126]<a.F+3*r+j)continue;
    for(int i=0;i<=N;i++){
     int D=k+p+i;
     assert(D<600);
     if(D<=0||!pend[D][b+126])continue;
     int F=(a.F+4*(a.X-p-3*r-6*i)+3*r+j)/3;
     assert(3*F==a.F+4*(a.X-p-3*r-6*i)+3*r+j);
     assert(F==2*Hh-8*D+3*b);
     ciertas[D].set(b+126);fin=true;pend[D][b+126]=false;
    }
   }
 }
}
// Asignación a los cortes positivos en orden no creciente.
void alta(int pos,int code,cuota a,int xmax,int jmax,int kmax){
 if(a.V+2*a.A>cum[pos]||a.V>fuerza[pos]+d*a.A||a.F+5*a.V+12*a.A>fmaxi[a.y+126]||a.y<cy)return;
 nodes++;
 if(pos==int(c.size())){baja(a);return;}
 int C=c[pos];
 for(int h=0;h<=min(1+a.A,t);h++){
  for(int j=0;j<=min(jmax,(C+4-3*h)/2);j++){
   int i=C+4-2*j-3*h, num=i+j+h,id=h*30+j;
   if(code>id||i>xmax||num>kmax||i+h>=u+t||j+h>=d+t||num<2)continue;
   if(i>u||j>d||i*h>a.G||j*h>a.V||i*j>a.Z||par2(i)>a.X||par2(j)>a.Y)continue;
   cuota b={a.X-par2(i),a.Y-par2(j),a.Z-i*j,a.G-i*h,a.V-j*h,a.A-par2(h),a.F+(2*j+3*h)*C,a.y-h*(num-2),a.D};
   alta(pos+1,pos+1<c.size()&&C==c[pos+1]?id:0,b,min(xmax,u+1-i),min(jmax,d+1-j),min(kmax,u+d+t+1-num));
  }
 }
}
void filtrar(int l,int H,int,int){
 Hh=H;
 int n=c.size();int top=0;
 fuerza[n]=cum[n]=0;
 for(int i=n-1;i>=0;i--){
   fuerza[i]=fuerza[i+1]+(c[i]+1)/2;
   cum[i]=cum[i+1]+c[i];
 }
 for(int y=-126;y<=99;y++){
  top=fmaxi[y+126]=max(top,fmaxi[y+126]);
 }
 fin=false;
 for(t=1;t<=2;t++)for(d=3-t;d<=23;d++){
  u=W+4-2*d-3*t;
  if(u+t<9||u>8||u+t+d<11||c[0]<t||cum[0]<d*t+t*(t-1))continue;
  cuota a={par2(u),par2(d),u*d,u*t,d*t,par2(t),u*W-(W*(W+1)-2*H)-3*(W-l),t*(u+d+t-2)-l,n-l-1};
  alta(0,0,a,u,d,u+d+t-6);
 }
}

int errs[100],vari[100];
void perfil(int l,int H,int t,int O){
 int B=c[0],T=W-B;
 int L=0;
 if(W%2==0)L=O+(3*l-t)/2;
 else{
  int e=(t+l-1)/2,v=min(l,e),r=e-v;
  for(int j=c.size()-1;r>0;j--)if(c[j]%2){v+=c[j];r--;}
  L=W-l-O+2*v+e+l-4*min(e,l);
 }
 int q=(H-L)/4,sigma=abs(t-l-W%2);
 assert(4*q+L==H);
 int F0=(2*L+3*sigma)/4;
 int slots=0;
 for(int j=6;j<=T-2;j+=6)slots+=max(0,(max(B,T-j-1)-2)/6);
 bool bad=false;Amin=500;Amax=0;
 todos++;
 int r0=max(1,(W+B+3)/(B+2)-2);
 for(int y=-126;y<100;y++){
   int f=Fmin[B][l][y+126];
   if(!f)continue;
   int ff=altas[B][l][y+126]-(W*(W+1)-2*H)-3*(W-l);
   f=max(f,(ff+2)/3);
   int b= (f+5*y-2*L+8007)/8-1000;
   if(y<=0&&b>=y&&f>=W+T-2)continue;
   int z=y>0?perdidos(y,T,B,r0):q+1;
   for(int x=b;x<=q-r0&&x<z;x++){
    int R=q-x,D=R+y,F=2*L+8*x-5*y;
    if(D<=0)break;
    if(y<=0&&x>=y&&(F>=W+T-2||F+y>=sigma))break;
    if(F+y<t-l+9)continue;
    int p=max((y+7)/8,(y-x+2)/3);
    if(p>0&&p<=slots&&D>=18*p&&F>=F0+2*(x+3*p-y))continue;
    if(y<=0 && F>=W+T-2&&((p<=1&&(T>=11||(T>=8&&B>=8)))||(p==2&&T>=17)))continue;
    Amin=min(Amin,D);Amax=max(Amax,D);pend[D].set(y+126);
    bad=true;errs[W]++;
   }
 }
 if(bad){
   formas(H,l,t);
   if(!listo()){
    fill(fmaxi,fmaxi+226,-10000);cy=100;
    for(int D=Amin;D<=Amax;D++){
      pend[D]&=~logradas[D];
      for(int i=0;i<=225;i++)if(pend[D][i]){
        fmaxi[i]=max(fmaxi[i],3*(2*H-8*D+3*(i-126)));cy=min(cy,i-126);
      }
    }
    filtrar(l,H,t,q);if(fin){
     for(int D=Amin;D<=Amax;D++)pend[D]=ciertas[D];
     formas(H,l,t,1);
     if(!listo())vari[W]++;
     for(int D=Amin;D<=Amax;D++){
      ciertas[D].reset();
      pend[D]&=~logradas[D];
      for(int i=0;i<=225;i++)if(pend[D][i]){
       int b=i-126;
       vector<int> v(c);v.push_back(0);v.push_back(D);v.push_back(D-b);
       // Casos que necesitan la tabla.
       malas.insert(v);
      }
     }
   }
   }
   for(int D=Amin;D<=Amax;D++){pend[D].reset();logradas[D].reset();}
 }
}
void rec(int l,int top,int H,int o,int O){
 if(!c.empty())perfil(l,H,o,O);
 for(int j=1;j<=min(l,top);j++){
  c.push_back(j);rec(l-j,j,H-j*(j+1)/2,o+j%2,O+(j%2)*j);c.pop_back();
 }
}

set<vector<int>> resto;
long long particiones,pendientes;
void anotar(){
 for(const auto &vec:malas){
   int n=vec.size(),D=vec[n-2],R=vec[n-1];
   vector<int> h;
   for(int i=0;i<W;i++){
    int H=(i+1)*(i+2)/2;
    for(int j=0;j<n-3;j++){
     int a=i-W+vec[j]+1;
     if(a>0)H-=a*(a+1)/2;
    }
    h.push_back(H);
   }
   int H=h.back();
   h.push_back(H-D);
   h.push_back(H-2*D-R);
   assert(resto.insert(h).second);
 }
}
void tabla(){
 ifstream f("maximales_siete_y_ocho.txt");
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
void margenes(){
 int revisados=0,piezas[3]={};
 for(int W=44;W<=65;W++){
  int U=10-W%2,V=(W-U)/2;
  for(int T=7;T<W;T++){
   int B=W-T;
   int H=W*(W+1)/2-(W/B)*(B*(B+1)/2)-(W%B)*(W%B+1)/2;
   int sitio=0;
   for(int j=6;j<=T-2;j+=6)sitio+=max(0,(max(B,T-j-1)-2)/12);
   for(int l=0;l<=T;l++)for(int o=(W-l)%2;o+l<=T+1;o+=2){
    if(o<B%2)continue;
    int sigma=abs(o-l-W%2);
    for(int a=2;a<U;a++){
     int v=U-a,h=min(a,v+1),z=max({0,6-v,(T-v+1)/2});
     if(a>=3&&z>=V)continue;
     int f=v*V+(a-2)*z+l-(h-2)*max(0,(2*z+v-l-o+a%2)/2);
     int k=U*(U-2)-a*(a-2)-a%2;
     int g=f-o+l-k;
     assert(g>=0&&f+3*g>=2*W+sigma);
     revisados++;
     int A=o-l+U;
     if(T==7||f>=W+T-2||A>=sigma)continue;
     int p=(sigma-A+7)/8;
     assert(p==1||p==2);
     assert(sitio>=p&&g>=8*p&&f+3*g-2*W-sigma>=24*p);
     assert(2*H-4*(W+T-3)+3*A>=192*p);
     piezas[p]++;
    }
   }
  }
 }
 printf("Margenes para W de 44 a 65. %d tuplas. Un rectangulo en %d y dos en %d.\n",
        revisados,piezas[1],piezas[2]);
}
int main(){
 margenes();
 printf("W particiones sin_construccion_directa particiones_para_tabla vectores_para_tabla\n");
 for(W=11;W<=43;W++){
  for(auto &a:altas)for(auto &b:a)fill(b,b+226,0);
  for(auto &a:Fmin)for(auto &b:a)fill(b,b+226,0);
  for(t=1;t<=2;t++)for(d=3-t;d<=23;d++){
    u=W+4-2*d-3*t;
    if(u+t<9||u>8||u+t+d<11)continue;
    for(int B=t;B<=W-7;B++)for(int a=0;a<=u;a++)for(int b=0;b<=d;b++){
      int p=(B+4-a-2*b)/3;
      if(a+2*b+3*p!=B+4||p<0||p>t)continue;
      int z=d-b,e=t-p,k=W-B,v=u-a,n=v+z+e;
      if(v+e==0||n<6||z+e==0||e*b+t*z+t*(t-1)-p*(p-1)>k)continue;
      int c=min(B+4,v+1);
      int f=max({u*((W+2)/(B+3)),a*n-n*(n-1)/2+v*(a+b+p-1),
         (a-1)*k/3+v*(a+b+p-1),v*(b+p-1)+u*(z+e)-max(2,c)*k/2});
      int G=p*n+e*(u+d+t-2);
      registrar(f,G,k,B);
    }

  }
  malas.clear();todos=0;
  rec(W,W-7,W*(W+1)/2,0,0);
  particiones+=todos;
  pendientes+=errs[W];
  printf("%d %lld %d %d %zu\n",W,todos,errs[W],vari[W],malas.size());
  fflush(stdout);
  anotar();
 }
 printf("Particiones %lld, ternas fuera de criterios directos %lld.\n",particiones,pendientes);
 tabla();
}
