# Dividir las franjas de una escalera entre dos ejes

Sea $p$ una clase de peso variable $a$ con núcleo $Q$ de rango tres.
Su contracción $P$ tiene grupos ordenados de pesos $g_i$, con suma $W$.
La escalera usual tiene en la banda $s_{i-1}\le z<s_i$ el ancho $W-s_i$.
Aquí $s_i=g_1+\cdots+g_i$.
Escribimos $H_P$ para el polinomio del dual de esa contracción.

Escojamos enteros $0\le b_i\le g_i$.
En la banda $i$, pongamos $A_i=\sum_{j>i}b_j$ y $B_i=\sum_{j>i}(g_j-b_j)$.
Formemos dos diagramas planos $E_1,E_2$ con anchos $A_i,B_i$ sobre esas mismas bandas.
Son ideales pues ambos anchos decrecen débilmente.
Sus cilindros infinitos $C_1,C_2$ apuntan respectivamente en los ejes $x$ e $y$.
Así, en cada altura $z$, su unión permite $y<A_i$ o $x<B_i$.

**Lema.** Se cumple $(1-t)H_{C_1\cup C_2}=H_P$ para toda elección de los $b_i$.

**Prueba.** En altura $z$, la región ausente es exactamente el cuadrante $x\ge B_i,y\ge A_i$.
El numerador de esa sección con denominador $(1-t)^2$ vale $1-t^{A_i+B_i}$.
Como $A_i+B_i=W-s_i$, al sumar se recuperan exactamente las filas de la escalera original. □

Marquemos subconjuntos $U_1,U_2$ en ambos diagramas.
En cada banda no vacía de cada diagrama exigimos su rincón superior derecho,
incluso cuando pertenece a una banda de igual ancho que la siguiente.
Para cada casilla $v$, sea $d(v)$ la distancia mínima a una marca dominante del mismo diagrama.

**Criterio.** Si las marcas satisfacen
$$
 \sum_{h=1}^2\sum_{v\in E_h} t^{d(v)}
   =\sum_{L\not\ni p}t^{w_L-2}H_{Q|L}(1/t),
$$
entonces existe un ideal puro para cada peso entero $a\ge1$ de $p$.
Todas las demás multiplicidades quedan fijas y pueden diferir.

**Prueba.** En cada marca $(u,z)$ construimos una caja con lados transversales $u+1,z+1$.
Su longitud longitudinal es $a+W-2-u-z$.
Es positiva, pues cada diagrama cabe en la escalera original de grado $W-2$.
La caja tiene grado maximal $a+W-3$.

En la banda $i$, su rincón marcado del primer diagrama tiene grado
$A_i-1+s_i-1=W-2-B_i$.
La caja correspondiente llega hasta la longitud longitudinal $a+B_i$.
Por tanto cubre todos los puntos de la banda que comparten ambos cilindros.
La misma cuenta en el segundo diagrama da longitud $a+A_i$.
Los solapes quedan íntegros en ambas orientaciones para todos los pesos positivos.
Esto permite restar separadamente las dos familias de colas recortadas.

En la fibra de $v$, la marca dominante de menor grado determina el último extremo.
El primer monomio perdido tiene grado $a+W-2-d(v)$.
En denominador $1-t$, las colas aportan por tanto $t^a T$, donde
$$T=H_P-(1-t)H_Q.$$
La igualdad resulta del histograma exigido y la identidad por rectas de MARCAS.md.
El lema da para el ideal finito $(1-t)H=H_P-t^a T$.
La eliminación y contracción ponderada identifica $H$ con el polinomio deseado.
Todas las cajas tienen el mismo grado maximal, lo cual demuestra pureza. □

El esquema de un solo eje corresponde a poner todos los $b_i$ iguales a cero.
Esta construcción permite dos orientaciones para cualquier peso positivo.
Sigue abierta la existencia de marcas para toda geometría y todo núcleo.

**Control.** dos_cilindros.py construye marcas y cuenta por separado todos los monomios.
Verifica cuatro ponderaciones de Fano y cuatro pesos centrales en cada una.
