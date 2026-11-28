// Control de H=7. Parametriza por e7,e6,e5,e4 y resuelve e2,e3 linealmente.
#define main main_tableros_general
#include "rev_tablero_rayos.cpp"
#undef main
struct Seven {
 int W,r,s,up,e,area,limit;long long complete=0,cert=0,early=0;
 vector<int> rays;vector<int> count=vector<int>(8);vector<pair<int,int>> bounds;
 bool lateral(bool relaxed){
  for(auto [a,need]:bounds){
   int delivered=0;
   if(relaxed){
    // Cada linea hasta H=7 entrega a pares como máximo esta secante lineal.
    if(a<7){int deficit=2*(area-e*(int)B2(a));delivered=max(0,(deficit+7+a-2)/(7+a-1));}
   }else for(int j=max(2,a+1);j<=7;j++)delivered+=count[j]*(j-a);
   if(delivered<need)return false;
  }
  return true;
 }
 void entries(int L,int slots,int cost){
  if(L==3){
   if(cost<0||(cost&1)||cost>2*slots)return;
   count[3]=cost/2;count[2]=slots-count[3];int shadow=0;
   for(int j=3;j<=7;j++)shadow+=count[j]*B2(j-1);
   if(shadow-15>limit)return;
   complete++;
   if(lateral(false))return;
   // Sombras del tablero por todos los subconjuntos de rayos mayores.
   vector<int> f(rays.size()+1);
   copy(count.begin(),count.end(),f.begin());
   if(!permitted(rays,f))return;
   ++cert;
   if(run(rays,f).mode){cerr<<"Fallo W="<<W<<" e="<<e<<endl;exit(2);}
   return;
  }
  int highest=(int)B2(L)-1,next=(int)B2(L-1)-1;
  int lo=max(L==7?1:0,(cost-slots*next+highest-next-1)/(highest-next));
  for(int q=lo;q<=min(slots,cost/highest);q++){
   count[L]=q;entries(L-1,slots-q,cost-q*highest);
  }
 }
 void raysDone(){
  if(rays.size()<7)return;
  area=B2(W);for(int v:rays)area-=B2(v);
  int lo=max({W-6,r*s,(r-1)*6+1,(area+20)/21});if(lo>up)return;
  limit=B2(W-7);
  for(int i=0;i<(int)rays.size();i++)limit-=B2(rays[i]-(i<7));
  int maxline=max(7,r);
  bounds.clear();int at=1;
  for(int i=1;i<(int)rays.size()&&rays[i]>=3&&at<=W-maxline;i++){
   int a=rays[i]-1,need=at+max(0,maxline-a);
   for(int v:rays)need-=max(0,v-a);
   if(need>0)bounds.emplace_back(a,need);
   at+=rays[i];
  }
  for(e=lo;e<=up;e++){
   if(lateral(true)){early++;continue;}
   entries(7,e,area-e);
  }
 }
 void group(int mass,int x){
  if(x==1){auto old=rays.size();rays.resize(old+mass,1);raysDone();rays.resize(old);return;}
  for(int q=0;q*x<=mass;q++){group(mass-q*x,x-1);rays.push_back(x);}
  rays.resize(rays.size()-mass/x-1);
 }
 void go(){
  for(r=2;r<=W-6;r++)for(s=2;s<=min(r,W-r-5);s++){
   int k=W-r;up=k/2+10+5*(s-1)-1;
   if(max({(k*(W+r-s)+41)/42,W-6,r*s,6*(r-1)+1})>up)continue;
   rays={r,s};group(W-r-s,s);
  }
 }
};
int main(){long long t=0,k=0,b=0;
 for(int W=7;W<=125;W++){Seven z;z.W=W;z.go();t+=z.complete;k+=z.cert;b+=z.early;
  if(W%10==0||W==125)cout<<"Hasta "<<W<<" pares tablero/e cerrados antes "<<b<<" perfiles "<<t<<" ensayos D "<<k<<endl;
 }}
