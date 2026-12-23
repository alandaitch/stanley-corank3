// Lista de origenes con K letras de mas y su respuesta por rangos, para literal.py. lista K PASO
#include "marco.h"
int main(int, char** v) { inicia(); Buscador B; Enumera E; long n = 0, p = atol(v[2]);
  E.corre(atoi(v[1]), 0, 99, [&](Origen& o) { if (n++ % p == 0) printf("%s %d\n", o.txt().c_str(), B.tiene(o) ? 1 : 0); }); }
