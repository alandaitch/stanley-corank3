// Núcleos con pocos puntos fuera de una máxima, después de prolongar privadas.
#define main main_tableros_general
#include "rev_tablero_rayos.cpp"
#undef main
struct Nearly {
 int U,K,W,area;long long considered=0,accepted=0,regular=0;
 vector<int> rays,counts;
 void lines(int n,int outsidePairs,int pairs){
  if(n<3){
   considered++;counts[2]=pairs;
   if(!permitted(rays,counts))return;
   accepted++;
   auto z=run(rays,counts);if(z.rounds>1)regular++;
   if(z.mode){cerr<<"Fallo en "<<U<<" y "<<K<<endl;exit(3);}return;
  }
  int nb=min(outsidePairs/(int)B2(n-1),pairs/(int)B2(n));
  for(int q=0;q<=nb;q++){
   counts[n]+=q;lines(n-1,outsidePairs-q*B2(n-1),pairs-q*B2(n));counts[n]-=q;
  }
 }
 void rayParts(int left,int bound,int extras){
  if(!left){
   size_t old=rays.size();int g=W-extras;rays.resize(g,1);
   if(g>=K){
    area=B2(W)-B2(K);for(int v:rays)area-=B2(v);
    counts.assign(g+1,0);counts[K]=1;
    lines(min(K,U+1),(int)B2(U),area);
   }
   rays.resize(old);return;
  }
  for(int t=min(left,bound);t>=1;t--){rays.push_back(t+1);rayParts(left-t,t,extras);rays.pop_back();}
 }
 void go(int start){
  int Wmax=max({2*U+1,2*U+(int)B2(U),U+2});for(W=max(start,U+3);W<=Wmax;W++){
   K=W-U;for(int ex=0;ex<=min(U,W-2);ex++)rayParts(ex,ex,ex);
  }
 }
};
int main(int argc,char**argv){int a=argc>1?atoi(argv[1]):6,b=argc>2?atoi(argv[2]):8,minW=argc>3?atoi(argv[3]):25;
 for(int U=a;U<=b;U++){Nearly z;z.U=U;z.go(minW);
 cout<<"U="<<U<<" complementos de inventarios "<<z.considered<<" viables por sombras "<<z.accepted<<" con segunda ronda "<<z.regular<<endl;}}
