#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <string>
using namespace std;

int T(int n){return n*(n+1)/2;}
int Q(int n){return T(n-1);}
int up(int a,int b){return a/b+(a%b>0);}
int cut(int s,int c){return c?s/c*T(c)+T(s%c):0;}
int W,K,B,D;
long long tests[3], done[5], second[3];
using Shape=array<int,70>;

struct Tile{int h,k,f; string digits;};
const Tile pieces[]={
{6,6,2,"010101121212012323123012012123123230"},
{10,10,1,"010101121212012323123012012123123230012011123101012212123323"},
{10,11,2,"010101121212012323123012012123123230012011123122012233123301"},
{12,12,1,"010101121212012323123012012123123012012123123230012011123101012212123323"},
{12,13,2,"010101121212012323123012012123123012012123123230012011123122012233123301"},
{14,14,1,"010101121212012323123012012123123201012312123012012123123230012011123101012212123323"},
{14,15,2,"010101121212012323123012012123123230012011123122012233123301012012123101012212123323"},
{14,16,2,"010101121212012323123012012123123230012011123122012233123301012310123011012122123233"}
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
    assert(n[2]<=2*t.k&&4*n[2]-6*t.h>=t.k);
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
bool six(int k,int f,int gain,const Shape& a){
 if(gain>up(k,4))return false;
 assert(k<=400);
 int v[15][401];
 fill(v[0],v[0]+k+1,1000000);
 v[0][0]=0;
 for(int x=6;x<=K;x+=6){
   int h=a[x];
   for(int y=1;y<=h;y++){
     auto z=v[y%15],prev=v[(y-1)%15];
     copy(prev,prev+k+1,z);
     for(auto& t:pieces)if(t.h<=y){
       auto old=v[(y-t.h)%15];
       for(int j=t.k;j<=k;j++)z[j]=min(z[j],old[j-t.k]+t.f);
     }
   }
   if(h%15)copy(v[h%15],v[h%15]+k+1,v[0]);
   if(v[0][k]<=f)return true;
 }
 return false;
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
 if(six(k,f-D+2,gain(f),a)){done[4]++;return true;}
 return false;
}
int low(){
 int f=4*W;
 if(B)for(int i=2;i<=min(15,B+5);i++){
   int y=up((16-i)*W,4);
   auto value=[=](int x){return up((i-1)*x+2*(16-i)*(W+3+i-x),4);};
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
 int top=(2*U-13+K)/16;
 if(B)top=min(top,K*(K-1)/4);
 for(int k=1;k<=top;k++){
   ++tests[0];
   if(trial(k,max(f0,k+13-K),0,2*k,H,L,s0))continue;
   if(!B){assert(15*k+8*W+f0>2*H);continue;}
   for(int l=0;2*l<=B+5;l++)for(int z=0;2*z<K;z++){
     int i=B+5-2*l,v=K-2*z,d=v+z,u=i+v,b=l+z;
     if(u<16||u>19||b<3||d<6||k>Q(d))continue;
     int A=Q(u)-Q(i),G=u*b-i*l,Z=Q(b)-Q(l),j=min(v+1,B+5);
     int m=v*max(0,l-d+1)+z*max(0,i-d+1);
     int c=max(2*k,k+l*z-Q(d));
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
         for(int delta=t?0:K;delta<=K-t;delta++){
           int e=K-t-delta,r=k+delta-(t>0);
           if(e>r*t)continue;
           int lo=U-T(t)-cut(e,t),hi=U-T(t)-e;
           int cp=max(c,2*k+delta),fp=max(f1,i+a-u-2*Z2+3*r+e);
           if(8*cp+3*m+fp-k>2*hi)continue;
           ++tests[2];
           int L0=W%2?L:min(L,W+delta/2);
           int L1=(W%2&&!(K%2)&&K>2*t+2)?2*K-2-(delta==0):D;
           if(trial(k,fp,m,cp,lo,L0,a0))continue;
           assert(trial(k,fp,m,cp,lo,L1,a1));
           ++second[2];
         }
       }
     }
   }
 }
}
int main(){
 check();
 for(K=6;K<=69;K++)for(W=max(17,K);W<=69;W++){
   B=W-K;D=W+K;solve();
 }
 for(int i=0;i<3;i++)printf("nivel %d ensayos %lld segundo %lld\n",i,tests[i],second[i]);
 printf("cierres");for(auto n:done)printf(" %lld",n);puts("");
}
