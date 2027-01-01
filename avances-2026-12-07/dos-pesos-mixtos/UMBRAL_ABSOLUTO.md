# Un umbral absoluto para centros con todos los pesos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. Sus puntos se dividen en una base $Q$ y una lista de centros $T$, ambas no vacías. **Ninguna recta contiene tres centros.** Para cada centro agrupamos los puntos de $Q$ por las rectas que forman con él. Se cuentan también las sueltas. Sea $K$ la máxima masa de grupo entre todas las listas. Se elige un último centro libre y se ordenan los demás por peso no decreciente.

La condición de entrada es la de [Masa media por centro](MEDIA_POR_CENTRO.md), §2. La serie del dual de la expansión de $Q$ se realiza por un ideal puro de grado máximo $w(Q)-3$ con proyección en la escalera de los grupos del primer centro, para algún orden con el grupo de la recta por los dos primeros en un extremo si existe. En rango menor que tres se parte del vacío. En particular la entrada existe si $Q$ es uniforme y los grupos del primero tienen a lo sumo dos puntos.

**Teorema.** Existe una constante explícita absoluta $C$ con la propiedad siguiente. Si se cumple la entrada y todos los centros salvo el último pesan al menos $CK$, el vector $h$ del dual de la expansión es una O-sucesión pura.

No se exige cota superior a ningún peso, separación entre centros, número limitado de franjas ni tamaño mínimo de ninguna clase de peso. El número de puntos y los pesos de la base son arbitrarios con la entrada indicada. Se permiten rectas mixtas largas. Por ejemplo, si $Q$ es uniforme y solo hay ternas mixtas, basta que cada centro salvo el último pese al menos $2C$ veces el mayor peso de $Q$.

La constante de la prueba es muy grande. La importancia del umbral es su independencia de todos los parámetros del sistema. Para cotas menores con otras hipótesis véanse [Centros recientes](CENTROS_RECIENTES.md) y [Dos cotas de masa](TRUNCAR_FRANJAS.md). No se prueba el caso de pesos comparables entre la base y los centros en general, ni el de ternas internas de centros.

## 2. Herramientas y extremos

Usamos [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA, con sus constantes $C_R$, y [Balance por color](BALANCE_COLORES.md). En las palabras de las filas los bloques son siempre los de las rectas reales. Si se agrega como letra un centro de peso $w$, solo hay que evitar que un bloque nuevo de masa $a$ e inicio $z$ deje un corte viejo en
$$
 (z,z+a-w).
$$
Es el [lema de zonas](G2_CON_PESOS.md). Se puede comparar desde cualquiera de los dos extremos, invirtiendo ambas palabras.

Usaremos CA con dos precisiones sobre la entrada y la salida.

- Basta que en la palabra inicial haya en algún extremo un bloque de masa al menos la del grupo solicitado. En efecto en el primer paso la zona del primer centro desde ese extremo tiene precisamente la longitud solicitada, y no se usa su identidad. Esto vale en CA, §3, incluido el caso con el segundo centro original adelantado respecto del auxiliar. En el arranque por [Número de franjas](NUMERO_DE_FRANJAS.md), en adelante NF, se usa lo mismo en la primera fila positiva de [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), §§3 y 5.
- Con al menos un centro no libre, en la palabra final se puede obtener en un extremo un bloque de masa al menos la de un grupo ordinario prescrito de esa palabra. En la salida por NF se lo declara reserva de la última fila como en NF, §4. En la salida por auxiliares ambos extremos son ya bloques de centro de masa mayor o igual que la máxima masa de grupo ordinario de la base. Esto incluye la salida en la primera fila con ambos auxiliares.

Las construcciones conservan el primer centro, el último libre y el orden inicial de grupos que da la proyección, salvo inversión simultánea de los ejes. Las palabras intermedias pueden cambiar de orden.

## 3. Cuatro intervalos fijos

Para $d\in(0,1)$ pongamos $a(d)=d/(10C_{1/d})$. Definimos sucesivamente
$$
 d_1=1/10,\quad a_i=a(d_i),\qquad
 d_2=a_1/100,\quad d_3=a_2/100,\quad
 \kappa=a_3/10^5,\quad d_4=\kappa/100,\quad \varepsilon=a_4 .
$$
Es decir, tras cada $d_i$ se calcula $a_i$ antes de pasar a la definición siguiente. Tomamos
$$
 l=\left\lceil (10^5/\varepsilon)^2\right\rceil,\qquad
 C=\max\{10^5l/\varepsilon,\ 1/a_1,\ 1/a_2,\ 1/a_3,\ 1/a_4\}.
$$
Ninguna de estas elecciones usa datos del matroide.

Normalizamos todas las masas por $K$ en lo que sigue. Denotamos por $D$ la masa de $Q$. Cada centro presente como letra de una palabra lleva un aporte de $Q$ de masa entre cero y uno, y los bloques ordinarios de $Q$ miden a lo sumo uno.

Inducimos en el número de centros no libres, usando las mismas dos precisiones de §2 para el teorema. Sin centros no libres basta la entrada. Con al menos uno, sea $W$ el peso máximo de los no libres. Así $W\ge C$.

**Si alguno de los intervalos $[a_iW,d_iW]$ no contiene pesos de centros no libres**, separamos los inferiores a $a_iW$ de los superiores a $d_iW$. Siempre hay superiores. Si hay inferiores, aplicamos la inducción a ellos con el primer superior como último libre. Conservamos el ideal previo a la inserción de ese libre y la palabra correspondiente. Pedimos como reserva final, si existe, el grupo de la recta por los dos primeros centros de la etapa siguiente, contando el último libre original si solo hay un superior. Es ordinario y solo contiene puntos de $Q$ porque no hay tres centros en la recta. La entrada original sirve para este prefijo, incluso si hay un único inferior. Si esa restricción tiene rango menor que tres, todos sus puntos son colineales. Hay a lo sumo un inferior y la palabra de enlace tiene un único bloque. Usamos directamente el ideal vacío y esa palabra. Si no hay inferiores usamos directamente la entrada original.

Aplicamos CA a los superiores con el libre original sobre la base ampliada por todos los inferiores. Por cada recta de un superior puede haber a lo sumo un inferior, de modo que la nueva masa máxima de grupo es a lo sumo $1+a_iW\le2a_iW$. Se tiene
$$
 d_iW\ge C_{1/d_i}(1+a_iW).
$$
CA sirve con $B=d_iW$, $R=1/d_i$ y la entrada recién obtenida. La salida conserva la precisión de §2 para un grupo ordinario de $Q$ que se pida al final y no contenga centros. No se inserta dos veces el centro de enlace. Esto termina el caso, incluida la base de un único centro no libre.

## 4. Adelantar un máximo

Supongamos ocupados los cuatro intervalos. Tomamos sendos centros en ellos de pesos $G,I,\Gamma,\gamma$ en ese orden. Llamaremos guardias a $G,I$. Se cumple
$$
 \min(G,I)\ge a_2W,\qquad
 10^5\kappa W\le\Gamma\le a_2W/100,\qquad
 \varepsilon W\le\gamma\le \kappa W/100 .
$$
Usamos la inducción para todos los centros de peso menor que $W/2$ con un centro de peso $W$ como último libre provisional. Hay al menos cuatro centros antes de él. La entrada del orden original se conserva. Después de ese máximo pondremos los demás centros de peso al menos $W/2$ en orden no decreciente, y por último el libre original. Pedimos en la palabra del máximo la reserva de la recta por él y el siguiente de este orden si existe. Es un grupo ordinario de $Q$.

En la palabra inmediatamente posterior a la del máximo ponemos el bloque de la letra $W$ en el borde exterior preparado. Los otros centros de la palabra pesan menos de $W/2$ y no tienen zona. Así podemos ordenar todo el resto de esta primera palabra libremente. Conservaremos el bloque de $W$ en ese mismo extremo físico absoluto en todas las filas que queden. En los pasos posteriores el peso entrante $w$ es al menos $W/2$, de modo que la zona de ese bloque, leída desde su extremo, mide a lo sumo $W+1-w\le W$. Queda dentro del bloque antiguo de ese mismo centro. La salida requerida se cumple por este extremo, aun si esta primera palabra es ya la última.

En lo sucesivo las letras que se incorporan entre dos de estas palabras pesan $W/2\le w\le W$. Sus pesos no decrecen. Toda letra de centro salvo la fija $W$ tiene peso a lo sumo $w$. Por tanto todas las demás zonas miden a lo sumo uno, y una letra de peso menor que $W/3$ no puede tener zona. La posible zona de las letras ya presentes con peso cercano a $W/2$ se tendrá en cuenta desde el primer paso.

## 5. Una lista interior entre guardias

Las dos guardias $G,I$ tienen lados físicos fijos. En cada fila se usa un auxiliar móvil $A$, el mismo centro en todas las filas de esta parte. Va por fuera de una guardia y en el paso siguiente por fuera de la otra. El bloque fijo $W$ queda siempre más afuera en su lado. Entre las dos guardias pondremos una lista de interiores con relleno en sus huecos. Así, si $W$ está a la izquierda, las dos formas alternadas son
$$
 W\ A\ G\ (\text{interiores con relleno})\ I,\qquad
 W\ G\ (\text{interiores con relleno})\ I\ A .
$$
Las letras indican los bloques completos, con sus aportes de base. Siempre se comparan ambas palabras desde el lado donde está el auxiliar móvil **nuevo**. Antes de la lista interior el desplazamiento entre las dos lecturas es $A$ con error de valor absoluto a lo sumo tres. Se cuenta el aporte al auxiliar y las variaciones de los aportes a la guardia de entrada y al máximo fijo si está en ese lado.

Llamamos minúsculos a los centros de peso menor que $\kappa W$ y medianos a los de peso en $[\kappa W,W/3)$ salvo $G,I,\Gamma$. Sean $t$ y $r$ las cantidades respectivas. Así $\gamma$ está entre los minúsculos. Se han incorporado todos en la parte inductiva. Hay dos casos.

**Caso P, $2t\le r$.** Usamos $A=\gamma$. Empaquetamos cada minúsculo distinto de $\gamma$ entre dos medianos, distintos para cada paquete. Cada paquete es una lista fija de tres bloques consecutivos. No se pierde el corte entre ellos. Se conserva el orden físico interno. Los demás medianos y $\Gamma$ son interiores individuales. Son también individuales todos los centros restantes entre las guardias. La masa fija de un interior, suma de los pesos de sus centros, está entre $\kappa W$ y $W$. Su aporte de $Q$ mide a lo sumo tres. Un paquete no presenta zonas internas y su primer bloque en cualquiera de los dos sentidos tiene masa al menos $\kappa W$.

**Caso M, $2t>r$.** Usamos $A=\Gamma$. Los interiores son los centros de peso al menos $W/3$, excepto $W$ fijo. Los medianos se dejan todos juntos en un hueco distinguido entre las guardias. Los minúsculos se usan como relleno junto con sus aportes de base, en bloques completos. Si $S$ es la suma de los pesos minúsculos y $P$ la suma de los pesos medianos, tenemos $S\ge Ct\ge r$. El relleno divisible en bloques tiene tamaño máximo $\kappa W+1$. En la estimación de los cortes se compensarán los aportes variables a los medianos sin moverlos de sus bloques.

En ambos casos, $n$ denota el número de interiores de una fila, contando cada paquete como uno. Crece exactamente en uno por paso. Los interiores que se agregan son centros individuales. El relleno, las guardias, los auxiliares y los paquetes no producen zonas que queden por comprobar. Todo interior con zona es un centro individual.

## 6. Equilibrar los interiores y el relleno

Usamos $l$ colores de igual ancho $h=W/l$ para las masas fijas en $[0,W]$, asignando cada frontera a un solo color. Las posiciones de cada color, en un sentido físico fijo, son las de CA, §4. Si hay $n_i$ interiores de color $i$, sus parámetros son $(a-1/2)/n_i$ para $1\le a\le n_i$. Se ordenan por parámetro con desempate fijo por color. Se asignan los interiores de cada color usando Balance por color con radio $h+3$, sin cambiar los paquetes por dentro. Si $\bar w_i$ es la media de las masas fijas del color, $V_i$ su aporte total de $Q$, $k_i$ la cantidad en un prefijo de $k$ interiores y $u=k/n$, se obtiene en ambos sentidos
$$
 \left|\text{masa de los primeros }k\text{ interiores}
       -\sum_i k_i\bar w_i-u\sum_i V_i\right|\le E+6l,\qquad
 E=(h+3)(7\sqrt l+2).
$$
En efecto el error respecto de las medias de las masas completas es a lo sumo $E$ y $\sum_i|k_i-u n_i|\le2l$ como en CA, §4. Ahora $V_i/n_i\le3$. Con $n=0$ tomamos $u=0$.

Hay $n+1$ huecos entre las guardias, con rangos $0,\ldots,n$ dados por la cantidad de interiores precedentes. Se distingue uno cualquiera en la primera fila. En cada paso se distingue en la nueva el mismo rango que en la vieja, en el sentido de la comparación. Al invertir una fila el índice distinguido $j$ pasa a $n-j$. En el caso M los medianos van en este hueco. Ponemos
$$
 \begin{array}{c|ccc}
 &D_*&P_*&q\\ \hline
 \text{caso P}&D&0&1\\
 \text{caso M}&D+S-r&P+r&\kappa W+1
 \end{array}
 \qquad
 Z_n=\min(D_*,4(n+1)),\quad L_n=D_*-Z_n.
$$
Sea $V$ el aporte conjunto de $Q$ a todos los interiores y a $W,G,I,A$. Entonces $V\le D\le D_*$ y $V\le3n+4$, por lo que $Z_n\ge V$.

En el hueco distinguido reservamos el conjunto de los medianos en el caso M, con su masa real $P+v$ donde $0\le v\le r$. En el caso P no apartamos nada. Para $n>0$ las metas de masa de relleno acumulada hasta el final del hueco $k$, **incluidos los medianos apartados**, son
$$
 (Z_n-V)k/n + (L_n+P_*)[k\ge j] .                             \tag{1}
$$
Se puede restar de las metas a partir del rango $j$ el peso de los medianos apartados, pues $P+v\le P_*$. Quedan metas no decrecientes para el relleno libre. La última pide exactamente el disponible. En el caso M, antes de la resta, el total es $D+S+P-V$. Después de la resta quedan los minúsculos con sus aportes y todos los bloques ordinarios de $Q$ sin adherir. En el caso P el total es $D-V$. Se llenan los huecos hasta las metas reducidas, sin superarlas y con error a lo sumo $q$. Con $n=0$ todo el relleno va al único hueco.

En el sentido opuesto, al usar el complemento del hueco $n-k-1$ en vez del $n-k$ para obtener el final del hueco $k<n$, el salto entero de (1) sigue contado desde el rango distinguido reflejado. La diferencia de la parte uniforme es a lo sumo $4(n+1)/n\le8$. En $k=n$ se usa el total. Por tanto, en ambos sentidos, la masa desde la guardia inicial, excluida ésta, hasta el final del hueco $k$ difiere de
$$
 \sum_i k_i\bar w_i+u Z_n+(L_n+P_*)[k\ge j]                     \tag{2}
$$
en a lo sumo $E+6l+q+12$. Se han descontado a lo sumo cuatro unidades por los aportes exteriores. Para $n=0$ basta $Z_0\le4$.

## 7. Ventanas

En la nueva hay $n$ interiores y en la vieja $n-1$. Sea $z$ el inicio de un interior con zona después de $k$ interiores. Sea $y$ el corte antiguo al terminar el relleno del hueco de rango $k$. A continuación de $y$ hay un bloque real de masa al menos
$$
 m_*=\kappa W\quad\text{en P},\qquad m_*=a_2W\quad\text{en M}.
$$
Esto vale por los dos extremos de los paquetes, las cotas de los individuales y la guardia final.

El primer término de (2) varía a lo sumo $3h+1$ por CA, §6. Para precisar la aplicación, se agrega una sola letra de masa fija $w$ a su color. Los recuentos del mismo rango son idénticos o cambian una letra del color del bloque con zona por otra del color que creció. Esto solo usa el entrelazado de los parámetros. La media de este último color cambia en a lo sumo $h$ dividido por su cantidad nueva. En el caso de intercambio, el centro con zona tiene peso entre $w-1$ y $w$, por lo que las medias implicadas difieren en a lo sumo $2h+1$. No se necesita que el bloque de zona sea máximo entre las masas fijas de paquetes.

El segundo término de (2) varía a lo sumo ocho. En efecto $Z_n$ cambia en a lo sumo cuatro y para $n\ge2$ se tiene $Z_{n-1}\le4n$ y el cambio de fracción es a lo sumo $1/n$. Para $n=1$ ambas fracciones son cero. El último término varía a lo sumo cuatro porque el indicador es el mismo. Restituyendo las entradas exteriores de §5, resulta
$$
 |z-y-A|\le2E+12l+2q+3h+40 .
$$
Aquí $2E+12l+3h+42\le\varepsilon W/10$, usando $\sqrt l\ge10^5/\varepsilon$, $l\le\varepsilon W/10^5$ y $7\sqrt l+2\le9\sqrt l$. En P el error es a lo sumo $\varepsilon W/10$ frente a $\varepsilon W\le A\le\kappa W/100$. En M es a lo sumo $\varepsilon W/10+2\kappa W$ frente a $10^5\kappa W\le A\le a_2W/100$.

Así $0\le z-y\le m_*-1$. La zona entera de longitud a lo sumo uno está dentro del bloque que sigue a $y$. Los posibles cortes internos de un paquete quedan después de la zona o en su extremo. Todas las ventanas han quedado probadas para las contracciones reales, incluso en las filas de enlace y con el último centro de peso arbitrario.

La entrada y el [Teorema 1 de la raíz](../../RESULTADO.md) dan la serie y la pureza. La inducción mantiene el primer centro y la salida solicitada. $\square$

[Primera revisión independiente](REVISION_UMBRAL_ABSOLUTO.md) y [segunda](REVISION_UMBRAL_ABSOLUTO_B.md). Se precisó el caso de rango menor que tres en el paso inductivo. [Control local](rev_umbral_absoluto.py) y [registro](rev_umbral_absoluto.log).
