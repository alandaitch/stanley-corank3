// esqueleto.cpp - Toda disposicion (dentro y fuera del regimen) de los esqueletos de tipo L.
#include "ventanas.h"
int main() {
  inicia(); Cadena K;
  for (int c=9;c<=10;c++) { long nv=0,ev=0,cer=0,fuera=0,sin=0; int L=c-2; Ven w; w.c=c; w.L=L; w.npar=0;
    for (w.u=0; w.u<L; w.u++) for (w.v=w.u+1; w.v<L; w.v++) for (w.x=w.v+1; w.x<L; w.x++) for (w.y=w.x+1; w.y<L; w.y++)
    for (w.h=w.y+1; w.h<L; w.h++) for (w.p=0; w.p<w.h; w.p++) for (w.r=w.h+1; w.r<L; w.r++) for (w.s=w.r+1; w.s<L; w.s++) {
      if (__builtin_popcount(1<<w.u|1<<w.v|1<<w.x|1<<w.y|1<<w.p|1<<w.h|1<<w.r|1<<w.s)!=L) continue;
      nv++; K.ventana(L,palB(w),palE(w)); int l[18]; for (int i=0;i<L;i++) l[i]=i;
      do { int C[17], q[17], li[18]; for (int i=0;i<L;i++) { C[i]=1<<l[i]; q[l[i]]=i; }
        Origen O; armaOrigen(C,L,L,O,li); K.prepara(O,li); ev++;
        int a=std::min(q[w.p],q[w.h]), b=std::max(q[w.p],q[w.h]); bool reg = a<q[w.r]&&q[w.r]<b&&a<q[w.s]&&q[w.s]<b;
        bool k=K.cadena(40); if (!k) cer++; if (!k && !reg) fuera++; if (k && reg) sin++;
      } while (std::next_permutation(l,l+L)); }
    printf("esqueletos tipo L c=%d: ventanas %ld, disposiciones %ld, cerradas %ld, cerradas fuera del regimen %ld, del regimen con cadena %ld\n",c,nv,ev,cer,fuera,sin); }
}
