// cerradas.cpp - Cuenta cerradas y fallas del tipo L, con p anterior a h.
// Uso: cerradas c parejas genericas filtro mod res [archivo]
#include "ventanas.h"
#include <ctime>
int main(int ac, char** av) {
  inicia(); int c=atoi(av[1]), np=atoi(av[2]), ge=atoi(av[3]), fi=atoi(av[4]), mod=atoi(av[5]), res=atoi(av[6]);
  FILE* f = ac>7 ? fopen(av[7],"w") : 0; Cadena K; long nv=0, tot=0, evs=0, cer=0, fal=0, sinf=0, idx=0;
  auto fn = [&](const Ven& w, const int* C, int nb) {
    evs++; Origen O; int lista[18]; armaOrigen(C,nb,w.L,O,lista); K.prepara(O,lista);
    bool k = K.cadena(40);
    if (k) { if ((evs&63)==0 && !certificado(C,nb,K)) { puts("CERTIFICADO MALO"); exit(1); } return; }
    cer++; if (K.continuacion()) fal++;
    if (f) escribe(f,w,C,nb);
  };
  ventanas(c,np,ge,[&](const Ven& w){ tot++; if (idx++%mod!=res) return; nv++; K.ventana(w.L,palB(w),palE(w)); disposiciones(w,fi,fn); });
  printf("c=%d parejas=%d genericas=%d filtro=%d parte %d/%d: ventanas %ld de %ld, evaluadas %ld, cerradas %ld, fallas %ld, metodo B %ld, seg %.1f\n",c,np,ge,fi,res,mod,nv,tot,evs,cer,fal,K.usoR,clock()/(double)CLOCKS_PER_SEC);
}
