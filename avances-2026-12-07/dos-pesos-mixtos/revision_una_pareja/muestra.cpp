// Palabras con su decision, para literal.py. k<=1 todas; k=2,3 al azar.
#include "base.h"
int main(){ for(int k=0;k<=1;k++)palabras(k,[](const W&w){printf("%s %d\n",txt(w).c_str(),(int)cont(w));}); std::mt19937 g(3); for(int k=2;k<=4;k++)for(int i=0;i<3000;i++){W w=azar(k,g);printf("%s %d\n",txt(w).c_str(),(int)cont(w));} }
