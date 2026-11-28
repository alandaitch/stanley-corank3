// Complemento del filtro de parámetros. Las intersecciones admisibles se cachean por J.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <vector>
using namespace std;using I=long long;
I C(I n){return n<2?0:n*(n-1)/2;}
I up(I n,I q){return n<=0?0:(n+q-1)/q;}
int pc(int a){return __builtin_popcount((unsigned)a);}
struct Datos{int a,b,s,libres;};
array<vector<Datos>,64> opciones;
I convexas(int masa,int minimo,int piso,int techo){
    if(masa<minimo*piso || (techo==0&&masa))return -100000000;
    if(!masa)return minimo?-100000000:0;
    int n=max<I>(minimo,up(masa,techo));
    int base=n*piso;if(base>masa)return -100000000;
    if(piso==techo)return n*C(piso);
    int llenos=(masa-base)/(techo-piso),resto=(masa-base)%(techo-piso);
    return llenos*C(techo)+(n-llenos)*C(piso)+C(piso+resto)-C(piso);
}
bool posible(int J,int k,int K,int e,int H){
    if(!e)return !H;
    int V=k+K-8;
    I M=(V+(I)sqrt((long double)V*V+4*(I)V*e*(e-1)))/2;
    while((M+1)*(M+1-V)<=I(V)*e*(e-1))M++;
    while(M*(M-V)>I(V)*e*(e-1))M--;
    int h=min(H,J+2);
    M=min(M,H+(e-1LL)*h);
    if(M<H+2*(e-1LL)||M<H+e-1+max(0,H-4)*(I)(V-H))return false;
    int cap=1;
    for(int g=2;g<=J;g++)if((H-1LL)*(g-1)-3*min(g-1,H-1)+1<=e)cap=g;
    I pura=C(H)+convexas(M-H,e-1,2,h);
    for(auto t:opciones[J]){
      int a=t.a,b=t.b,s=t.s;
      if(!b&&H!=J+2&&H<J+2)continue;
      if((!a&&H!=K)||(a&&H>J+2))continue;
      int G=K-2*a,Q=J+2-2*b,x=G-s,y=Q-s,U=V-G,z=V-x-y-s;
      if(min({x,y,z,U})<0||k-4+a<=4)continue;
      if((e-(!a))*(J+1LL)<(I)U*(K-4-a))continue;
      if(x*(I)y-t.libres*min(x,y)+(!a)+(!b)>e)continue;
      I capacidad=pura+(a?C(G):0)+a*convexas(U,max(0,H-int(G>0)),1,cap)
                 +(4-a)*convexas(V,H,1,cap);
      if(capacidad<C(V))continue;
      I inc=0,colisiones=0;
      for(int mask=0;mask<4;mask++){
         const bool enA=mask&1,enB=mask&2;
         int sitios=array<int,4>{z,x,y,s}[mask];if(!sitios)continue;
         int cubiertas=enA?(G-1):0;if(enB)cubiertas+=Q-1;
         int pes=enA?a:0;if(enB)pes+=b;
         int bases=int(enA&&!a)+int(enB&&!b);
         int d=max({I(bases)+up(V-1-cubiertas-(4-pes)*(J-1),H-1),
            enA?0LL:K-4LL-a,enB?0LL:J-2LL-b});
         inc+=sitios*(I)d;colisiones+=sitios*C(d);
      }
      if(inc<=M&&colisiones<=C(e))return true;
    }
    return false;
}
int main(int argc,char** argv){
  assert(argc==2);
  for(int j=1;j<64;j++){
    set<array<int,4>> uniq;
    for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int s=0;s<=1;s++){
      if(pc(a&b)+s>1)continue;uniq.insert({pc(a),pc(b),s,4-pc(a|b)});
    }
    for(auto t:uniq)opciones[j].push_back({t[0],t[1],t[2],t[3]});
  }
  ifstream in(argv[1]);string s;
  array<array<int,3>,64> hist{};
  while(getline(in,s)){
    istringstream line(s);string code;int j,k,K,e;if(!(line>>code>>j>>k>>K>>e)||code!="s")continue;
    int V=k+K-8;bool alguno=false;
    for(int h=e?2:0;h<=(e?min(K,V):0);h++){
       if(posible(j,k,K,e,h)){hist[j][1]++;alguno=true;}
    }
    if(alguno){hist[j][0]++;hist[j][2]=max(hist[j][2],V);}
  }
  for(int j=1;j<64;j++){
    auto z=hist[j];cout<<j<<" "<<z[0]<<" "<<z[1]<<" "<<z[2]<<endl;
    assert(!z[0]||j<=21);assert(z[2]<=396);
  }
}
