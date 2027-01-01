# Caminos con dos colores en las aristas y parejas en los extremos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos la geometría de [Emparejamientos de centros](MATCHING_EXTERIORES.md), en adelante EC. Hay dos clases no vacías $B,C$ de tamaños $b,c$ y pesos $\beta\ge\gamma$, con pesos enteros positivos. Los centros tienen pesos enteros al menos $\beta$. El matroide es simple de rango tres. Las rectas de al menos cuatro puntos están en $C$. No hay ternas con tres centros. Una terna de dos centros determina una arista entre ellos marcada con el color de su tercer punto. Suponemos que las componentes de este grafo son caminos o puntos aislados. **Las marcas pueden cambiar arbitrariamente dentro de un mismo camino.**

Para cada centro $a$ ponemos $s_a=\#aBC$ y $u_{ai}=\#aii$ para $i=B,C$. Denotamos por $b_i$ el tamaño de la clase $i$, por $M$ el mínimo de los dos tamaños y por $k$ la cantidad inicial de mixtas de las filas de $B$ en EC, §5. Orientamos cada camino desde uno de sus extremos al otro. En un centro que recibe arista llamamos $i$ a la marca de esa arista.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura en cualquiera de las tres situaciones siguientes.

1. Todos los $s_a$ son cero. Aquí no hay restricciones adicionales.
2. $M\ge7$, $s_a\le M-4$ para todo $a$ y existe una orientación de los caminos para la cual, en cada centro que recibe arista,
   $$
   u_{ai}\le \left\lfloor\frac{b_i-s_a}{2}\right\rfloor-1. \tag{1}
   $$
3. $M\ge3$, $k\ge3$ y, para todo centro $a$ y **ambos** colores, $2u_{ai}+s_a\le b_i-2$.

En todos los casos se puede dar peso positivo libre a un aislado, poniéndolo al final. También sirve un extremo final de alguno de los caminos si la orientación elegida lo deja último y se pone su camino al final.

En (1) queda siempre una letra libre de color $i$ por la arista entrante. Por eso (1) solo agrega una condición si las ternas $aBC,aii$ dejan una única letra libre de $i$. En un vértice interno con dos marcas iguales la condición es automática, pues los dos puntos de ese color en las aristas incidentes deben ser distintos. Para un camino monocromo la única verificación adicional de (1) es en el extremo que se elige como final. En particular la condición de (1) es automática si $b_i-s_a$ es par en cada llegada del color $i$.

La nota EC permite todas las frecuencias si ninguna arista comparte un centro con otra. [Estrellas](ESTRELLAS.md) permite muchas aristas de una misma marca alrededor de una raíz. Aquí se ordenan los centros siguiendo caminos y se obliga a que cada pago utilice precisamente el centro recién insertado.

## 2. Colocación de los centros

En el orden de inserción de los centros ponemos cada camino seguido y respetamos la orientación elegida. La arista que llega a un centro se paga en su fila mediante la pareja del centro anterior con una letra inferior. Es la única arista que se paga en esa fila. De una fila a la siguiente se abre el pago anterior. Las letras de centros más antiguos quedan sueltas y se mantienen en su posición relativa.

En la situación 1 usamos la misma frontera que en EC, §7. El centro recién insertado se pone en el extremo del intervalo que toca el color requerido por su arista, si la hay. La regla del orden maestro vale porque todos los cierres nuevos usan letras inferiores o el centro que entra. Si el color tiene cantidad impar, la suelta está en esa frontera. Si es par y se usa una letra, basta abrir la pareja del borde. Que el centro que llega se haya usado en la arista anterior no crea una restricción, pues aquel pago fue en su propia fila entre su predecesor y una letra inferior.

Para las otras dos situaciones usamos un núcleo variable y dos porciones fijas, una a cada lado. En la situación 2 el orden antes de intercalar letras de centros es
$$
 [BB]\ [CC]\quad|\quad \text{núcleo}\quad|\quad[CC]\ [BB].
$$
En la situación 3 usamos
$$
 B\ C\quad|\quad\text{núcleo}\quad|\quad C\ B .
$$
En la segunda disposición los cuatro símbolos de los lados son sueltas. En cada lado reservamos para cada grupo de letras iguales el lugar inmediatamente exterior a él, en el sentido de alejarse del núcleo. Así, en el primer lado hay un lugar antes de las $B$ y otro entre las $B$ y las $C$. En el otro lado se refleja la regla. En cada uno de estos cuatro lugares pueden acumularse centros.

Usamos la familia de [Exteriores con pesos propios](EXTERIORES_PESOS.md), en adelante EP, con $b',c'$ letras en el núcleo. Estos tamaños se obtienen restando cuatro letras de cada color en la situación 2 y dos en la situación 3. En toda fila llevamos las $s_a$ parejas mixtas en el núcleo. En la situación 2 el cupo de puras de cada color sumando núcleo y lados es
$$
 \left\lfloor\frac{b_i-s_a-4}{2}\right\rfloor+2
 =\left\lfloor\frac{b_i-s_a}{2}\right\rfloor.
$$
Se pierde un único lugar del color marcado en una fila con pago de arista. Alcanza por (1). En la situación 3 las cantidades pedidas caben ya en el núcleo.

En cada paso entre centros, el núcleo de EP admite algún signo. Usamos el mismo convenio que EC, §2. Si es $-$ se inserta el centro anterior a la izquierda del núcleo y si es $+$ a la derecha. En el lado elegido lo colocamos en el lugar correspondiente al color pedido, tocando el grupo de ese color. Sin pago de arista se usa cualquier lugar de ese lado. Si se trata de una pareja pura que debe aportar una letra, se abre y se usa su letra exterior. Luego se cierra la pareja que paga la arista. Las demás aperturas se escogen según el inventario de la fila.

La ventana del núcleo solo depende del lado, pues su masa es constante. En las porciones de los lados rige el orden maestro. Después de la inserción cada corte viejo queda donde estaba o se corre en el peso $w$ entrante. Si lo tapa un cierre nuevo, se toma el fin o el inicio de la pareja respectivamente, ya que cada letra del cierre nuevo pesa a lo sumo $w$. Las porciones terminan en cortes y el desfase acumulado es el del lado de inserción. Así se respetan todos los cortes, incluso si un cambio de marca lleva a insertar dos centros consecutivos en lugares distintos del mismo lado. El peso de una letra más antigua que queda suelta puede superar $w$.

## 3. Entrada de las filas de B

Suponemos que hay alguna mixta superior, ya que de lo contrario basta la situación 1. Entonces $k<M$ para los tamaños considerados, por EC, §5. La entrada de EP, §4, es combinatoria y funciona con cualquier $k'$ en el intervalo $0\le k'\le\min(b'-1,c')$. Usamos esta entrada en el núcleo. Para el descenso real por las filas de $B$ aplicamos EP, §5, a las palabras completas con $k$ mixtas y tamaños $b,c$.

En la situación 2 tomamos $k'=k$ si $k\le2$, $k'=k-2$ si $3\le k\le4$ y $k'=k-4$ si $k\ge5$. Se tiene $k'\le M-5\le\min(b'-1,c')$ y $k'>0$ si $k>0$. Con $X=[BC]$, los dos grupos de cada lado se pueden copiar abajo o recibir $XX$. Seleccionamos $(k-k')/2$ de los dos lados para recibir $XX$. A la izquierda, hacia $[BB][CC]$, el avance interno es $\beta-\gamma$. A la derecha se llega con ventaja $\beta$ y hacia $[CC][BB]$ el avance interno es $\gamma$. Si el lado se copia, los cortes interiores de las parejas abiertas usan el final a la izquierda y el comienzo a la derecha. No se rompe el contacto de la posible $C$ suelta del núcleo con alguna $X$.

En la situación 3 se toma $k'=k-2$, que satisface $1\le k'\le M-3\le\min(b'-1,c')$. Bajo cada lado se usa una $X$. No hay cortes interiores que comprobar. El contacto se conserva y se dispone de todos los cupos inferiores.

Esto da la entrada a la primera fila de los centros. Los pasos del §2 realizan todas las ternas exteriores a $C$ con sus tres factores de pesos correctos. Se concluye mediante las filas virtuales y la serie y pureza de [Extremos](EXTREMOS_TIPOS.md). $\square$

[Revisión independiente](REVISION_CAMINOS_RANURAS.md).
