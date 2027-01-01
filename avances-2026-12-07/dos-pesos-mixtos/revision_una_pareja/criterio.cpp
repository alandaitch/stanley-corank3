// "S tiene continuacion" contra "forma 0 en algun orden, o dato de 1,3,5,7 en S o en S^R".
#include "datos.h"
struct Cu{ long n=0,co=0,f0a=0,f0t=0,mal=0,datosin=0,solo[8]={0},con[8]={0},uno=0;
 void ver(const W&w){ n++; bool c=cont(w); co+=c; int a=0,t=0; for(auto&r:reducciones(w))if(!r.par){t++;a+=cont(r);} bool fa=a>0,ft=a==t; f0a+=fa; f0t+=ft;
  W r=inversa(w); int m=0; for(int e:{1,3,5,7}){ if(dato(w,e))m|=1<<e; if(dato(r,e))m|=1<<e; } if(m&&!c)datosin++; if(c!=(fa||m)){mal++; if(mal<5)printf("FALLA %s cont=%d f0=%d m=%d\n",txt(w).c_str(),c,fa,m);}
  if(c&&!ft&&!m)uno++; // la forma 0 en los dos ordenes, como dice N1
  if(c&&!fa){ for(int e:{1,3,5,7}){ if(m>>e&1)con[e]++; if(m==1<<e)solo[e]++; } } }
 void pr(const char*s){ printf("%s: palabras=%ld cont=%ld forma0_algun=%ld forma0_todos=%ld fallas=%ld dato_sin_cont=%ld fallas_f0_dos_ordenes=%ld | sin forma 0: con dato 1:%ld 3:%ld 5:%ld 7:%ld; solo 1:%ld 3:%ld 5:%ld 7:%ld\n",s,n,co,f0a,f0t,mal,datosin,uno,con[1],con[3],con[5],con[7],solo[1],solo[3],solo[5],solo[7]); fflush(stdout);} };
int main(int c,char**v){ int K=atoi(v[1]); for(int k=0;k<=K;k++){ Cu q; palabras(k,[&](const W&w){q.ver(w);}); q.pr(("k="+std::to_string(k)+" exhaustivo").c_str()); }
  std::mt19937 g(11); int M=atoi(v[2]); for(int k=K+1;k<=5;k++){ Cu q; for(int i=0;i<M;i++)q.ver(azar(k,g)); q.pr(("k="+std::to_string(k)+" azar").c_str()); }
  // dirigida: palabras con continuacion sin forma 0 en ningun orden
  for(int k=4;k<=5;k++){ Cu q; long t=0; while(q.n<M/10&&t<20000000){ W w=azar(k,g); t++; if(!cont(w))continue; bool a=false; for(auto&r:reducciones(w))if(!r.par&&cont(r))a=true; if(!a)q.ver(w);} q.pr(("k="+std::to_string(k)+" dirigida").c_str()); } }
