# Dos marcas por posición sin pedir divisibilidad por el peso común

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres cada recta tiene hasta tres puntos. Hay $n$ ordinarios de peso entero positivo común $w$ y $r\ge1$ marcas de pesos enteros positivos congruentes **entre sí** módulo $w$. Dividimos las masas por $w$ solo para hacer los cálculos. Sean $B$ y $M$ el mínimo y el máximo de las masas normalizadas de las marcas. Así $D=M-B$ es entero aunque $B$ no lo sea.

**Teorema.** Si
$$
 B\ge D+2,\qquad n\ge\max(22,(D+3)r),
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. No hay restricciones sobre los tres tipos de ternas con marcas ni sobre las ternas ordinarias. La prueba es a mano.

Por ejemplo, si $w=2$ y los pesos marcados son siete y nueve, se admiten $n\ge\max(22,4r)$ en cualquier geometría de ternas.

## 2. Prefijo y bloques

En las unidades de cálculo la ventana de un pivote de masa $b$ tiene longitud $b$. Al construir las losas todas las dimensiones se multiplican de nuevo por $w$. Las inclusiones se verifican en los cortes de las composiciones, no en una retícula supuesta de paso uno.

Con $r=1$ no usamos prefijo. El primer piso borra la marca y lleva todas sus parejas de ordinarios. Hay sitio por disjunción. Los pisos restantes solo llevan pares y unidades en la retícula ordinaria. La ventana es automática y la capacidad de §4 solo mejora al tomar $T=0$. Así se evita exigir una unidad en un prefijo cuando la marca usa todos los ordinarios en parejas. En adelante $r\ge2$.

Hacemos el balance de [POSICIONES_FIJAS](POSICIONES_FIJAS.md), con $T=r$ pivotes ordinarios, todas las marcas por peso no creciente y el resto de ordinarios salvo dos puntos finales. Para la marca de índice $i$, las $f_i$ ternas con dos ordinarios se pagan ahora con $u_i=\min(T-1,f_i)$ fusiones de la marca con una unidad en los primeros $u_i$ pisos y $f_i-u_i$ parejas de ordinarios en su propio piso. Las otras ternas se pagan como allí. La identidad por rectas usa los pesos originales enteros y no exige divisibilidad.

En los primeros $T$ pisos reservamos para cada marca de peso normalizado $a_i$ un intervalo de tamaño $a_i+1$. Primero va fusionado y después separado, en orden $a_i,1$. Al abrirse, el corte nuevo tiene testigo una unidad más adelante. En la región posterior, los cortes están en una misma progresión de paso uno en todos esos pisos. Se permiten fusiones de parejas ordinarias allí. En el último piso del prefijo todas las marcas están separadas. Al pasar al primer pivote de marca, ninguna parte anterior mide más que $M$, ni siquiera las parejas ordinarias. Así hay ventana de ancho $M$ sin condición de residuos en los nuevos cortes.

### Colocación en el piso de una marca

Usamos los bloques de [DOS_MARCAS_POR_POSICION](DOS_MARCAS_POR_POSICION.md). Una pareja fusionada de marcas ocupa su bloque. Las demás partes marcadas se agrupan de dos en dos sin fusionar, dejando incompleta la de menor masa si son impares. En cada bloque va la parte mayor primero. Ordenamos los bloques por masa de su primera parte, de mayor a menor. En empates se prefiere el bloque completo. Toda pareja fusionada mide al menos $2B\ge M+2$, y la parte de una marca con una posible unidad mide a lo sumo $M+1$. Por tanto el incompleto queda al final si existe.

Tras el pivote $i$ quedan $m=r-i$ marcas, en $l=\lceil m/2\rceil$ bloques. Fijamos los comienzos
$$
 s_j=2(M+1)(j-1),\qquad 1\le j\le l.
$$
Cada bloque antes del último lleva exactamente dos marcas. La masa de ese bloque es congruente a $2M$ módulo uno, incluso al agregar unidades. Por tanto el hueco hasta el comienzo siguiente mide un entero entre cero y $2(D+1)$.

En el piso de marca se usaron $d'$ unidades dentro de partes marcadas. Como en [POSICIONES_PAREJAS, §2](POSICIONES_PAREJAS.md), si $d_i$ cuenta las ternas de esa marca con otra marca y un ordinario, tenemos $d'\le d_i\le r-1$ y $2f_i+d_i\le n$. Hay
$$
 U=n-T-d'-2(f_i-u_i)\ge T-2
$$
unidades sueltas. Para $f_i\ge T-1$ se usa la cota sobre $2f_i+d_i$. En el otro caso se usa $n\ge3r$. Si hay huecos, son a lo sumo $r-2=T-2$. Su masa total es a lo sumo $r(D+1)$ y al sumar $d'$ sigue siendo a lo sumo $n-T$. Podemos rellenar con las parejas ya pedidas y las unidades sueltas, aprovechando todas las parejas posibles y usando unidades para las paridades o hasta completar los huecos si se agotaron las parejas. El resto va al final del piso.

## 3. Control de los intervalos prohibidos

Pasamos al piso de la marca siguiente, de peso normalizado $b$. Como en POSICIONES_FIJAS, una parte anterior de longitud $h>b$ con inicio $x$ prohíbe los cortes nuevos en
$$
 (x,x+h-b).
$$
El criterio también basta, porque cualquier ventana fallida quedaría estrictamente dentro de una parte. Las partes ordinarias no prohíben nada por $b\ge2$.

**Pareja fusionada.** Sea la parte anterior de masa $h>b$ el bloque $j$. Los $j$ primeros bloques anteriores son parejas fusionadas, por la separación de masas. Cada uno de sus $2j$ miembros pesa al menos $h-b$. Al menos $2j-1$ de ellos sobreviven. Así hay al menos $j$ bloques nuevos con primera parte de masa al menos $h-b$. El nuevo de índice $j$ empieza en $s_j$ y cubre todo el intervalo prohibido.

**Parte con una marca.** Solo puede superar $b$ si mide $b+1$. En efecto, las masas de las marcas son congruentes módulo uno y a lo sumo $b$. El intervalo prohibido tiene entonces longitud uno. Examinamos el bloque $j$ que contiene esa parte.

- Si el bloque nuevo $j$ existe y la parte anterior era primera en el suyo, el comienzo común y la primera parte nueva de tamaño al menos $B$ bastan.
- Si la parte anterior era segunda, la primera también medía $b+1$, por el orden y la cota superior. El intervalo que hay que evitar es $(s_j+b+1,s_j+b+2)$. Si el bloque nuevo $j$ está completo, termina al menos en $s_j+2B\ge s_j+b+2$. Si tiene un corte interno, ese corte es $s_j$ más el peso de una marca y eventualmente una unidad. Su diferencia con $s_j+b+1$ es entera. No puede caer en el intervalo abierto.
- Si la parte anterior era segunda y el bloque nuevo $j$ está incompleto, es el último. Todos los cortes nuevos posteriores a su comienzo son $s_j$ más el peso de su única marca y un entero. Sirve la misma congruencia.
- Si falta el bloque nuevo $j$, el número anterior de marcas era $2j-1$ y la parte prohibitiva estaba sola en el último bloque. En el piso nuevo hay $2j-2$ marcas. Desde el final de sus bloques todos los cortes son congruentes a $s_j$ módulo uno. Los bloques nuevos terminan a más tardar en $s_j$ por la cota de sus anchos. No hay corte en $(s_j,s_j+1)$. Esto incluye $j=1$ sin marcas nuevas.

Así se satisfacen las ventanas sin exigir masas enteras en las unidades de cálculo. Al acabar los pivotes de marca solo quedan partes ordinarias de tamaño uno o dos y cortes enteros. La ventana de los pisos ordinarios del sufijo se comprueba como en POSICIONES_FIJAS.

## 4. Capacidad y alcance

Queda colocar las parejas de las $V$ ternas sin marcas. Se mantiene la cuenta de POSICIONES_FIJAS, §4, porque el prefijo reservó exactamente $r$ unidades por piso, con independencia de las fusiones. Sin usar la pareja del último piso, la capacidad es al menos
$$
 \frac{\binom n2-rT-n-1}{2}\ge \binom n2/3\ge V.
$$
En efecto $rT=r^2\le n^2/9$ y $n^2-21n-18\ge0$ desde $n=22$. En la primera y la última región se hacen las parejas solo entre las unidades libres. Como quedan al menos dos partes en cada piso, el balance por rectas, la ventana y la pureza de cada losa prueban el teorema. $\square$

La cota $B\ge D+2$ asegura que un bloque nuevo de dos marcas no termine dentro del intervalo prohibido por la segunda parte anterior. Si las marcas no tienen un residuo común, tampoco se puede garantizar que un corte interno quede fuera de ese intervalo solo porque las masas difieren en menos de una unidad.

[Revisión independiente](REVISION_RESIDUO_COMUN.md).
