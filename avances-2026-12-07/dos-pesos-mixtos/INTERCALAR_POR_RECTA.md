# Intercalación con una condición de pesos en cada recta de marcas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos la notación de [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md), abreviada IM. En rango tres simple hay $r\ge2$ marcas de pesos enteros positivos propios y $n$ ordinarios de peso entero positivo común $w$. Sea $K$ el máximo número de ordinarios en una recta y sea $e$ el número de rectas sin marcas. La cantidad $r$ puede crecer. Elegimos una recta $L$ con al menos dos marcas. No se restringen sus pesos.

**Teorema.** En cada recta distinta de $L$ que contenga al menos tres marcas pedimos que, al quitar los **dos pesos de marca mayores** de esa recta, la suma de los pesos marcados restantes sea a lo sumo $w$. En toda sucesión con $n\to\infty$, basta que
$$
 rK^3=o(n),\qquad nrK^2=o(e). \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura desde cierto índice. La prueba es a mano en un solo eje.

Como en IM basta $rK^4=o(n)$. Si toda recta tiene a lo sumo tres puntos, el requisito local solo impide ternas de tres marcas estrictamente más pesadas que los ordinarios fuera de la recta elegida. En particular en esa geometría se admite una cantidad $o(n)$ de excepciones **todas de pesos menores** en cualquier posición. No se determina un umbral.

## 2. El orden en cada recta

Conservamos las $m$ marcas de $L$ y sus $d$ ordinarios hasta el final. Numeramos las $b=r-m$ marcas exteriores en orden de peso no creciente. Después numeramos las de $L$, primero las pesadas, que son las de peso estrictamente mayor que $w$, y luego las livianas. Denotamos las marcas por $v_i$ y sus pesos por $a_i$.

En una recta $F\ne L$ con al menos dos marcas, sea $i$ el índice mínimo de una de ellas y $g_F$ la cantidad de sus ordinarios. La primera marca $v_i$ es una de las dos de mayor peso de $F$, porque a lo sumo una está en $L$. Por tanto, entre las marcas de $F$ posteriores a $v_i$, **todas salvo una de peso máximo suman a lo sumo $w$**. Esto vale también al pasar a cualquier subconjunto no vacío de esas posteriores. En particular en cada conjunto de ese tipo hay a lo sumo una pesada.

Para el balance de IM, §2, elegimos en $F$ el orden local
$$
 v_i,\qquad g_F\text{ ordinarios},\qquad
 \text{las otras marcas por índice creciente}.
$$
En el piso de $v_i$ se usa la parte de las marcas posteriores más $g_F$ unidades. En los $g_F$ pisos ordinarios inmediatamente siguientes se usan las mismas marcas reunidas más los incrementos $g_F-1,\ldots,0$. En el piso de cualquier marca posterior de $F$ que se borre, la parte de esta recta consiste en las marcas siguientes de $F$ reunidas, sin ordinarios. Si no queda ninguna, se omite. No se mantienen juntas en ningún otro piso por causa de esta recta.

Para $i<j$ y $i\le b$ definimos $h_{ij}=g_F$ si $F=v_iv_j$ tiene primer índice $i$, y cero en caso contrario. Si varias marcas posteriores están en la misma recta con $v_i$, sus $h_{ij}$ son iguales. Al sumar la masa de esa fila, el grupo se cuenta **una sola vez**. En cambio al preparar las entradas de cada marca $v_j$ se descuentan sus propias $h_{ij}$ posiciones ocupadas. Para una marca fija $v_j$, la cantidad $\sum_{i<j} h_{ij}$ cuenta, sin repeticiones, los ordinarios de todos sus grupos cuya primera marca se borró antes. En particular cuenta cada grupo de tres o más marcas una sola vez.

## 3. Tiempos y reservas

Conservamos §3 de IM, con $h_{ij}$ en lugar de $g_{ij}$ y estas constantes mayores. Para cada $j\le b$ tomamos
$$
 T_j=\sum_{i<j} h_{ij}+\sum_{\text{grupos propios seleccionados de }j}g
$$
hasta alcanzar por primera vez $60(j-1)K^2$. Un grupo propio pertenece a una recta con una sola marca. Como allí $T_1=0$, el exceso es menor que $K$, el último tramo tiene $60K^2$ pisos y los demás tienen $D_i=T_{i+1}-T_i$. En el piso de $v_j$ se pierden exactamente $T_j$ ordinarios respecto de $n$. Los demás están en los grupos propios no seleccionados y en las clases que reúnen otras marcas de rectas cuyo primer índice es $j$. Las rectas de primer índice anterior solo aportan marcas si aún las hay.

Para $v_j$ hay por lo menos $(60K-1)(j-1)$ ceros en los grupos seleccionados. Tras las $h_{ij}$ posiciones iniciales ocupadas en cada tramo $i<j$, reservamos para esa marca los siguientes $K+3$ puestos y los últimos $12K+3$ para ceros. Se cumple
$$
 (K+3)+(12K+3)+K<60K-1
$$
porque $K\ge2$. Como en IM, §3, podemos repartir en el resto las listas positivas completas de los grupos seleccionados y ordenarlas por tramo de mayor a menor, intercalando ceros solo fuera de la parte positiva de cada tramo. Las marcas de la base usan ceros salvo los $h_{ij}$ pasos iniciales. La cantidad total de pisos ordinarios del prefijo sigue siendo $T=O(rK^2)=o(n/K)$.

## 4. Posiciones medidas desde las pesadas

En los cálculos de esta sección dividimos todos los pesos por $w$. Las unidades miden uno. La posición reducida de una pesada es la distancia desde el origen hasta el comienzo de su parte, descontando los pesos propios de las pesadas anteriores. Cuenta unidades ordinarias e incluye toda la masa de las livianas anteriores. Puede tener parte fraccionaria. Para una pesada agrupada la medimos hasta el comienzo del grupo.

En el piso de $v_i$ ponemos los grupos que contienen pesadas por índice creciente de esas pesadas. Para cada pesada $v_j$ restante elegimos la posición reducida $p_{ij}$ de su grupo en
$$
 [8K(j-i-1),\ 8K(j-i-1)+K]. \tag{2}
$$
Usamos los grupos propios no seleccionados para llegar por primera vez a la cota inferior. El resto del grupo de una pesada mide a lo sumo $K+1$, pues hay a lo sumo $K$ ordinarios y sus otras marcas suman a lo sumo uno. El paso de tamaño $8K$ permite por tanto llegar a todos los intervalos de (2). La primera pesada no tiene por qué tener índice $i+1$. Si lo tiene, empieza en cero.

Después de la última pesada colocamos las demás partes de marcas y por último el resto de los grupos puramente ordinarios. Sobran $n-o(n)$ unidades de masa en estos grupos. En efecto, se gastan a lo sumo $T_i$ en los grupos ausentes, $O(rK)$ antes de la última pesada y $O(rK)$ en todas las clases con marcas. Si no hay pesadas, basta dejar los grupos puramente ordinarios al final.

### Apertura de las clases

Como en IM, §4, se acortan las partes ordinarias dejando una unidad a la derecha salvo en la última parte que baja. En el primer paso se usa como última el grupo puramente ordinario final, que baja incluso si tenía tamaño uno. En los pasos siguientes sin bajas se borra una unidad final. En las clases de marcas con incremento inicialmente positivo se hace la misma operación al bajar el incremento. Mientras se pide una parte conjunta con incremento cero, se mantiene esa parte.

Una parte conjunta de marcas se abre en el paso **siguiente** al último piso que la pide reunida. Si en el piso de $v_i$ no llevaba ordinarios, se abre ya en el primer paso. Si llevaba $h>0$, se abre al pasar del piso ordinario $h$ al $h+1$. Su inicio, como el de cualquier parte que no baja, queda fijo o retrocede una unidad, según la última baja de ese paso. Elegimos la orientación de la apertura según ese desplazamiento.

- Con inicio fijo ponemos primero una marca de peso máximo. Los cortes internos nuevos quedan a lo sumo una unidad antes del extremo anterior.
- Si el inicio retrocede una unidad ponemos esa marca última. Los cortes internos nuevos quedan entre el antiguo inicio menos uno y el antiguo inicio.

Esto da la ventana en cada apertura por §2. La misma regla se aplica simultáneamente en todas las partes que se abren. Si solo queda una marca no hay corte que comprobar. En $K+1$ pisos ya están todas las marcas individuales y solo hay unidades ordinarias. El comienzo reducido de cada pesada está entre $p_{ij}-K-1$ y $p_{ij}$. En efecto en la apertura con retroceso el desplazamiento de la pesada es de entre cero y uno hacia la izquierda, por la masa de las otras marcas.

### Dejar juntas las pesadas con sus reservas

Llamemos $x_j$ a esos comienzos reducidos. Pasamos en un solo paso a comienzos $f_j=\lfloor x_j\rfloor$. Para ello ponemos todas las livianas después de las pesadas y dejamos entre pesadas el número de unidades indicado por las diferencias de los $f_j$. Cada pesada se desplaza menos de una unidad a la izquierda y las otras partes anteriores tenían tamaño a lo sumo uno. Por el test de intervalos prohibidos de IM, §4, la ventana se cumple.

Los $f_j$ distan consecutivamente al menos $8K-K-(K+1)-1\ge 2K$. Reservamos también al menos $K$ unidades después de la última pesada y después de cada liviana, poniéndolas en el orden que queramos en el tramo final. Hay espacio pues $rK=o(n)$. En ese mismo paso ninguna marca necesita un incremento positivo por los ceros reservados. Conservamos esta disposición, salvo las unidades del final que se quitan en cada paso y las fusiones con unidades de reserva. Las listas positivas asignadas en §3 se realizan como en IM. Al crecer se fusionan unidades y al bajar se devuelve una. Antes de la salida estamos otra vez en los pesos individuales y unidades.

## 5. Llegar a la fila elegida de antemano

Si $i<b$, nuestra meta para el último piso ordinario del tramo es la palabra siguiente. Ponemos $v_{i+1}$ suelta al comienzo. Sigue todo el piso previsto de $v_{i+1}$ abriendo sus partes en marcas y unidades. En cada grupo que lleva una pesada ponemos esta primera. Por construcción esa palabra tiene la masa correcta. Borrar su primera letra y fusionar las partes previstas da la ventana de ancho $a_{i+1}$ en las unidades originales.

Para llegar a la meta, sea $y_j$ la posición reducida exigida allí a la pesada $v_j$. Si $j=i+1$ es pesada, su posición inicial y la exigida son cero. Para las demás pesadas,
$$
 y_j=p_{i+1,j}+c,\qquad
 c=\begin{cases}a_{i+1}/w&\text{si }v_{i+1}\text{ es liviana},\\0&\text{si es pesada}.\end{cases}
$$
Por (2) y las cotas de $x_j$, se tiene $0\le y_j\le f_j$ y $f_j-y_j\le9K$. En efecto, la diferencia de las cotas inferiores entre filas es $8K$ y se pierde a lo sumo $K+1$ por los retrocesos, uno por el redondeo, $K$ por el ancho del intervalo y uno por $c$.

Primero llevamos los comienzos reducidos a $\lceil y_j\rceil$. Son enteros no decrecientes. Mientras movemos las pesadas, mantenemos todas las livianas al final, después de las pesadas y sus reservas necesarias para esos movimientos. En $9K$ pasos basta usar $\max(\lceil y_j\rceil,f_j-l)$ tras $l$ pasos. En cada paso el resto se completa con unidades. Finalmente pasamos de los techos a la palabra meta, colocando todas las livianas en sus sitios en ese único paso. Ninguna parte anterior distinta de una pesada supera uno. Cada pesada se desplazó como máximo una unidad a la izquierda en cada paso. Esto verifica las ventanas por el mismo test. Los $12K+3$ ceros finales bastan.

Tras la última marca exterior, elegimos para las pesadas de $L$, en su orden, las posiciones $\max(0,8K(l-1)-2K)$ con $l=1,2,\ldots$ su índice dentro de la base. Estas posiciones son enteras y están a lo sumo $3K$ por debajo de los $f_j$, por (2) y $K\ge2$. Dejamos todas las marcas livianas después de las pesadas con $K$ unidades de reserva después de cada marca. El segmento inicial de $B=10mK$ unidades además de los pesos basta. Si no hubo marcas exteriores se elige directamente esa disposición.

La cola de IM, §5, funciona con este $B$. Las listas pendientes de la base tienen al menos $(n-d-bK)/K-T$ ceros cada una. La superficie libre sigue siendo al menos $e-O(nrK^2)$, pues solo se cambiaron constantes. Ninguna corrección de una recta sin marcas se usó todavía. Por (1) alcanza la misma cuenta de intervalos de ancho fijo. Se cumple el balance y queda probado el teorema. $\square$

## 6. Límites

Abrir siempre con la pesada primero no sirve. Si la parte estaba en $[x,x+A+c]$ con $A>1$ y $0<c\le1$, al retroceder una unidad el corte tras esa pesada estaría en $x-1+A$. Cae estrictamente en $(x,x+A+c-1)$. Por eso hay que reflejar la apertura según qué partes bajen en ese paso.

Si quedan dos marcas mayores que uno en la parte que se abre, ni siquiera elegir el mayor primero o último garantiza la ventana. Para dos pesos dos y dos en unidades de $w$, el corte intermedio está en el intervalo prohibido tanto con inicio fijo como con retroceso. Queda por resolver la apertura de esas rectas sin aumentar el ancho del paso.

[Revisión independiente](REVISION_INTERCALAR_POR_RECTA.md).
