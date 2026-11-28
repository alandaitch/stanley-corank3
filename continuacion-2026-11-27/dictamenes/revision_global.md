# Auditoría independiente de la reducción finita para D

Esta auditoría corresponde al algoritmo original, con ofertas sin comprimir.
Revisé el criterio mixto y las cotas para cubrir sus posibles faltantes.
El archivo `verificador_global.cpp` emplea únicamente enteros.
El registro asociado reporta cero clases pendientes.

## Qué verifiqué

Fijemos un par de niveles \(j,i=j+1\) con \(R_i>k\).
Sea \(B=\beta_i\) y definamos \(H=\lceil R_i/k\rceil-1\).
Entonces \(Hk<R_i\le(H+1)k\).
Escribimos \(q_h=\max\{l:R_l\ge hk\}\) para \(1\le h\le H\).
Todos estos máximos son al menos i.
El inicio tiene suficientes filas de bloque por \(K\ge J+2\).

Para \(t=2,\ldots,H+1\), la contabilidad inductiva usa \(q_1- q_{t-1}\) reservas de bloque previas.
Las reservas iniciales son exactas y estrictamente menores que k.
Las rondas regulares anteriores retiraron \((t-1)+\sum_{h<t}q_h\) filas.
Esta cuenta vale mientras las rondas anteriores siguen el prefijo teórico.
El presupuesto
\[
 M=H+q_1+\sum_{h<H}q_h+i+1
\]
deja \(i+1+(H+1-t)+\sum_{h=t-1}^{H-1}q_h\) filas de bloque en la ronda t.
Para \(t<H+1\), alcanzan para revisar el nivel siguiente al último prefijo pagable.
Ello prueba inductivamente que el prefijo coincide con \(q_t\).
En la última ronda alcanzan hasta el índice i, incluido el cero.
Si i agota exactamente su saldo, cualquier salida posterior carece de resto positivo.

Si \(K\ge M\), cada salida simultánea relevante tiene ambas ofertas en el bloque.
Su diferencia de necesidades todavía vale \(\beta_j>0\).
Para satisfacer varios pares en una ronda, asignamos el prefijo cubierto sus propias filas.
Los pares restantes usan los intervalos disjuntos del criterio habitual.
Estos intervalos quedan estrictamente debajo de k, evitando toda colisión con el prefijo.
Una oferta impagable de resto positivo existe por la identidad de área y (S2).

Si \(J+2<M\), buscamos cotas de vida del nivel i.
Sea \(c_0=B-J+i\).
La condición suficiente es tener menos de \(c_0\) rondas previas de escalera.
Cada ronda considerada fue regular para i.
De existir \(c_0\) de ellas, el pago total sería al menos
\[
 k+F(c_0),\qquad F(c)=c+(i+1)\binom c2.
\]
Esta cota sigue separando las filas ya retiradas entre rondas sucesivas de escalera.
También se necesitarían al menos \(1+c_0\) rondas regulares.
Antes de su ronda número \(h+1\), fueron retiradas hasta \(h(q_1+1)+J-i\) filas.
Las primeras suman retiros regulares. Las restantes son reservas previas.
La fila libre i mide entonces al menos \(\max(1,k-\max(0,h(q_1+1)-1))\).
Esto resulta tomando las filas retiradas en las posiciones mayores del tablero original.
Su suma para \(h=0,\ldots,c_0\) es la segunda cota G.
Cualquier cota superior a \(R_i\) imposibilita las \(c_0\) rondas.

## Cómo controlé las incidencias

Sobre k puntos, definimos \(P_B\) como máximo total con hasta \(\binom B2\) colisiones binarias.
Para minimizar colisiones con total M, las multiplicidades difieren a lo sumo uno.
Equilibrarlas reduce el conteo por intercambio de una unidad.
El mínimo también vale \(\sum_{h\ge1}(M-hk)^+\).
La identidad se comprueba dividiendo M por k con resto.

Si \(q_h=l\ge i\), hay \(s=\beta_l\le B\) rectas relevantes.
Sus puntos exteriores aportan al menos \(hk+ls\) incidencias.
Cada par de rectas comparte a lo sumo un punto.
Recortemos incidencias hasta \(M=hk+ls\), conservando el presupuesto \(\binom s2\).
Para inflar s, aumentemos uno las l multiplicidades menores.
Es posible porque \(l\le J<k\).
El incremento de colisiones es a lo sumo \(lM/k\).
Cauchy da \(M(M-k)\le ks(s-1)\) con el presupuesto original.
Como \(ls\le M-k\), el incremento es a lo sumo \(s-1\).
Esto deja \(hk+l(s+1)\) incidencias dentro del presupuesto \(\binom{s+1}2\).
Iterando hasta B obtenemos \(hk+lB\le P_B\).
El mismo razonamiento para \(h=1\) da \(q_1\le(B-1)/2\) contando pares directamente.
En efecto, la unión de las s rectas exige \(R_l-k\le\binom s2-ls\).
Por consiguiente \(Q_h=\min(\lfloor(B-1)/2\rfloor,\lfloor(P_B-hk)/B\rfloor)\) acota \(q_h\).
También \(R_i+iB\le P_B\), usando las B rectas originales de ese nivel.

## Alcance del recorte

Tenemos \(\sum_{h=1}^H q_h\le(B-1)/2\) por el presupuesto de colisiones entero.
Para \(H\ge2\) también \(q_1\le(B-1)/H\).
En efecto, \(\sum_{h=1}^{H-1}(P_B-hk)\ge H(P_B-k)/2\), usando \(P_B\ge Hk\).
Si \(B\le J\), vale \(k\ge B\) y \(B-1\ge H(H-1)\).
Sustituyendo en M resulta \(M\le B+2\) para \(H\ge2\).
Concretamente, basta \((B-1)(H-2)/(2H)\ge H-2\).
Para \(H=2\) es inmediata; para \(H\ge3\) sigue de \(B-1\ge H(H-1)\).
Cuando \(H=1\) hay \(M=q_1+i+2\le B+1\).

Si H vale uno y falla el bloque, \(q_1\ge d=J-j\).
Entonces \(B\ge2d+1\) y \(c_0\ge B/2+1\).
De \(R_i\le2k\) resulta \(R_i-k\le dB/2\le B^2/4<F(c_0)\).
Descartamos también \(B\ge3d\): entonces \(c_0=B-d+1>2B/3\).
En ese caso \(F(c_0)>dB\ge R_i\).

Para lo restante, \(B>J\), \(B<3d\), \(H\ge2\), \(M>J+2\).
Restar H términos mayores o iguales a i muestra
\[
 q_1+\sum_{h<H}q_h\le 2\sum_{h=1}^H q_h-Hi\le B-1-Hi.
\]
De M se deduce \(c_0\ge H(i-1)+3\).
Por las dos cotas anteriores para los q también resulta
\[
 c_0-1>(B-1)(1/2-1/H)-(H-1).
\]
Como \(k>B/3\) y \(P_B\ge Hk\), tenemos \(B-1\ge H(H-1)/3\).
Para \(H\ge16\), la desigualdad anterior da \(c_0-1>(B-1)/4\).
Entonces \(F(c_0)>3(B-1)^2/32\ge B(B-1)/16\ge R_i-k\).
La última cota usa \(R_i-k\le P_B-k\le B(B-1)/H\).

Queda \(2\le H\le15\).
Con \(c_0<2H\), necesariamente \(H\ge3\), porque \(c_0\ge H(i-1)+3\).
La desigualdad para \(c_0-1\) da \(B-1<(3H-2)/(1/2-1/H)\).
En los trece enteros desde 3 hasta 15, ese cociente nunca supera 100.
Luego \(B\le101\) y \(k<dB<B^2\).
Con \(c_0\ge2H\), la segunda cota de vida exige
\[
 (H+1)k\ge(2H+1)k+2H-(q_1+1)H(2H+1).
\]
Además \(q_1^2<k\), pues \((k+q_1B)q_1B\le k B(B-1)\).
Se sigue \(k\le(2H+1)(q_1+1)-2<(2H+2)^2\le1024\).
Así se obtienen todos los bucles finitos del verificador independiente.

## Qué chequea el código

Para cada entrada, sustituyo \(q_h\) por \(Q_h\) en M.
El fallo exige \(J\le J^*=\min(B-1,k-1,M-3)\).
Pruebo la vida con \(c=\max(B-J^*+i,H(i-1)+3)\le c_0\).
Uso \(U=\min((H+1)k,P_B-iB,(J^*+1-i)B)\ge R_i\).
La ejecución descarta el caso si \(U\le Hk\).
En las entradas restantes, siempre resulta \(\max(k+F(c),G(1+c))>U\).
La suma G se calcula explícitamente y usa \(Q_1\) como cota superior.
El máximo \(P_B\) se calcula llenando las k multiplicidades por capas.
Los enteros intermedios de mayor tamaño usan 64 bits.
El programa comprobó 352.438.901 clases y no dejó ninguna pendiente.
