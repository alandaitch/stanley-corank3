# Segunda revisión de Testigos entre los predecesores por peso

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel, sin consultar código ni otros dictámenes sobre esta nota. No hay prueba general de la conjetura.

Dictamen favorable para [Testigos entre los predecesores](DOS_PREDECESORES.md), tanto para rectas arbitrarias como para la versión de rectas de hasta tres puntos. La garantía de salida de la segunda versión es la cota por el máximo peso individual previo al último punto.

## Ronda 1. Orden y cotas heredadas

Se fija de una vez el orden total compatible con los pesos, incluidos sus desempates. En cada restricción se usa el orden inducido para decidir quiénes son los predecesores. La pila puede utilizar otro orden interno. El punto reservado para el final de la restricción es el último en el orden inducido.

En cada terna vale $Lx\le z$. Si se aplica la condición por el segundo peso, $Lx\le y\le W$ donde $W$ es el máximo individual sin el último global. En la otra rama basta un solo predecesor de $p$ de peso suficiente para obtener $Lx\le W$. Esto incluye la excepción del último global y toda la versión de rectas cortas. Por tanto en cualquier parte de una recta el tercer peso en orden descendente es a lo sumo $W/L$ y $Lw_{i+2}\le w_i$. Sumando por pares, la cola desde el tercero pesa a lo sumo $2W/(L-1)\le W/(10C)$. Si toda la parte pesa individualmente a lo sumo $A$, su masa es a lo sumo $2A/(1-1/L)<3A$. Son las dos cotas de [Testigo intermedio](TESTIGO_INTERMEDIO.md). No se necesita que los predecesores usados para acotar una terna estén en su recta.

El criterio anterior queda incluido. Un testigo con peso entre $Lx$ y $z/L$ es estrictamente anterior por peso a $p$, da $L^2x\le z$ y no supera $z/2$. En el ejemplo con dos testigos del mismo peso $L^2$ que $p$ se los ordena antes de éste. No hay entonces punto del único peso $L$ que serviría para esa terna en la condición anterior.

## Ronda 2. Intervalo vacío y extremos de la aplicación superior

El intervalo vacío separa estrictamente los inferiores de los superiores. El último global $f$ pertenece a los superiores y otro de ellos tiene peso $W$. Al aplicar [Cociente acotado](COCIENTE_ACOTADO.md) se usa $K'<3a_iW$ por la cota de la ronda 1, cuando hay inferiores. Así $d_i W=10C_{1/d_i}a_iW$ alcanza para la aplicación y de sobra para $w(u)>2K'$. Cuando no hay inferiores la lista es uniforme por ausencia de tres superiores colineales y se resuelve directamente.

En la rama con auxiliares se conserva el primer superior del orden. Si no había tramos anteriores y se adelanta el auxiliar pesado, el ajuste con el segundo centro original evita cambiar la entrada. En la rama sin auxiliares se conoce de antemano el centro $g$ elegido por su masa de bloque en la palabra de $f$. El único cambio de orden en [Salida máxima de NF](SALIDA_MAXIMA_NF.md) es retirarlo de su lugar para ponerlo penúltimo. Si era el primer superior y hay al menos dos superiores no libres, el nuevo primero $u$ es el segundo del orden original de éstos. Su bloque en la palabra final pesa al menos $w(u)$ y el de $g$ a lo sumo $w(g)+K'$. Por maximalidad de este último,
$$
 w(g)\ge w(u)-K'>w(u)/2 .
$$
Esto incluye el empate $w(g)=w(u)$. Si solo hay un superior no libre, sigue siendo el primero y no se omite ningún predecesor.

En el llamado inductivo a los inferiores con $u$ como último se retira el antiguo $f$. Una terna que termina antes de $u$ conserva todos sus predecesores originales. Si termina en $u$ y usaba la condición de los dos predecesores, se pierde a lo sumo uno. Si en cambio usaba uno de peso a lo sumo $z/2$, el omitido no puede ser ése. La desigualdad estricta anterior cubre también un testigo de peso exactamente $z/2$. En los dos casos sobrevive el predecesor necesario para la excepción del nuevo último. La desigualdad $L^2x\le z$ es invariable. No se traslada la excepción del antiguo último a una terna interior, porque el antiguo último se retiró.

## Ronda 3. Salida débil para rectas cortas

Para rectas de hasta tres puntos, cada reserva de enlace por dos centros es vacía o una letra individual. El bloque extremo prometido por la inducción alcanza su masa. La entrada débil solo necesita cubrir la zona por tamaño. La proyección se conserva porque se recibe la palabra del primer centro en el orden de la pila inductiva, salvo posible inversión conjunta.

En la rama con auxiliares la salida de masa máxima disponible en [Salida máxima de CA](SALIDA_MAXIMA_CA.md) ya es suficiente y conserva al primero. En la rama sin auxiliares se mantiene el orden por peso, eligiendo como $g$ al último centro antes de $f$. El último por peso pertenece al grupo superior de Número de franjas. Todas las longitudes auxiliares siguen en orden. En dos sectores, la reserva del paso anterior cubre la zona de $g$ en el exterior bajo y los demás centros usan únicamente la cota uno y la longitud común de los bloques peligrosos. En la última fila por promedios, al apartar a $g$ y centrar por $x_{m-1}$, queda suma cero porque la masa restante es $S_{m-1}-r_{m-1}$. No se usa que la adherencia de $g$ sea la mayor. Las mismas cotas para las sumas parciales verifican la ventana aun si la zona de otro centro es mayor que la de $g$. Con un único centro no libre basta la reserva inicial. El bloque expuesto pesa al menos $W$, pero este argumento no obliga a que sea el de mayor masa.

El primer superior es por tanto el primero del orden inicial en ambas ramas de esta versión. Tras conservar los inferiores y añadir ese punto, se conservan todos sus predecesores. Esto permite el testigo único en todas las ternas de la segunda condición.

## Ronda 4. Cuatro intervalos ocupados e inducción completa

En la rama de los cuatro intervalos se conserva el segmento de pesos estrictamente menores que $W/2$ y se agrega el centro adelantado, de peso $z\le W$ y mayor que todos los del segmento. En efecto, como en [Separación por terna](SEPARACION_POR_TERNA.md), pesa al menos $W-\delta W$ con $\delta=1/(10C)$. Se retira nuevamente el último global. Si una terna restante termina en el nuevo último y usa $L^2x\le z$, tenemos
$$
 Lx\le z/L\le W/L<a_1W .
$$
El centro del primer intervalo pesa al menos $a_1W$ y a lo sumo $W/10$. Pertenece al segmento inicial y sirve de predecesor sin importar cuáles fueran los testigos originales. Si la terna pertenece al segmento, todos sus predecesores se conservaron. La rama ofrece el extremo de masa máxima aun para la versión de salida débil.

Los dos llamados reducen estrictamente la cantidad de puntos y conservan el último requerido para cada orden inducido. En rango inferior a tres basta la palabra de un bloque cuando hay letras, con la convención del vacío para el comienzo de la pila. Las cotas de masa de la ronda 1 no cambian las ventanas, el relleno ni el caso de base vacía de Testigo intermedio. Por los enlaces de las pilas reales se obtiene la conclusión de ambas versiones. No quedan objeciones pendientes.
