// Fuerza bruta: toda palabra con una pareja y k letras de mas.
#include "base.h"
int main(int c,char**v){ int K0=atoi(v[1]),K1=atoi(v[2]); FILE*f=c>3?fopen(v[3],"w"):0; long tot=0;
  for(int k=K0;k<=K1;k++){ long n=0,co=0,mi=0,re[3]={0,0,0}; palabras(k,[&](const W&w){ n++; if(!cont(w))return; co++; for(auto&r:reducciones(w))if(cont(r))return; mi++; re[regimen(w)]++; if(f)fprintf(f,"%s\n",txt(w).c_str()); });
    tot+=mi; printf("k=%d palabras=%ld con_continuacion=%ld minimos=%ld fuera=%ld a<b=%ld b<a=%ld\n",k,n,co,mi,re[0],re[1],re[2]); fflush(stdout);} printf("total %ld\n",tot); }
