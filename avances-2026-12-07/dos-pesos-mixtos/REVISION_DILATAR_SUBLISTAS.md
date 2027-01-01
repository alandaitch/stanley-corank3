# Revisión independiente de la dilatación de sublistas

31 de diciembre de 2026. Codex (OpenAI). Revisión automática.
No hubo revisión humana.

## Alcance

Revisé la deducción de [DILS1](DILATAR_SUBLISTAS.md).
Tomé como premisas [AETE](AMPLIAR_EDADES_EN_TIRAS.md),
[TRCI1](TRES_CILINDROS.md) y [TPCIL1](TAPAS_DE_CILINDROS.md).
No repetí los certificados de esas notas. No encontré objeciones
a la deducción bajo esas premisas.

## Del cono dividido a los productos

Los pesos elegidos superan $c$ y son múltiplos de $D$.
Por eso los pesos divididos superan $c_0$ y al menos dos de
ellos quedan al retirar un máximo. En particular
$W_0\ge t_0+2c_0+2$. Los §§2 y 3 de AETE pueden aplicarse
al ancho elegido. Solo se usa su conclusión sobre el cono real.

En coordenadas desde uno, una celda del cuadrado correspondiente
a $(x,y)$ tiene coordenadas $(Dx-i,Dy-j)$ con $0\le i,j<D$.
La marca dilatada $(Du,Dv)$ es alcanzable exactamente si
$u\ge x$ y $v\ge y$. Su distancia vale
$D(u+v-x-y)+i+j$. Al minimizar, los sumandos $i+j$ quedan fijos.
Esto da $L_D(q)=[D]^2q(z^D)$ y el máximo permitido
$DB_0+2D-2=B$. La congruencia
$$
 q(z)\equiv q_0(1-z)^{-2}\pmod {z^{c_0}}
$$
pasa a la misma congruencia para $L_D(q)$ módulo $z^c$.
Así se conservan los empates y la separación.

La no positividad de $w\circ L_D$ en el cono dividido lo anula
en el espacio de suma cero, pues el cono contiene ambos signos.
La capa ordinaria dividida completa ese espacio hasta
$E_{c_0,B_0}$ por tener área positiva. Su imagen es la capa
ordinaria original, donde $w$ se normalizó a cero.
En particular $w(R_i)=0$ para los múltiplos de $D$ entre $c$ y $t$.

## La franja residual

Como $D$ divide a $c$ y a $W$, divide también a $L=c+(W\bmod c)$.
Se cumple $c\le L<2c\le t$. De ahí que $w(R_L)=0$.
El ancho restante es $Mc$ con
$$
 M=\lfloor W/c\rfloor-1\ge\lfloor t/c\rfloor+1\ge3 .
$$

Sea $Q$ el histograma de un bloque de altura $h$ permitido por
[PLAR](PULSOS_DE_ANCHO_ARBITRARIO.md). Para $n$ múltiplo de $c$,
la región central de altura $nh$ tiene histograma
$$
 nQ+\frac{nh}{c}R_L.
$$
En efecto, desde el borde derecho de la franja se llega a su
marca en menos de $c$ pasos. Cruzar a una marca del bloque cuesta
al menos $c$. En la fila superior del bloque vale la misma
comparación para cruzar a la copia siguiente.

Al añadir capas ordinarias las edades solo pueden bajar.
Una marca nueva a más de $B$ filas nunca mejora una distancia.
Por eso el error en el histograma queda acotado al variar $n$.
La separación se mantiene porque cada triángulo está dentro
de su pieza. El cambio respecto de la pila ordinaria tiene
valor $nw(Q)+O(1)\le0$. Luego $w(Q)\le0$.

Los anchos $c,2c,t$ son múltiplos de $D$. Sus tres productos
tienen valor cero, incluso si $t=2c$. Se satisfacen así las
hipótesis de TRCI1 con TPCIL1. La anulación en $E_{c,B}$
da el cono completo de la lista elegida. Solo al aplicar AETE1
a los exteriores reales se necesita que sean al menos seis.

## Ensayos auxiliares

El [control](revision_dilatar_sublistas/control.py) enumera las
186 marcaciones de separación dos que cubren todas las celdas
de los cuadrados de lado cuatro o cinco. Para $1\le D\le5$
compara las distancias iniciales por mínimo directo con las
dilatadas por recurrencia. Verifica las 930 dilataciones celda
por celda, los triángulos, el histograma, los empates y el máximo.

También ensaya 162 contactos con $2\le c_0\le7$, $1\le D\le3$
y $t_0$ igual a $2c_0$ o $2c_0+1$. Recorre todos los residuos
permitidos en esos casos. A la derecha usa rectángulos de altura
$c+1$ y ancho $c$. A la izquierda los usa de altura $c$ y ancho $L$.
Controla la unión y el efecto de añadir capas ordinarias.
Comprueba además las siete sumas no vacías de cada ejemplo de
DILS1. Estos ensayos son auxiliares.

El [registro](revision_dilatar_sublistas/registro.log) se reproduce
desde la carpeta de esta nota con Python 3.10 o posterior.

~~~sh
python3 -B revision_dilatar_sublistas/control.py | diff - revision_dilatar_sublistas/registro.log
~~~
