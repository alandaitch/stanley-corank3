#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <string>
#include <vector>
#include <map>
using namespace std;

int T(int n){return n*(n+1)/2;}
int Q(int n){return T(n-1);}
int up(int a,int b){return a/b+(a%b>0);}
int cut(int s,int c){return c?s/c*T(c)+T(s%c):0;}
int W,K,B,D;
long long countP=0,countX=0; long long tests[3], done[6], second[3];
using Shape=array<int,104>;

struct Tile{int h,k,f,c; string digits;};
const Tile pieces[]={
{4,3,1,7,"010101121212012323120123"},
{8,8,2,15,"010101121212012323123012012123123012012123123230"},
{6,6,2,11,"010101121212012323123012012123123230"},
{10,10,1,18,"010101121212012323123012012123123230012011123101012212123323"},
{10,11,2,18,"010101121212012323123012012123123230012011123122012233123301"},
{12,12,1,22,"010101121212012323123012012123123012012123123230012011123101012212123323"},
{12,13,2,22,"010101121212012323123012012123123012012123123230012011123122012233123301"},
{14,14,1,26,"010101121212012323123012012123123201012312123012012123123230012011123101012212123323"},
{14,15,2,26,"010101121212012323123012012123123230012011123122012233123301012012123101012212123323"},
{14,16,2,25,"010101121212012323123012012123123230012011123122012233123301012310123011012122123233"}
};
void check(){
 for(auto& t:pieces){
    auto& s=t.digits;
    assert((int)s.size()==6*t.h);
    int n[4]={};
    for(int j=0;j<(int)s.size();j++){
       int a=s[j]-'0',b=j<6?4:s[j-6]-'0',c=j%6?s[j-1]-'0':4;
       assert(0<=a&&a<=3&&(!a||a==1+min(b,c)));
       if(j<6||!(j%6))assert(a<=1);
       ++n[a];
    }
    assert(n[3]==t.k&&2*n[0]-n[1]==t.f&&n[1]-2*n[2]+n[3]<=0);
    assert(n[2]==t.c&&4*n[2]-6*t.h>=t.k);
    printf("pieza %d k %d C %d M %d F %d\n",t.h,t.k,n[2],n[1]-2*n[2]+n[3],t.f);
 }
}
// Alturas de FT con el último corte fijo o dos cortes fijos.
Shape base(int c){
 Shape a{};
 for(int x=1;x<=K;x++)a[x]=max(B,W-x-c+1);
 return a;
}
Shape sorted(int c,int length){
 Shape a{};
 for(int x=1;x<=K;x++){
    int e=x-1;
    if(x>length)e=K;
    else for(int y=x;y<=min(length,x+c-1);y++)
       if(up(length-y,c)<=(length-y)/(y-x+1))e=y;
    a[x]=W-e;
    if(x>=2)assert(a[x]<=a[x-1]);
 }
 return a;
}
int mix(int p,const Shape& a){
 int z=W,s=0,n=0;
 for(int x=4;x<=K;x+=4){
   if(x%8){
      int r=x+4<=K?min(p,a[x+4]/8):0;
      s=8*r;p-=r;
   }
   int t=min(z,a[x]/2*2);
   if(t-s>=4){z=t;n+=t-s-2;}
   else z=s;
 }
 return p?-1:n;
}
map<Shape,vector<int>> cache;
int bound;
int packed(int k,const Shape& a){
 if(k>bound)return 900000;
 auto& r=cache[a]; if(r.size())return r[k];
 int table[8][401];
 fill(table[0],table[0]+bound+1,900000);
 table[0][0]=0;
 for(int x=6;x<=K;x+=6){
   int h=a[x]/2;
   for(int y=1;y<=h;y++){
     auto z=table[y%8],prev=table[(y-1)%8];
     copy(prev,prev+bound+1,z);
     auto add=[&](int ht,int n,int w,int cost){
       if(ht>y)return;
       auto last=table[(y-ht)%8];
       for(int i=n;i<=bound;i++)z[i]=min(z[i],last[i-n]+1000*w+cost);
     };

     for(auto& t:pieces)add(t.h/2,t.k,t.f,t.c);

   }
   if(h%8)copy(table[h%8],table[h%8]+bound+1,table[0]);
 }
 r.assign(table[0],table[0]+bound+1);
 return r[k];
}
// Los certificados siguientes se encontraron adaptando una búsqueda
// por columnas de otra instancia de Codex. Se verifican desde las edades.
const Tile wide[]={
{10,13,0,25,"01010101121212120123230112301212012123231232012301231012123011010121221212323323"},
{12,14,0,28,"010101011212121201012323121230120120112312312012012231231233012301231012123011010121011212321223"},
{12,15,0,30,"010101011212121201232301123012120121232312320123012310121230110101212212123233230101201212123123"},
{12,16,0,29,"010101011212121201012323121230120120112312312012012231231233012301231012123011010121221212323323"},
{14,18,0,34,"0101010112121212010123231212301201201123123120120122312312330123012310121230110101212212123233230101201212123123"},
{14,19,0,36,"0101010112121212012323011230121201212323123201230123101212301123012122011232331201201223123123010120121212312323"},
{14,20,0,35,"0101010112121212012323011230121201212323123230120120112312312012012231231233012301231012123011010121221212323323"},
{16,21,0,38,"01010101121212120101232312120123012310121230112301210123123210120120112312312012012231231233012301231012123011010121221212323323"},
{16,22,0,40,"01010101121212120123230112301212012123231232301201201123123120120122312312330123012310121230110101212212123233230101201212123123"},
{18,23,0,43,"010101011212121201012323121201230123101212301123012101231232101201201123123120120122312312330123012310121230110101212212123233230101201212123123"},
{18,24,0,45,"010101011212121201232301123012120121232312323012012011231231201201223123123301230123101212301101012122121232332301012012121231230101201212123123"},
{18,25,0,44,"010101011212121201012323121230120120112312312012012231231233012301231012123011230121220112323312010123231212012301231012123011010121221212323323"},
{18,26,0,46,"010101011212121201232301123012120121232312323012012011231231201201223123123301230123101212301123012122011232331201201223123123010120121212312323"},
{20,27,0,49,"0101010112121212010123231212301201201123123120120122312312330123012310121230112301212201123233120101232312120123012310121230110101212212123233230101201212123123"},
{20,28,0,48,"0101010112121212010123231212301201201123123120120122312312330123012310121230112301210123123210120120112312312012012231231233012301231012123011010121221212323323"},
{20,29,0,50,"0101010112121212012323011230121201212323123230120120112312312012012231231233012301231012123011230121220112323312010123231212012301231012123011010121221212323323"},
};
void checkWide(){
 for(auto& t:wide){
    int n[4]={};
    auto& s=t.digits;
    assert((int)s.size()==8*t.h);
    for(int j=0;j<(int)s.size();j++){
       int a=s[j]-'0',b=j<8?4:s[j-8]-'0',d=j%8?s[j-1]-'0':4;
       assert(0<=a&&a<=3&&(!a||a==1+min(b,d)));
       if(j<8||j%8==0)assert(a<=1);
       ++n[a];
    }
    assert(n[3]==t.k&&n[2]==t.c&&2*n[0]==n[1]);
    assert(n[1]-2*n[2]+n[3]<=0&&t.c<=2*t.k&&4*t.c>=8*t.h+t.k);
 }
 printf("piezas de ancho ocho %d\n",int(size(wide)));
}
map<Shape,vector<int>> cap8;
bool eight(int k,const Shape& a){
 if(k>400)return false;
 auto& z=cap8[a];if(!z.empty())return z[k];
 z.resize(401,0);z[0]=1;
 for(int x=8;x<=K;x+=8){
    int h=a[x];
    int dp[401];
    for(int i=0;i<=bound;i++)dp[i]=z[i]?0:10000;
    for(int i=0;i<=bound;i++)if(dp[i]<=h){
       z[i]=1;
       for(auto& t:wide)if(i+t.k<=bound)dp[i+t.k]=min(dp[i+t.k],dp[i]+t.h);
    }
 }
 return z[k];
}
bool trial(int k,int f,int m,int c,int lower,int L,const Shape& a){
 int X=max(lower,8*k+up(3*m+f-k,2));
 int R=0,P=0;
 for(int x=4;x<=K;x+=4){
   R+=max(0,a[x]/2*2-2);
   if(x%8==0)P+=a[x]/8;
 }
 R=max(R,up(X-3*D,4));P=max(P,up(X-7*D,64));
 auto gain=[=](int y){return max(0,2*L+k-y-3*m)/8;};
 auto strips=[&](int y){return k<=R&&!gain(y)&&k-y<=2-D-2*(k==1);};
 if(strips(f)){done[0]++;return true;}
 int j=max(up(gain(f),3),up(k-f+D-2,9)),p=max(j,up(k,12));
 if(j&&12*j<=k&&P>=j&&(R>=k+4*j+2*(K/4-1)||mix(j,a)>=k-12*j)){
   done[1]++;return true;
 }
 if(p<=P){
   if(c>=19*p){done[2]++;return true;}
   if(strips(max(f,up(2*lower-8*(19*p-1)+k,4)))){done[3]++;return true;}
 }
 if(k<=bound&&gain(f)<=up(k,4)){
    if(eight(k,a)){done[5]++;return true;}
    int opt=packed(k,a);
    if(opt<900000&&opt/1000<=f-D+2){
      if(opt%1000<=c){done[4]++;return true;}
    }
 }
 return false;
}

struct Mat{int w,h,k,f;};
vector<Mat> mats;
struct Small{int h,k,cost;};
vector<Small> small;
int singles=0,extras=0,counts[2]={},special=0;
void prep(){
 FILE *p=fopen("piezas_once_unitarios.txt","r");assert(p);
 int w,h,k,f,c;char word[501];
 while(fscanf(p,"%d%d%d%d%d%500s",&w,&h,&k,&f,&c,word)==6){
    assert(w>0&&h>0&&w%2==0&&h%2==0&&k>0);
    string s=word;assert((int)s.size()==w*h);
    int n[4]={};
    for(int j=0;j<(int)s.size();j++){
       int x=s[j]-'0',r=j%w?s[j-1]-'0':4,u=j>=w?s[j-w]-'0':4;
       assert(0<=x&&x<=3&&(!x||x==1+min(r,u)));
       if(j<w||j%w==0)assert(x<=1);
       ++n[x];
    }
    int m=n[1]-2*n[2]+n[3];
    assert(k==n[3]&&c==n[2]&&f==2*n[0]-n[1]);
    assert(m<=0&&f>=0&&c<=2*k&&4*c>=w*h+k);
    mats.push_back({w,h,k,f});
    mats.push_back({h,w,k,f});
    if(w==6)small.push_back({h,k,f-m});
    if(w==4&&h==10&&k==6&&f==2&&c==12)++special;
 }
 fclose(p);
 assert(special==1);
 printf("catálogo %d de ancho seis %d\n",int(mats.size()/2),int(small.size()));
}
map<Shape,vector<int>> blend;
int tune(int k,const Shape& a3){
 if(W>48||k>160)return 100000;
 auto &in=blend[a3];if(in.size()&&k<in.size())return in[k];
 int n=min(160,k+5);
 static int dp[25][25][161];
 for(int x=0;x<=K/2;x++)
    for(int y=0;y<=W/2;y++)fill(dp[x][y],dp[x][y]+n+1,100000);
 dp[0][W/2][0]=0;
 in.assign(n+1,100000);
 for(int x=0;x<=K/2;x++){
   for(int y=W/2-1;y>=0;y--)
     for(int b=0;b<=n;b++)dp[x][y][b]=min(dp[x][y][b],dp[x][y+1][b]);
   for(int b=0;b<=n;b++)in[b]=min(in[b],dp[x][0][b]);
   for(auto p:mats){
      int xx=x+p.w/2,y=p.h/2;
      if(xx>K/2||p.h>a3[2*xx]||p.k>n)continue;
      for(int j=p.k;j<=n;j++)dp[xx][y][j]=min(dp[xx][y][j],dp[x][y][j-p.k]+p.f);
   }
 }
 return in[k];
}
int low(){
 int f=up(11*W,4);
 if(B)for(int i=2;i<=min(10,B+5);i++){
   int y=up((11-i)*W,4);
   auto value=[=](int x){return up((i-1)*x+2*(11-i)*(W+3+i-x),4);};
   if(i>=5)y=max(y,min(value(K),value(W+5-i)));
   f=min(f,y);
 }
 return max(f,D);
}
int exterior(int u,int a,int h,int d,int mass){
 return (u-a)*(a+h-1)+max(a*d-Q(d),up((a-1)*mass,4));
}
void solve(){
 int H=T(W)-cut(W,B),U=T(W)-T(B),f0=low();
 int L=W%2?W-(B%2?B:1)+K/2:W+(K+2)/2;
 auto s0=base(B),s1=sorted(B,K);
 int top=(2*U-8+K)/16;
 if(B)top=min(top,K*(K-1)/4);
 bound=min(top,400);cache.clear();blend.clear();cap8.clear();
 for(int k=1;k<=top;k++){
   ++tests[0];
   if(trial(k,max(f0,k+8-K),0,2*k,H,L,s0))continue;
   if(!B){
      int f=max(f0,k+8-K);
      if(15*k+8*W+f<=2*H){assert(trial(k,f,0,2*k+W,H,L,s0));++singles;}
      continue;
   }
   for(int l=0;2*l<=B+5;l++)for(int z=0;2*z<K;z++){
     int i=B+5-2*l,v=K-2*z,d=v+z,u=i+v,b=l+z;
     if(u!=11||b<3||d<6||k>Q(d))continue;
     int A=Q(u)-Q(i),G=u*b-i*l,Z=Q(b)-Q(l),j=min(v+1,B+5);
     int m=v*max(0,l-d+1)+z*max(0,i-d+1);
     int c=max({2*k,k+l*z-Q(d),k+l*z-K});
     int s=max(u-2-K-(i==0),i-u+up(2*A-max(5,j-1)*K,5));
     int f=max({f0,k+m+s,up(u*W-i*B-j*K,4),exterior(u,i,l,d,K),
             k+i-u+up(2*(A+G-2*Z)-max(0,B-6)*K,B+6)});
     if(8*c+3*m+f-k>2*U||15*k+3*m+f>2*(U-K))continue;
     ++tests[1];
     if(trial(k,f,m,c,H,L,s0))continue;
     if(trial(k,f,m,c,H,D,s1)){second[1]++;continue;}
     for(int t=0;t<=min(B,K);t++){
       auto a0=base(t),a1=sorted(t,K-t);
       for(int h=0;h<=b&&2*h<=t+5;h++){
         if(!t&&h)continue;
         int a=t?t+5-2*h:0,d2=u+b-a-h;
         if(t&&(d2<6||a>=u||max(0,i+a-u)+max(0,l+h-b)>1))continue;
         int Z2=Z-Q(h);
         if(A<Q(a)||G<a*h||Z2<0)continue;
         int f1=t?max(f,exterior(u,a,h,d2,W-t)):f;
         int A2=A-Q(a),G2=G-a*h;
         int j2=min({u-i+1,u-a+1,u-a-i+3,t+5});
         for(int delta=t?0:K;delta<=K-t;delta++){
           int e=K-t-delta,r=k+delta-(t>0);
           if(e>r*t)continue;
           int lo=U-T(t)-cut(e,t),hi=U-T(t)-e;
           int sigma=A2+5*G2+10*(e-r);
           if(sigma<0)continue;
           int lim=j2*min(e,sigma/10);

           if(t){
              auto prefix=[&](int h0){
                 if(!h0)return 0;
                 int X=j2*h0;
                 for(int j0=1;j0<=max(h0+2,u);j0++)X=min({X,
                  (2*A2+h0*j0*(j0+1))/(2*j0),
                  (2*Q(h0)+u*j0*(j0+1))/(2*j0),
                  (2*Q(h0+1)+u*j0*(j0+1))/(2*j0)-max(i,a),
                  (2*Q(h0+2)+u*j0*(j0+1))/(2*j0)-i-a});
                 return X;
              };
              int left=min(e,sigma/10);lim=min(lim,(t-left%t)*prefix(left/t)+(left%t)*prefix(left/t+1));
           }
           int cp=max({c,2*k+delta,k+l*z-K+delta});
           int fp=max({f1,i+a-u-2*Z2+3*r+e,up(u*W-i*B-a*t-lim,4)});
           if(8*cp+3*m+fp-k>2*hi)continue;
           ++tests[2];
           int L0=W%2?min(L,W-(B%2?B:1)+max(1,k/2-2*delta)):min(L,W+delta/2);
           int L1=(W%2&&!(K%2)&&K>2*t+2)?2*K-2-(delta==0):D;
           if(trial(k,fp,m,cp,lo,L0,a0))continue;
           auto left=a0;
           for(int x=1;x<=t;x++)left[x]=W-t;
           if(!trial(k,fp,m,cp,lo,L1,a1)&&!trial(k,fp,m,cp,lo,D,left)){
             countP++;
             vector<int> parts={t};
             auto walk=[&](auto self,int rem,int maxp,int area)->bool{
               if(area-rem<0||8*cp+3*m+fp-k>2*(area-rem))return true;
               if(rem>0){
                 if((int)parts.size()>r||maxp<=0)return true;
                 for(int p=min(maxp,rem);p>=1;p--){
                    parts.push_back(p);
                    if(!self(self,rem-p,p,area-T(p)))return false;
                    parts.pop_back();
                 }
                 return true;
               }
               int paid=A2+5*G2-10*(r-((int)parts.size()-1));
               if(paid<0||8*cp+3*m+up(u*W-i*B-a*t-2*t*paid/(t+4),4)-k>2*area)return true;
               ++countX;
               for(int method=0;method<5;method++){
                 vector<int> order=parts;
                 if(method==0)reverse(order.begin(),order.end());
                 if(method==2)stable_sort(order.begin(),order.end(),[](int u,int v){return (u%2)<(v%2);});
                 Shape a3{};
                 int pos=0,q=0;
                 if(method<3)for(int l0=0;l0<delta;l0++){++pos;a3[pos]=W-pos+1;}
                 int used=0;
                 for(int x0:order){
                    if(method>=4&&used<delta&&(pos==5||pos==7||pos==11||pos==15)){++pos;a3[pos]=W-pos+1;used++;}

                    int end=pos+x0;
                    while(pos<end)a3[++pos]=W-end;
                 }
                 if(method>=3)for(int l0=used;l0<delta;l0++){++pos;a3[pos]=W-pos+1;}
                 assert(pos==K);
                 for(int x=2;x<=K;x+=2)q+=a3[x]/2;
                 if(trial(k,fp,m,cp,area,area-4*q,a3))return true;
               }
               for(int way=0;way<2;way++){
                 auto p1=parts;
                 if(way)reverse(p1.begin(),p1.end());
                 Shape a3{};int pos=0,q=0;
                 for(int x0:p1){int end=pos+x0;while(pos<end)a3[++pos]=W-end;}
                 while(pos<K){++pos;a3[pos]=W-pos+1;}
                 for(int x=2;x<=K;x+=2)q+=a3[x]/2;
                 int L=area-4*q;
                 if(k==9&&K>=10&&a3[4]>=10&&a3[10]>=4&&cp>=19&&fp>=D+1&&(2*L+k-fp-3*m)/8<=3){++extras;return true;}
                 if((2*L+k-fp-3*m)/8<=up(k,4)&&tune(k,a3)<=fp-D+2+W-a3[1]){++counts[way];return true;}
              }
              return false;
             };
             assert(t&&walk(walk,e,t,U-T(t)));
             continue;
           }
           ++second[2];
         }
       }
     }
   }
 }
}
void narrow(){
 int checked=0,admit=0,high=0;
 for(int K=11;K<120;K+=2){
   int z=K/2,d=z+1,n=(K-3)/8;
   int l0=max(K/4+5,10*d-Q(d)-2*K+5);
   for(int l=l0;l<4*K+16;l++){
     int B=5+2*l,W=K+B,D=W+K,L=W+(K+2)/2;
     int r=(l-3)/4*4, Pb=n*(r/4);
     for(int k=1;k<=min(Q(d),10*(d/2)+K+z);k++){
       int m=max({0,l-z,l+9*z-10-2*k-2*K});
       int f=max({9+l+10*d-Q(d),9+l+up(9*K,4),k+m+9-K,up(9*K+45+4*l+m+k,5)});
       ++checked;
       if(f>=D)continue;
       ++admit;
       int dx=max(0,2*L+k-f-3*m)/8,h=min(k,r-1);
       assert(1<=h&&m>=r-2*h&&f+r+h>=D);
       int p=max({0,up(dx-h,3),up(k-h,12),up(k-2*h-f+D-r-2,9)});
       assert(p<=n*(B/8));
       assert(max(2*k,k+l*z-K)>=r*z+h+3*p+16*max(0,p-Pb));
       if(p>Pb)++high;
     }
   }
 }
 printf("pasillo %d tras filtro %d por encima %d\n",checked,admit,high);
}
void few(){
 int cases=0,by6=0;
 for(int K=27;K<104;K++)for(int B=2;2*B<K;B++){
    int W=K+B,D=W+K;
    if(W%2)continue;
    int rate=(2*B-4)/3,L=W+rate/2,f=2*K+up(B,2);
    int top=D+rate-10;
    int P=0;
    for(int x=8;x<=K;x+=8)P+=max(B,K-x+1)/8;
    vector<int> dp(top+1,100000);
    dp[0]=0;
    for(int x=6;x<=K;x+=6){
        for(int k=top;k>0;k--)
           for(auto t:small)if(k>=t.k&&t.h<=max(B,K-x+1))
              dp[k]=min(dp[k],dp[k-t.k]+t.cost);
    }
    for(int k=1;k<=top;k++){
       ++cases;
       int c=max(2*k,up(K*W+k-4*(D-1)+3*(2*K+1),8));
       int gap=max(2*K-B-3,k+7-2*B);
       int p=max({1,up(k-2,9),up(2*L+k-f-7,24)});
       if(p<=P&&19*p<=c&&8*p-k/3+k%3<=gap)continue;
       assert(k>=2*L-f&&dp[k]<=gap);
       ++by6;
    }
 }
 printf("pocos %d por seis %d\n",cases,by6);
}
int main(){
 check();checkWide();prep();narrow();few();
 for(K=6;K<=103;K++)for(W=max(12,K);W<21*K;W++){
   if(W%2)continue;
   B=W-K;D=W+K;solve();
 }
 for(int i=0;i<3;i++)printf("nivel %d ensayos %lld segundo %lld\n",i,tests[i],second[i]);
 printf("perfiles que llegan al nivel 3 %lld particiones no excluidas %lld\n",countP,countX);
 printf("sin cortes %d especial %d anchos mixtos %d y %d\n",singles,extras,counts[0],counts[1]);
 printf("cierres");for(auto n:done)printf(" %lld",n);puts("");
}
