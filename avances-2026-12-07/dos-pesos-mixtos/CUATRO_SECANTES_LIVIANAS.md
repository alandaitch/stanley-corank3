# Cuatro marcas con secantes que tienen una marca liviana

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres toda recta tiene a lo sumo tres puntos. Hay cuatro marcas de pesos enteros positivos arbitrarios y $n\ge6$ ordinarios de peso entero positivo común $w$. Una secante es una terna con dos marcas y un ordinario. Llamamos pesada a una marca de peso mayor que $w$ y liviana a las demás.

**Teorema.** Si cada secante tiene al menos una marca liviana, el vector $h$ del dual de la expansión es una O-sucesión pura.

La prueba es a mano. Usa a lo sumo tres pisos para colocar las secantes. El resto se obtiene por una o dos tablas binarias.

## 2. Cuentas y base de la pila

Sea $T$ el conjunto de las cuatro marcas y $A$ su masa. Las secantes dan un grafo simple en $T$, con una arista entre las dos marcas de cada secante. Para cada marca $i$ denotamos por $d_i$ su grado en ese grafo y por $f_i$ el número de ternas de esa marca con dos ordinarios. Sea $V$ el número de ternas de tres ordinarios. Se cumple
$$
 2f_i+d_i\le n,\qquad
 F=\binom n2-\sum_i f_i\ge3V .
 \tag{1}
$$
En efecto, por una marca los grupos de ordinarios son disjuntos. Y cada par de ordinarios figura a lo sumo en una terna.

Numeramos las filas $r=0,\ldots,n-1$ en sentido de masa **creciente**. La fila $r$ tiene masa $A+rw$. Es una composición de las cuatro marcas y $r$ unidades de masa $w$ con algunas fusiones de parejas disjuntas. Sumando sobre toda la pila pedimos una fusión por arista del grafo de secantes, $f_i$ fusiones de la marca $i$ con una unidad y $V$ fusiones de dos unidades. Esto da la serie de las losas por el balance de [MARCAS_LIVIANAS, §2](MARCAS_LIVIANAS.md). Una fusión de dos marcas consume una aparición de cada una y forma la parte de su secante. Cada terna con una sola marca consume una unidad sobre esa marca y cada terna pura pide un dos y un uno en las partes ordinarias. Las unidades sueltas restantes quedan fijadas por la masa. El balance no exige que los ordinarios de las secantes se retiren en esos pisos en una pila real.

Cada fila define la escalera con rectángulos de lados $l,A+rw-l$ en sus cortes propios $l$. Un corte de la fila $r$ necesita en la fila $r+1$ un corte en $[l,l+w]$. Un testigo de un corte propio es propio por el aumento de masa. Apilamos con espesor $w$ desde $n-1$ hasta cero y terminamos con la pieza de $T$. Cada fila tiene al menos dos partes. La ventana da el cierre y las esquinas máximas de las losas tienen grado $A+nw-3$.

En la fila cero podemos usar cualquier orden con cualquier emparejamiento de aristas de secantes adyacentes en ese orden. Si $T$ es uniforme, el ideal de [REDUCCION_PESOS, §5](REDUCCION_PESOS.md) para la palabra antes de fusionar se proyecta dentro de la escalera porque no se borran dos cortes consecutivos.

Si $T$ contiene una terna $x,y,z$ con cuarta marca $p$, toda arista del grafo de secantes toca a $p$. La pieza de $T$ es el producto de un intervalo de ancho igual al peso de $p$ por la escalera de los pesos de $x,y,z$ en el orden que tienen al retirar $p$. Es la serie pedida por borrado y contracción de $p$ y es pura de grado $A-3$. La proyección sobre el plano de esa escalera cabe en la fila cero. En efecto, volver a insertar $p$ como parte separada o alargando la de su pareja conserva para cada corte anterior un corte que no disminuye ninguno de los dos lados. No hay otra posibilidad para $T$.

## 3. Un único tramo de unidades al final

En las listas siguientes $a,b,c,d$ denotan marcas y también sus pesos. Los paréntesis indican una pareja que fusionamos si es arista y dejamos separada, en el orden escrito, si no lo es. El símbolo $w$ es una unidad libre.

Si hay a lo sumo una arista, la colocamos en la fila cero, haciendo adyacentes las dos marcas si corresponde. Solo usaremos esa fila antes de la tabla binaria.

### 3.1. Tres filas

Si hay a lo sumo dos pesadas, situamos las posibles pesadas en $a,d$, dando preferencia a $a$. Cuando $d$ es liviana, elegimos $d$ de mayor peso entre las tres marcas distintas de $a$. Ordenamos las otras dos con $b\le c\le w$. Así $d\ge c$ en ambas ramas. Usamos
$$
\begin{array}{c|l}
0 &(a,b),\ (d,c)\\
1 &(a,c),\ (b,d),\ w\\
2 &(a,d),\ (b,c),\ w,\ w\qquad\text{si }d\le w\\
2 &a,\ (b,c),\ d,\ w,\ w\qquad\text{si }d>w .
\end{array}
$$
Se elige una sola de las filas dos. Cuando $d>w$ también $a>w$ y la arista $ad$ está prohibida. Quedan cubiertas todas las posibilidades.

De cero a uno, el posible corte $a$ y el de $a+b$ llegan a $a+c$. El eventual $a+b+d$ llega a $A$ porque falta $c\le w$. En el segundo paso el corte $A$ queda en $A$. Si $d\le w$, los posibles cortes $a,a+c$ alcanzan $a+d$. El eventual $a+c+b$ llega a $A$. Si $d>w$, se conserva $a$ y los posibles $a+c,a+c+b$ llegan a $a+b+c$. Las dos unidades de la fila dos pueden fusionarse sin tocar ningún testigo.

### 3.2. Dos filas si el grafo se reparte en dos emparejamientos

Con a lo sumo dos pesadas basta esta opción cuando el grado máximo es a lo sumo dos y no hay triángulo. Recordemos que en cuatro vértices tal grafo es subgrafo de un ciclo de cuatro. Si hay a lo sumo una pesada, la elegimos como $a$ si existe y llamamos $d$ a su opuesta en ese ciclo. Los dos vecinos de $a$ se llaman $b,c$ con $b\le c$. Las dos primeras filas de §3.1 cubren todas sus aristas.

Con dos pesadas, si las dos livianas no forman una arista, usamos esas mismas dos filas poniendo las pesadas en $a,d$. En los demás casos con dos pesadas hay una arista $bc$ entre las livianas. Todas las otras aristas, si las hay, forman un emparejamiento entre pesadas y livianas. En efecto, las livianas tienen a lo sumo otra arista cada una y no hay triángulo. Usamos los nombres que permiten
$$
\begin{array}{c|l}
0 &(a,b),\ (c,d)\\
1 &a,\ (b,c),\ d,\ w .
\end{array}
$$
El único corte que puede necesitar un cambio es $a+b$, que llega a $a+b+c$ por $c\le w$. Con tres pesadas y al menos dos aristas usamos directamente §5.1. Con cuatro pesadas no hay aristas.

### 3.3. Una tabla binaria y su capacidad

Sea $h=1,2$ o $3$ la cantidad de filas usadas. Desde $r=h$ mantenemos el orden de las marcas de la última fila dada antes de hacer las fusiones. Para cada marca $i$ pedimos una columna binaria de carga $f_i$, sin unos en las primeras $h$ filas. Una entrada uno significa que se fusiona la marca con una unidad. Sea $q=\sum_i f_i$. Suponemos
$$
 \sum_{\text{las }j\text{ cargas mayores}} f_i
 \ \le\ \sum_{k=0}^{j-1}(n-h-k),\qquad 1\le j\le4 ,
 \tag{2}
$$
usando cero para una longitud no positiva.

Tomamos longitudes distintas entre uno y $n-h$ de suma $q$. Empezamos con $n-h,n-h-1,\ldots$ hasta que la longitud siguiente supere el resto. Si el resto es positivo terminamos con él. La lista mayoriza las cargas por (2) porque antes del resto las sumas iniciales son las del lado derecho y después basta el total. Por [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) hay tabla desde el estado vacío hasta el que aumenta en uno en cada fila $n-l$ para las longitudes $l$ elegidas. La mayoración equivale al criterio de flujo por la identidad de [BANDAS_SALTOS, §1](BANDAS_SALTOS.md). La tabla funciona en el orden elegido y cada prefijo aumenta en cero o uno por paso.

Dejamos al final de cada fila las unidades libres hasta completar la suma $r$. Su cantidad $G_r$ es el número de longitudes del complemento en $[1,n-1]$ cuyo salto ya se alcanzó. A partir de la última fila de §3.1 o §3.2, los cortes tienen testigos exactos o adelantados en $w$ por la propiedad de prefijos y la cola de unidades. Abrir las parejas de marcas de esa última fila solo añade exigencias. En las transiciones anteriores ya verificamos las ventanas.

La capacidad de parejas en las colas es $\sum_r\lfloor G_r/2\rfloor$. Las longitudes del complemento forman un intervalo inicial salvo a lo sumo un hueco. Por eso los valores positivos de $G_r$ recorren $1,\ldots,L$ con a lo sumo una repetición. La capacidad alcanza $\lfloor F/3\rfloor$ porque $\sum G_r=F$. En efecto, para $L\ge4$ hay a lo sumo $\lceil L/2\rceil+1\le L(L+1)/6\le F/3$ términos impares. Para $L=0,1$ no hace falta ninguna pareja. Para $L=2$ basta una y para $L=3$ bastan dos, salvo que se repita el tres, en cuyo caso hay tres disponibles.

Fusionamos $V$ parejas disjuntas de unidades en las colas. Un testigo exacto o desplazado en $w$ que se pierda en la fusión tiene como sustituto el otro candidato, que es un extremo de la pareja. En las primeras filas las fusiones no tocan los testigos de §3.1. Así la prueba termina cuando se cumple (2) y se ha elegido una de esas disposiciones.

## 4. Cuándo alcanza la tabla única

Para $h=1$ siempre vale (2). Para $h=2$ y $n\ge7$ también. Basta comparar con $j\lfloor n/2\rfloor$. Para $h=2$ y $n=6$ esta comparación alcanza hasta $j=3$. Para $j=4$ se necesita $q\le10$ y al menos dos marcas tienen $f_i\le2$ por (1). Para $h=3$ vale con $n\ge8$ si hay al menos tres aristas. En efecto la misma comparación alcanza desde $n=9$. En $n=8$ solo podría faltar para $j=4$, donde se necesitan a lo sumo $14$ unos. Por lo menos dos marcas tienen $d_i\ge1$ y por tanto $f_i\le3$.

Para $h=3$ y $n=7$ alcanza $q\le10$. Para $n=6$ alcanza $q\le6$, usando $f_i\le3$ y que a lo sumo una marca es aislada cuando hay al menos tres aristas. Así las dos mayores cargas suman a lo sumo cinco.

Por consiguiente, fuera de las estrellas con centro liviano que trataremos en §5.1 cuando haya al menos dos aristas, basta considerar el grafo que necesita tres emparejamientos, con $n=6,q\ge7$ o $n=7,q\ge11$.

- En $n=7$, si $q\ge11$, al menos tres marcas tienen $f_i=3$, luego $d_i\le1$. Si se necesitan tres emparejamientos, hay una estrella de tres aristas. El centro es liviano si hay por lo menos dos pesadas. Si hay a lo sumo una pesada y el centro es pesado, usamos §5.3.
- En $n=6$ cada marca no aislada tiene $f_i\le2$ y una de grado tres tiene $f_i\le1$. Si se necesitan tres emparejamientos y $q\ge8$, no puede haber grado tres. Por tanto hay un triángulo y la cuarta marca está aislada. Se trata en §5.2. Para $q=7$ basta §5.3.

## 5. Un tramo intermedio de dos unidades

Las disposiciones siguientes tienen en la fila dos dos unidades juntas entre dos grupos de marcas. Leemos las marcas desde la izquierda en el grupo izquierdo y desde la derecha en el derecho. En cada grupo por separado se usa la construcción binaria de §3.3 con $h=3$ y (2) solo para las cargas de ese grupo. Para $n\ge7$ vale siempre porque cada grupo tiene a lo sumo tres marcas. Para $n=6$ hay que pedir como máximo cinco unos en un grupo de dos, y seis en uno de tres. Verificaremos esto en cada caso.

Si las sumas de fila de las dos tablas son $L_r,R_r$, dejamos entre los dos grupos $G_r=r-L_r-R_r$ unidades. Desde la fila tres siempre hay sitio. En tres solo se puede activar una unidad por grupo. A partir de cuatro las cuatro marcas juntas piden a lo sumo cuatro. Los extremos del intervalo de cortes del tramo intermedio aumentan en cero o $w$ porque sus posiciones son una masa fija más $L_rw$ y $(r-R_r)w$, respectivamente. Por tanto todo corte del tramo tiene un testigo exacto o adelantado en $w$. Lo mismo ocurre en los dos grupos por sus prefijos descontando en el derecho desde la masa total. Esta cuenta incluye la transición de dos a tres abriendo previamente las parejas de marcas de la fila dos.

Con $G_0=0,G_1=1,G_2=2$ se tiene $\sum G_r=F$. La capacidad de parejas es
$$
 \sum_r\lfloor G_r/2\rfloor=(F-O)/2,\qquad O\le n-2,\qquad O\equiv F\pmod2 ,
$$
donde $O$ cuenta las filas con $G_r$ impar. Las fusiones desde la fila tres respetan la ventana por los testigos exactos o desplazados en $w$. En dos necesitaremos una verificación adicional o renunciaremos a su pareja.

### 5.1. Estrellas

Si hay al menos dos aristas y todas tocan a $b\le w$, usamos
$$
\begin{array}{c|l}
0 &(a,b),\ c,\ d\\
1 &a,\ w,\ (b,c),\ d\\
2 &a,\ w,\ w,\ c,\ (b,d).
\end{array}
$$
En el primer paso el eventual corte $a$ se conserva. El de $a+b$ llega a $a+w$ y el de $a+b+c$ avanza en $w$. En el segundo paso se conserva $a$. Los posibles cortes $a+w,a+w+b$ llegan a $a+2w$. El de $a+w+b+c$ llega a $a+2w+c$. Esto funciona incluso si se fusionan las dos unidades de la fila dos.

Elegimos como $a$ la marca aislada si existe. En $n=6$ las tres de la derecha piden a lo sumo seis unos. La capacidad alcanza $\lfloor F/3\rfloor$ si $F\ge7$ en $n=6$, si $F\ge10$ en $n=7$ y si $F\ge14$ en $n=8$. En efecto, sustituyendo $O\le n-2$ con la paridad de $F$ da esas cotas. Para comprobar cada una basta iniciar en los tres primeros valores de $F$ indicados y observar que $F-2\lfloor F/3\rfloor$ aumenta en uno al sumar tres a $F$, manteniendo la cuenta entera por paridad. Equivalentemente, basta $F-2\lfloor F/3\rfloor>n-4$. En $n=7$ el centro de la estrella tiene $d_i\ge2$ y por tanto $f_i\le2$. En $n=8$ toda marca no aislada pide a lo sumo tres. En $n=9$ se tiene $F\ge20$ y en $n\ge10$ basta $F/3\ge n(n-5)/6\ge n-2$.

En $n=6$ queda la posibilidad $q=9$, que trataremos junto con el triángulo.

### 5.2. Triángulo con marca aislada

Lo necesitamos en $n=6$ y $q\ge8$. Llamamos $d$ a la aislada. Entre las tres del triángulo hay a lo sumo una pesada. La tomamos como $a$ si existe. Ponemos $b\le c\le w$ y usamos
$$
\begin{array}{c|l}
0 &(a,b),\ c,\ d\\
1 &(a,c),\ b,\ w,\ d\\
2 &a,\ (b,c),\ w,\ w,\ d .
\end{array}
$$
Los cortes de la fila cero llegan a $a+c$ y $a+b+c$. En la transición siguiente el de $a+c$ llega a $a+b+c$. El de $a+b+c$ se conserva y el de $a+b+c+w$ alcanza $a+b+c+2w$. Se permite fusionar las dos unidades. Las tres marcas no aisladas piden juntas a lo sumo seis unos. En $q=8$ la capacidad anterior alcanza.

**Si $n=6,q=9$ en esta disposición o en la estrella**, $F=6$ da capacidad al menos uno. No puede ser $V=2$. De ser así, todos los pares de ordinarios estarían cubiertos por las nueve ternas con una marca o por las dos ternas puras. En cada ordinario la cantidad de pares del primer tipo incidentes sería impar, por su grado cinco y porque cada terna pura por ese ordinario usa dos pares incidentes. Sería a lo sumo tres al haber cuatro marcas. La suma de las cantidades sería $18$ y por tanto cada una sería tres. Pero un ordinario en una secante ya tiene ocupadas dos marcas de las cuatro. Solo le quedan dos para esos pares. Es una contradicción.

### 5.3. Siete unos si $n=6$ y once unos si $n=7$

Podemos suponer a lo sumo dos pesadas, pues con tres pesadas sirve §5.1. Usamos los nombres de §3.1. Ahora tomamos
$$
\begin{array}{c|l}
0 &(a,b),\ (c,d)\\
1 &(a,c),\ w,\ (b,d)\\
2 &(a,d),\ w,\ w,\ (b,c)\qquad\text{si }d\le w\\
2 &a,\ (b,c),\ w,\ w,\ d\qquad\text{si }d>w .
\end{array}
$$
En el primer paso $a$ y $a+b$ llegan a $a+c$ si son cortes. El de $a+b+c$ si existe llega a $a+c+w$. En el segundo paso si $d\le w$, los cortes $a,a+c$ llegan a $a+d$ y el de $a+c+w$ llega a $a+d+w$. Para $a+c+w+b$ elegimos entre $a+d+w$ y $a+d+2w$. La diferencia con el primero es $d-c-b\in[-w,w]$ y, si es negativa, usamos el segundo. Si $d>w$, mantenemos $a$, adelantamos en $b$ los cortes $a+c,a+c+w$ y mantenemos $a+c+w+b$ si existe.

En $n=6$ con $d\le w$ hay dos grupos de dos marcas y a lo sumo una aislada. Con $d>w$ elegimos como $d$ la pesada aislada si la hay. Si la aislada es liviana, todas las aristas tocan a la otra liviana y sirve §5.1. Así en el grupo de tres las cargas no superan seis en total.

**Intento fallido.** No contamos la pareja de la fila dos en esta disposición. En la rama $d\le w$ con $d>c$, el corte $a+c+w$ de la fila uno necesitaría el testigo $a+d+w$ que esa fusión borra. Los dos extremos quedan fuera de la ventana si $0<d-c<w$. La regla para borrar testigos exactos no se aplica aquí.

En $n=6,q=7$ las sumas de los dos grupos son, salvo orden, $1,6$ o $2,5$ o $3,4$. La construcción de longitudes de §3.3 da respectivamente
$$
 (G_3,G_4,G_5)=(2,2,1),\quad(2,1,2),\quad(1,2,2).
$$
Hay dos parejas y basta por $F=8$. En $n=7,q=11$ aplicamos esta disposición solo si hay estrella de tres aristas con centro pesado. Las dos pesadas no pueden coexistir en tal estrella. Por tanto $d\le w$ y los grupos de dos tienen costes cinco y seis. Se obtiene $(G_3,G_4,G_5,G_6)=(1,2,2,2)$. Hay tres parejas y basta por $F=10$.

Quedan cubiertos todos los casos. Hacemos las $V$ fusiones indicadas y aplicamos §2. $\square$

La prueba usa la hipótesis local de pesos de las secantes y $n\ge6$. No da el caso de pesos arbitrarios en todas las ternas de una geometría mayor.

## 6. Corolario para cuatro marcas con pesos libres

**Corolario.** Si cada recta tiene a lo sumo tres puntos y todos salvo a lo sumo cuatro puntos tienen un peso común, el vector $h$ del dual de la expansión es una O-sucesión pura, en cualquier tamaño.

Si hay a lo sumo nueve puntos en la simplificación, sirve el [control C9](../../avances-2026-12-05/cubrimiento/RESULTADO.md) con asistencia de cómputo. Es un caso ya conocido. En cualquier tamaño mayor elegimos cuatro marcas, incluyendo todas las excepciones. Si existe una secante que lleva dos marcas de peso mayor que $w$, usamos [CUATRO_TERNAS](CUATRO_TERNAS.md). Si no, se aplica el teorema de §1. Las dos últimas pruebas son a mano. No hay restricción de pesos sobre las marcas.

[Revisión independiente](REVISION_CUATRO_SECANTES_LIVIANAS.md).
