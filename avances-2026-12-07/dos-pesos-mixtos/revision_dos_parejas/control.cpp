// Controles: la busqueda distingue, y las hipotesis se usan.
#include "marco.h"
int main(){ inicia();
  for(int K=0;K<=4;K++){ long long con=0,sin=0,id=0,idm=0;
    sucesiones(K,{0,2,4,6,8},[&](const V&s){ Origen S; S.N=s.size(); memset(S.par,0,sizeof S.par); for(int i=0;i<S.N;i++) S.s[i+1]=s[i];
      auto l=[&](int r){ return find(s.begin(),s.end(),r)-s.begin(); };
      bool h=max(l(1),l(3))<min(l(5),l(7))||max(l(5),l(7))<min(l(1),l(3)); if(!h){ id++; idm+=!hayCont(S); }
      for(int j=1;j<S.N;j++) if(parejaBuena(s[j-1],s[j])){ S.par[j]=true; if(hayCont(S)){ con++; sin+=!partible(S,j); } S.par[j]=false; } });
    printf("K=%d una pareja, con continuacion: %lld; sin pareja partible: %lld\n",K,con,sin);
    printf("K=%d sucesiones sin la hipotesis del Lema Id: %lld; sin continuacion: %lld\n",K,id,idm); }
}
