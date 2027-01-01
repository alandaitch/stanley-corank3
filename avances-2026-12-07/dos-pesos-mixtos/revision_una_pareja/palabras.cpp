// Palabras de cada estructura minima: cortes fijos, segmentos en todo orden. Uso: palabras E LISTA SALIDA [TODAS]
#include "datos.h"
#include <cstring>
int main(int c,char**v){ int e=atoi(v[1]); Esq E=esquema(e); FILE*f=fopen(v[2],"r"); char l[256]; std::set<W> S; long bruto=0,est=0;
  while(fgets(l,256,f)){ est++; std::vector<std::string> t; for(char*p=strtok(l,"\n");p;p=0){ std::string s=p,u; for(char ch:s+"|"){ if(ch=='|'){t.push_back(u);u="";} else u+=ch; } }
    std::vector<std::string> bl(t.begin()+1,t.end()); std::function<void(int,W,int)> rec=[&](int k,W w,int z){ if(k==E.K){ bruto++; norma(w); S.insert(w); return; }
      std::string s=bl[k]; std::sort(s.begin(),s.end()); do{ W a=w; for(char ch:s)a.s[a.n++]=ch-'0'; int zz=z; if(E.cs[k]==2)a.par|=1u<<a.n; for(int i=0;i<E.cs[k];i++)a.s[a.n++]=t[0][zz++]-'0'; rec(k+1,a,zz);}while(std::next_permutation(s.begin(),s.end())); };
    W w; w.n=0;w.par=0; rec(0,w,0); }
  long co=0,mi=0; std::map<int,long> m; FILE*g=fopen(v[3],"w"); FILE*h=c>4?fopen(v[4],"w"):0; for(auto&w:S){ if(h)fprintf(h,"%s\n",txt(w).c_str()); if(cont(w))co++; if(minimo(w)){mi++;m[w.n-4]++;fprintf(g,"%s\n",txt(w).c_str());} }
  printf("esquema %d: estructuras=%ld palabras_con_repeticion=%ld palabras=%zu con_continuacion=%ld minimos=%ld:",e,est,bruto,S.size(),co,mi); for(auto&p:m)printf(" k%d=%ld",p.first,p.second); puts(""); }
