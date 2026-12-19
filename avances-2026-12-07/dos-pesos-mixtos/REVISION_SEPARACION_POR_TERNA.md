# Revisión de la separación local en cada terna colineal

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Separación por terna](SEPARACION_POR_TERNA.md) a mano, sin programas ni dictámenes de terceros. Usé los textos de [Cociente acotado](COCIENTE_ACOTADO.md), [Umbral absoluto](UMBRAL_ABSOLUTO.md) y las pruebas de salida máxima para [CA](SALIDA_MAXIMA_CA.md) y [NF](SALIDA_MAXIMA_NF.md). En la salida con auxiliares de CA intervine en la redacción de la nota auxiliar.

## Primera ronda. Alcance de la hipótesis

En una recta ordenada por pesos decrecientes, incluso de una restricción, la terna de índices $1,i,i+1$ da $Lw_{i+1}\le w_i$ para cada $i\ge2$. Iterando y sumando la serie, la cola estricta después de $i$ mide a lo sumo $w_i/(L-1)=\delta w_i$. No se ha pedido $Lw_2\le w_1$ y se admiten empates entre los dos primeros. Es importante la referencia a todas las ternas contenidas en rectas mayores para deducir estas cotas en las restricciones.

Si $f$ es cualquier máximo prescrito y $W$ el mayor de los otros pesos, el segundo peso de cada recta es a lo sumo $W$. La afirmación vale también si $f$ pesa mucho más que $W$ o si es uno entre varios máximos. En particular no hay tres puntos de masa mayor que $\delta W$ en una recta, y con dos de ellos toda la masa restante no supera $\delta W$. Para una recta de dos puntos la cola es vacía.

La condición es hereditaria y los umbrales son constantes absolutas y finitas. El ejemplo con potencias distintas admite exponentes enteros no negativos. Las constantes de Número de franjas que definen $C_R$ dan $F_s$ entero y $\eta_s$ recíproco de entero. Por las fórmulas de CA, $C_R$ es entero, y las elecciones sucesivas de Umbral absoluto dan $a_i$ recíprocos de enteros y $C$ entero. De ahí que $L$ también sea entero.

## Segunda ronda. Caso de intervalo vacío y entrada recursiva

Por definición de $C$ se tiene $\delta\le a_i/10<d_i$. Un intervalo vacío separa a todos los puntos y deja entre los superiores al menos a $f$ y a otro punto de peso $W$. En consecuencia la aplicación recursiva a los inferiores más un superior siempre usa menos puntos. Si no hay inferiores, la ausencia de tres superiores en una recta hace uniforme al matroide. El orden no decreciente hasta $f$ sirve con las letras individuales en cualquier orden porque ninguna supera la ventana correspondiente. Se puede terminar con una máxima en un borde.

Cuando hay inferiores, en la recta restringida a un superior y sus inferiores se usa (2) a partir del segundo elemento de **esa** restricción. Si el grupo no está vacío, su masa es menor que $(1+\delta)a_iW$. Esto incluye el caso de un solo inferior en la recta. Con $R=1/d_i$ y $B=d_iW$ el umbral está garantizado por
$$
 C_{1/d_i}(1+\delta)a_iW=(1+\delta)d_iW/10\le d_iW .
$$
Entre los superiores distintos de $f$ los pesos están en $[B,RB]$.

Verifiqué la dependencia del orden respecto de las dos primeras posiciones. La rama de CA con auxiliares conserva los dos primeros del orden de pesos. En la otra rama, la salida de NF puede desplazar al penúltimo lugar un centro que antes estaba entre esos dos. Ambas elecciones se conocen por las rectas y pesos antes de construir el ideal de entrada. Se usa la inducción con el primer superior $p$ que resulte, que es máximo entre los inferiores y él mismo. Para el segundo elegido, el grupo de la recta por ambos es, si existe, uno de los bloques de la palabra de $p$ sobre los inferiores. Un bloque extremo máximo alcanza su masa aun cuando sea otro grupo. Esto incluye la situación de un solo superior no libre, con $f$ en segundo lugar.

La pila inductiva proporciona la proyección del ideal **antes** de $p$ y la palabra que va a recibirlo. En rango menor que tres el ideal es vacío y la palabra sobre los demás puntos colineales consta de un solo bloque. No se ha exigido a una misma proyección servir a primeros centros diferentes. En la continuación por CA se inserta $p$ una sola vez y la palabra del libre $f$ contiene ya todos los otros puntos. La salida máxima es por tanto la de la geometría completa.

## Tercera ronda. Escala y punto adelantado en el caso de cuatro intervalos ocupados

Al dividir por $\delta W$ el mayor peso sin $f$ es $M=10C$, y la cola desde el segundo mayor de cualquier recta mide a lo sumo uno. Con el umbral cuatro hay a lo sumo dos centros por recta. Si un bloque contiene uno de ellos en una lista por otro centro, su aporte de base es a lo sumo uno. Si el grupo es ordinario, se aplica la misma cola en la restricción que conserva al centro de la fila y sus puntos de base, de modo que el grupo pesa menos que $4(1+\delta)\le5$. Esto vale también si un centro aún no incorporado está en la recta original.

Los cuatro intervalos ofrecen centros distintos, pues son disjuntos y el menor peso que garantizan es $\varepsilon M\ge10^5l>4$. Todos están por debajo de $M/2$. En la palabra de $f$ el bloque de una letra de masa $M$ pesa al menos $M$, y un ordinario no puede llegar a esa masa. Todo bloque máximo lleva exactamente un centro $g$ y su peso individual es al menos $M-1$. No es necesario que la letra misma alcance el peso $M$.

La restricción que usa todos los puntos de peso inferior a $M/2$ y a $g$ es propia y $g$ es máximo en ella. Se le aplica la inducción en las unidades originales. En el paso siguiente se agrega la letra $g$, y la recta con el centro de la nueva fila contiene solo puntos de base además de ambos. Este grupo ya estaba entero en la palabra de $g$. La reserva de masa máxima lo cubre. Los demás bloques no exceden la ventana $w(g)\ge M-1$, por las cotas $M/2+1$ y cinco. Se puede reordenar todo el resto desde esa primera palabra con $g$ como letra.

El orden de los posteriores a $g$ deja que una letra distinta de él, incluso una de peso exactamente $M$, se agregue después. En todos esos pasos $w\in[M/2,M]$ y ninguna letra de centro salvo quizá $g$ pesa más que $w$. El bloque fijo de $g$ en su extremo solo necesita proteger desde ese borde una longitud a lo sumo $w(g)+1-w\le w(g)$, que alcanza el bloque antiguo de $g$. Esto abarca tanto el caso sin ningún paso posterior como el de varios pesos máximos iguales.

## Cuarta ronda. Uso de Umbral absoluto sin la hipótesis global de escala

Revisé los usos de la cota inferior global de pesos de Umbral absoluto en su construcción de cuatro intervalos. La inducción anterior ya se hizo con la hipótesis de ternas. Para la parte restante se necesitan las guardias y auxiliares, las ventanas de tamaño al menos $M/2$, los límites sobre los aportes, el presupuesto de masa para compensar a los medianos y las desigualdades de margen. No se requiere que cada punto de peso al menos cuatro tenga peso al menos $C$ en estas unidades.

En el caso P cada paquete trae hasta tres grupos de base de masa a lo sumo uno cada uno. El peso fijo del paquete está por debajo de $(2/3+\kappa)M<M$, y sus extremos miden al menos $\kappa M$. Sus bloques separados no tienen zonas, pues cada centro de ese paquete es menor que $M/3$. Los únicos bloques ordinarios del relleno miden a lo sumo cinco. Por tanto poner $q=5$ en lugar de uno cubre el cambio de redondeo. Se conservan los cortes interiores de los paquetes.

En el caso M, con $2t>r$, $S\ge4t\ge r$ garantiza que al descontar $r$ para la compensación siga habiendo al menos la masa real de base en $D_*=D+S-r$. El tamaño máximo de un bloque libre no supera $\kappa M+1$, que ya es mayor que cinco. Los medianos se colocan en el hueco distinguido y el salto reservado para ellos cubre su masa fija más cualquier aporte real. Los otros centros de peso al menos $M/3$ son individuales y alcanzan la masa mínima de protección de ese régimen.

En ambas ramas el parámetro de masa usada para partir en colores es $M$. La masa fija de la letra $g$ solo interviene en el mismo lado físico de dos palabras comparadas y se cancela. El cambio de aporte de ese bloque cuesta a lo sumo uno. Cada interior con zona es individual y su peso fijo pertenece a $(w-1,w]$. Así la variación de las medias de colores en el intercambio sigue acotada por $3h+1$. Las fórmulas de cuotas, desvío por adhesiones y reflejo del rango distinguido usan solo los límites anteriores. Con $D=0$ no hay adhesiones ni ordinarios de base, y siguen siendo válidas. Con $n=0$ interiores en el origen se usa el único hueco, como en Umbral absoluto.

## Quinta ronda. Cierre y salida máxima

La cota
$$
 2E+12l+2q+3h+40
$$
es la suma de dos errores internos de $E+6l+q+12$, la variación de medias $3h+1$, los costes de fracción y salto ocho y cuatro y el error exterior tres. En el régimen P solo aumenta en ocho respecto de Umbral absoluto. Por $M=10C$, $\sqrt l\ge10^5/\varepsilon$ y $l\le\varepsilon M/10^5$, el límite $\varepsilon M/5$ alcanza. Frente al desplazamiento $\gamma\in[\varepsilon M,\kappa M/100]$ la zona de longitud a lo sumo uno sigue dentro del primer bloque real de masa al menos $\kappa M$ que sigue al corte comparado. En M sirve la cota anterior de $\varepsilon M/10+2\kappa M$ frente a $\Gamma\in[10^5\kappa M,a_2M/100]$ y la masa mínima de protección $a_2M$.

Los pasos han conservado bloques de las rectas reales. La elección de $g$ se hizo sobre la palabra completa de $f$, que depende de los pesos y de las rectas y no del orden utilizado hasta llegar a $f$. Al mantener el bloque de $g$ en el extremo se garantiza por ello el máximo requerido, incluyendo todas sus adhesiones. El caso de intervalo vacío ya da la misma propiedad. El cierre con las ventanas y la proyección produce una pila y por el Teorema 1 la serie y pureza solicitadas.

**Dictamen favorable.** No encontré objeciones pendientes a la hipótesis local ni a la salida inductiva. El argumento no cubre ternas que incumplen la separación entre el menor y el segundo peso.
