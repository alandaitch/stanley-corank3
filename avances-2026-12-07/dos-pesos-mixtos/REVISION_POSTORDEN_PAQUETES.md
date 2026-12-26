# Revisión de Postorden con ternas de un centro

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Postorden con ternas de un centro](POSTORDEN_PAQUETES.md) a mano, sin consultar programas del autor.

## Ronda 1. Incidencias y preparación

Al no haber tres centros colineales, todas las parejas en la palabra de un centro son ordinarias o corresponden a sus vecinos anteriores. En el postorden del bosque estos últimos son los hijos. El presupuesto de una marca por paquete se usa solo entre los hijos de un mismo progenitor, y no entre todas las aristas incidentes al centro. Para cada arista el par formado por el progenitor y la marca ya está en su terna, de modo que no puede unirse en otra terna con un punto de la base. Esa marca es individual en la lista ordinaria de esa fila.

En cada paquete debe respetarse la posición del bloque que se usa ahora y preparar a lo sumo un bloque para la fila siguiente. Cuando coinciden se conserva ese extremo, y si son distintos existen dos extremos porque hay al menos dos bloques. El bloque que contiene la marca futura puede ser una pareja ordinaria. Su masa sigue siendo suficiente y no se abre al hacer la comparación. Abrir al comienzo de una transición las parejas con hijos solo agrega cortes de origen sin alterar la validez de los que ya existían.

En particular, si un hijo cruza localmente su paquete para pagar en el extremo opuesto, cambia de hueco solo una letra cuyo pago queda completo. Los centros pendientes siguen entre los mismos paquetes. La próxima preparación usa el orden local de la lista después de abrir ese pago y no necesita conservar la posición de la letra ya pagada.

## Ronda 2. Redondeo y tamaños

Señalé que en el lema de redondeo hay que tomar $t,d$ enteros, como ocurre en todos los pasos. La versión revisada explicita ambos. Sin esa precisión, con cortes $0,2$ y $W=1$, para $t=1$ y $d=1/2$ no existiría el corte pedido. Para enteros, el intervalo de búsqueda contiene $t$ y tiene $W+1$ posiciones. Si no contiene los extremos disponibles, está entre ellos. Un hueco de longitud como máximo $K$ deja a lo sumo $K-1<W+1$ enteros interiores. El caso de igualdad $W=K-1$ queda incluido.

En un paquete no individual toda letra figura en alguna pareja del grafo de base. Su peso es por tanto menor que el de esa pareja, y cada bloque ordinario de cualquier fila pesa a lo sumo $K$. Un paquete individual admite pesos sin esa cota, pues se usan solo sus dos bordes. Si no hay parejas ordinarias todos los paquetes son individuales. El centro final de peso libre no se utiliza como ventana ni como hijo que deba pagarse.

## Ronda 3. Comparación simultánea

Un hijo no final se introduce al comenzar el subárbol del hermano siguiente, en una hoja sin nuevos cierres con centros. Al añadirlo en el hueco pedido los demás paquetes se desplazan en cero o $W$ y sus cambios ordinarios se redondean. Los huecos solicitados existen porque el paquete de cada hijo no final es distinto del paquete distinguido.

Para $H\,I\,x$ a la izquierda, los cortes de $I$ avanzan en $P=w(x)$ y el final de $x$ mantiene su coordenada. Si la marca se preparó al final de $H$, la masa del bloque antiguo extremo es al menos $u$, de modo que todos los cortes anteriores al final están en $[0,M-u]$. La posición $M-u$ permanece disponible en el destino por ser comienzo de la nueva pareja y el final avanza en $P$. Si la marca estaba al inicio, todo corte positivo antiguo está en $[u,M]$. Al añadir $x$ al bloque inicial, los cortes de ese intervalo de la lista local nueva se trasladan en $P$ y el inicio se mantiene. Es legal usar $d=P$ en el redondeo porque $P\le W$ por la elección del último hijo. Se incluyen $I$ vacío y el intervalo local degenerado. A la derecha la reflexión cambia el avance en su complemento a $W$. En el paquete distinguido se toma $P=W$ y no hay una letra de centro anterior que borrar.

Los tramos ocupados a la izquierda terminan antes del paquete siguiente, y a la derecha comienzan después del paquete anterior. No se disputan ningún hueco ni se cruza el paquete del último hijo. Los extremos se comparan con los mismos desplazamientos que en las listas exteriores. Así los redondeos no acumulan errores y no dependen de la suma de pesos del paquete.

## Ronda 4. Entrada

En [Reducción de pesos, §5](REDUCCION_PESOS.md) se toma la palabra individual obtenida al abrir los bloques ordinarios de la primera fila. Para cada caja determinada por cortes $s_i,s_j$ con $i<j$ basta un corte en $[s_i,s_j]$. Las parejas ordinarias disjuntas no borran dos cortes consecutivos, así que sobrevive alguno. Con rango menor que tres sirve el ideal vacío. Las comparaciones posteriores usan los pesos de los rayos reales y reciben cada arista exactamente una vez en la fila del progenitor.

**Dictamen favorable** tras la precisión de integridad en el redondeo. No encontré otras objeciones.
