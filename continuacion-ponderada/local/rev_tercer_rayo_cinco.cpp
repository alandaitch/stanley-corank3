// Reconstruye histogramas de las 226 macrotuplas por pareo y ejecuta otro D doble prima.
#define main otro_experimento
#include "rev_tablero_rayos.cpp"
#undef main
#include <fstream>
struct Sweep{
 int W,r,B,largeRays,H,k,cap,upper,low,shadow;
 vector<int> rays,lines;
 long long raycount=0,longsets=0,complete=0,checked=0,errors=0;
 int peak=0;
 void longs(int l,int rest,int area,int testShadow,int occupied){
  if(area<0||testShadow>shadow||occupied>upper)return;
  if(l==4){
   longsets++;
   for(int q=0;q*6<=area && testShadow+3*q<=shadow;q++){
    int rx=area-6*q,offset=occupied+q+rx;
    int mint=max(0,(offset-upper+1)/2),maxt=min({rx/3,shadow-testShadow-3*q,(offset-low)/2});
    for(int t=mint;t<=maxt;t++){
      lines[2]=rx-3*t;lines[3]=t;lines[4]=q;complete++;
      if(permitted(rays,lines))checked++;
      auto z=run(rays,lines);peak=max(peak,z.rounds);
      if(z.mode){errors++;if(errors<3){
       cerr<<"cuenta "<<W<<" "<<r<<" "<<B<<" "<<largeRays<<" "<<H<<" rayos";for(int a:rays)cerr<<" "<<a;
       cerr<<" hist";for(int i=2;i<=H;i++)cerr<<" "<<lines[i];cerr<<" modo "<<z.mode<<endl;
      }}
    }
   }
   return;
  }
  int ub=min(rest/(l-4),area/(int)B2(l));
  for(int n=0;n<=ub;n++){
   lines[l]+=(n>0);longs(l-1,rest-n*(l-4),area-n*B2(l),testShadow+n*B2(l-1),occupied+n);
  }
  lines[l]-=ub;
 }
 void shape(){
  if((int)rays.size()<H)return;
  raycount++;int area=B2(W);for(int a:rays)area-=B2(a);
  low=max({W-H+1,r*B,(r-1)*(H-1)+1});
  // Suficiencia por la amortización estándar, menos la igualdad en que ya basta.
  upper=k/2+B2(H-2)+(H-2)*(B-1)-1;
  shadow=B2(W-H);for(int i=0;i<(int)rays.size();i++)shadow-=B2(rays[i]-(i<H));
  lines.assign(rays.size()+1,0);lines[H]=1;
  int rem=cap-((H<r)?H-4:0);if(rem<0)return;
  // Se reserva siempre una exterior máxima H, incluyéndola en T si H<r.
  longs(min(H,W-H+1),rem,area-B2(H),0,1);
 }
 void small(int rest,int maxi){
  if(!rest){shape();return;}
  for(int a=1;a<=min(rest,maxi);a++){rays.push_back(a);small(rest-a,a);rays.pop_back();}
 }
 void doOne(){
  k=W-r;int fifth=min(largeRays-3,(W-max(H,r)-B-1)/5);
  cap=B+5*fifth-r-B-largeRays+10+(H<r?r-4:0);
  rays={r,B};rays.insert(rays.end(),largeRays-2,5);
  small(W-r-B-5*(largeRays-2),4);
 }
};
int main(int argc,char**argv){
 assert(argc==2);ifstream in(argv[1]);assert(in);Sweep z;int n=0;
 while(in>>z.W>>z.r>>z.B>>z.largeRays>>z.H){n++;z.doOne();}
 cout<<"Macros "<<n<<" rayos completos "<<z.raycount<<" multisets largos "<<z.longsets
     <<" inventarios de pares/triples/cuádruples "<<z.complete<<" con todas sombras "<<z.checked
     <<" D ejecutados "<<z.complete<<" máximo rondas "<<z.peak<<" fallas "<<z.errors<<endl;
 return z.errors!=0;
}
