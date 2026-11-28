# Un cono abierto impide una base fija con extremos prescritos

Consideremos el plano de Fano con rectas $013,024,056,125,146,236,345$.
Prescribamos la base $012$ para el pegado cúbico con extremos señalados.
Denotemos los pesos de $3,4,5,6$ por $a,b,c,d$. Pongamos $W=a+b+c+d$.

**Proposición.** La elección $(a,b,c,d)=(1,4,2,4)$ impide la compatibilidad.
La imposibilidad persiste en un cono abierto alrededor de ese rayo.
Los pesos de la base pueden ser arbitrarios.
La proposición se refiere exclusivamente a esta base y estos extremos prescritos.

**Prueba.** El núcleo es la suma directa de la recta $345$ y la clase $6$.
Por tanto su tipo vale dos, y su volumen vale $d(ab+ac+bc)$.
En efecto, cada base del núcleo contiene $6$ y dos puntos distintos de $345$.
En la referencia elegida, el volumen requerido vale 56.
Toda realización pura necesitaría dos cajas, con lados positivos que suman $W=11$.

Escribamos $(X,Y,Z)$ para sus anchos en los ejes de $0,1,2$.
Las tres escaleras tienen respectivamente composiciones
$$(a,c+d,b),\qquad(a,b+d,c),\qquad(b,a+d,c).$$
Los extremos provienen de las rectas por cada par de puntos prescritos.
Las composiciones, con las coordenadas respectivas, exigen
$$
 \begin{aligned}
 &Y\le a\text{ o } Z\le b,\qquad
 X\le a\text{ o } Z\le c,\qquad
 X\le b\text{ o } Y\le c,\\
 &X\le W-c,\quad Y\le W-b,\quad Z\le W-a.
 \end{aligned}
$$
Estas condiciones se obtienen directamente de los dos cortes de cada escalera.

Admitamos incluso lados reales no negativos.
En el punto de referencia, repartir las tres disyunciones produce ocho prismas rectangulares.
Descartando prismas sin puntos de suma 11, y aquellos contenidos en otro,
quedan sólo cuatro prismas, dados por sus máximos coordenados:
$$A=(1,1,10),\quad B=(9,2,2),\quad C=(1,7,4),\quad D=(4,7,2).$$
Una caja con anchos en cada prisma tiene volumen máximo respectivo $9,28,24,40$.
Para verlo sustituyamos la coordenada mayor por once menos las otras dos.
El producto crece con cada coordenada menor hasta su tope.
Por ejemplo, para $D$ resulta $xt(11-x-t)$ con $x\le4,t\le2$.

Dos cajas del mismo prisma $A,B,C$ ocupan como máximo el volumen del prisma correspondiente.
Esos volúmenes son $10,36,28$.
Una pareja que incluye $A$ ocupa a lo sumo $9+40=49$.
La pareja $B,C$ ocupa a lo sumo $28+24=52$.

Para $D,D$, el prisma completo tiene volumen 56.
Cada punto de cualquier caja cumple $x+y+z\le11$.
El vértice superior del prisma tiene suma 13.
El corte $x+y+z>11$ elimina allí un tetraedro de volumen $2^3/6$.
Por tanto la unión ocupa a lo sumo $164/3$.

Para $B,D$, escribamos los anchos $(11-v-z,v,z)$ y $(x,11-x-t,t)$.
Se tiene $v,z,t\le2$, $x\le4$, $11-v-z\ge7$ y $11-x-t\ge5$.
La intersección tiene volumen $xv\min(z,t)\ge xvzt/2$.
Luego la contribución del primer prisma, descontando la intersección, es a lo sumo
$$vz(11-v-z-xt/2)\le 28-2xt.$$
Para la desigualdad elevamos $v,z$ hasta dos.
Ambas derivadas parciales tienen signo positivo, usando $xt/2\le4$.
Sumando el segundo volumen quedan $28+xt(9-x-t)$.
La expresión crece con $t\le2$, pues $9-x-2t\ge1$.
En $t=2$ vale a lo sumo $28+49/2=52,5$, por el máximo de $x(7-x)$.

Para $C,D$, escribamos las ternas $(u,11-u-z,z)$ y $(x,11-x-t,t)$.
Tenemos $u\le1,z\le4,x\ge2,t\le2$.
Además $z\ge3$, pues $11-u-z\le7$.
Ambas segundas coordenadas son al menos cinco.
Entonces la intersección tiene volumen al menos $5ut$.
La primera caja tras la resta contribuye a lo sumo
$$uz(11-u-z)-5ut\le 4u(7-u)-5ut\le24-5t.$$
Primero elevamos $z$ hasta cuatro. Después elevamos $u$ hasta uno.
Las derivadas son positivas bajo los topes indicados.
La unión aporta entonces hasta $24+t(x(11-x-t)-5)$.
Ese valor crece con $x\le4$. En $x=4$ resulta $24+t(23-4t)\le54$.

Así todo par real da volumen a lo sumo $164/3<56$.
La imposibilidad persiste localmente.
De lo contrario, habría parámetros convergentes al de referencia y parejas exitosas correspondientes.
Los lados serían acotados por la suma de pesos.
Una subsucesión convergería a una pareja real en el punto de referencia.
Las disyunciones son cerradas y el volumen de la unión es continuo.
Llegaríamos a una pareja factible de volumen 56, contradicción.
La homogeneidad de las restricciones y del volumen amplía el entorno a un cono. ∎

cono_fano_base.cpp verifica independientemente la cota real alternativa 55 mediante subdivisión racional.
El certificado completo usa 1.615 nodos.
