# Las cantidades de parejas y las posiciones que se liberan

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio

Usamos [BLOQUES_TRES](BLOQUES_TRES.md), abreviado BT, sin la restricción de tres parejas. Sea $N$ simple de rango tres con rectas de hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas, con pesos enteros positivos. Dividimos por $w$ y ordenamos los pesos de las marcas como
$$
 M=a_1\ge\ldots\ge a_r=B,\qquad D=M-B.
$$
En la fila $i$ de pivote marcado quedan $m_i=r-i$ marcas. Llamamos $F_i$ al emparejamiento de las marcas posteriores que forman una terna con $i$. Ponemos $k_i=|F_i|$, en particular $k_r=0$. Un descenso positivo cumple $k_i>k_{i+1}>0$. El salto a cero se trata aparte.

Para cada descenso positivo, sea $z_i$ el número de parejas de $F_i$ cuyos dos miembros siguen en la fila siguiente como individuales. Ninguno se borra ni pertenece a una pareja de $F_{i+1}$. Una individual puede llevar una unidad ordinaria adherida.

Elegimos una partición fija de las posiciones $1,\ldots,r-1$ en bloques de una posición o de dos consecutivas. En cada fila $i$ elegimos un conjunto $A_i$ de $k_i$ bloques de dos posiciones completos en $1,\ldots,m_i$. Los llamamos activos. Pedimos lo siguiente.

- Si $k_i\le k_{i+1}$ entonces $A_i\subseteq A_{i+1}$.
- Si $k_{i+1}=0$ no hay requisito.
- En un descenso positivo, $A_i$ es la unión disjunta de $A_{i+1}$ y los siguientes bloques que se liberan. Son $\ell_i$ bloques de dos que cubren las primeras $2\ell_i$ posiciones de la fila y $s_i$ bloques de dos que cubren las últimas $2s_i$. Se permite cero en cada extremo. Pedimos
$$
 \ell_i+s_i=k_i-k_{i+1},\qquad
 z_i\ge(\ell_i-1)^++(s_i-1)^+,\quad x^+=\max(x,0).
 \tag{1}
$$

**Teorema.** Si existen esas elecciones y
$$
 B\ge D+5,\qquad n\ge\max(22,r(D+2r+2)),
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. La prueba es a mano.

No se acota $k_i$. Cuando se libera a lo sumo un bloque en cada extremo no hace falta saber $z_i$. En ese caso basta el perfil de cantidades $k_i$. En §4 se da una familia explícita. En §5 se permite variar la partición con una hipótesis adicional sobre los pesos.

## 2. Cómo efectuar un descenso

Ponemos las parejas de $F_i$ en los bloques activos y las individuales en las posiciones restantes. Sean $P,R$ las filas $i,i+1$, con $b=a_{i+1}$. Las reglas de BT, §3, piden para cada pareja de masa $h$ de $P$ que empieza en la posición $j$
$$
 H\ge h-b+\{p-q\}.\tag{2}
$$
Aquí $p,q$ son las sumas de masas de marcas anteriores a la posición $j$ en ambas listas, sin unidades ordinarias. La masa $H$ corresponde a la parte que empieza en $j$ en $R$, contando su posible unidad. Las llaves denotan la parte fraccionaria.

En un bloque que sigue activo la desigualdad es automática, pues $2B\ge M+5$. Para un salto a cero copiamos la lista anterior omitiendo la marca borrada, como en BT, §3. Cuando no hay descenso, los bloques que eran activos se conservan y no hay otras condiciones.

En un descenso positivo escribimos $\ell=\ell_i$, $s=s_i$, $d=\ell+s$. Entre las $2k_i$ marcas de parejas anteriores sobreviven al menos $2d-1$ como individuales. Elegimos primero $(\ell-1)^++(s-1)^+$ parejas contadas por $z_i$ usando (1). Las reservamos para que ambas marcas se mantengan juntas en la lista nueva, conservando un corte entre ellas.

En cada extremo utilizado falta todavía una pareja. Para cubrir esos lugares podemos elegir parejas anteriores distintas que no reservamos y que tienen al menos un miembro individual en $R$. En efecto, si se usa un solo extremo, al descontar las reservas queda al menos una individual procedente de las parejas anteriores. Si se usan ambos extremos quedan al menos tres y por tanto proceden de al menos dos parejas anteriores. En cada una de las parejas elegidas distinguimos un miembro que sigue individual.

### Izquierda

Si $\ell>0$ ponemos al principio de $P$ las $\ell-1$ parejas reservadas para este lado. En $R$ sus miembros ocupan los mismos lugares como individuales. Así se igualan los prefijos de marcas y en cada caso el primer miembro alcanza $h-b$ porque el otro pesaba a lo sumo $b$.

En el bloque liberado siguiente de $P$ ponemos la pareja restante elegida para la izquierda. En $R$ empieza allí su miembro distinguido. De nuevo los prefijos coinciden. El segundo lugar se completa con cualquier individual sobrante. El bloque sigue completo en $R$ porque a su derecha hay al menos un bloque que sigue activo.

### Derecha

Si $s>0$ ponemos en el primero de los $s$ bloques finales de $P$ la pareja elegida para este extremo y después las $s-1$ parejas reservadas restantes. Para $R$ la lista final, de longitud $2s-1$, es el miembro distinguido de peso $x$ seguido de las marcas de las $s-1$ parejas en idéntico orden, como individuales. Esta lista empieza en la misma posición que los $s$ bloques finales de $P$ porque se pierde una marca en total.

Para la primera pareja de este tramo, comparar las masas totales de marcas y restar las dos listas finales da
$$
 p-q=x-(h-b)\ge0 .
$$
Así se cumple (2). Para una pareja posterior de pesos $u,v$, aparece $v$ en la posición donde comenzaba la pareja. Los sufijos iniciados en la posición comparada tienen la forma $u,v,L$ y $v,L$ con la misma lista $L$. Por tanto
$$
 p-q=b-u,\qquad u+v-b+\{b-u\}\le v .
$$
Esto vale también si el bloque nuevo quedó truncado.

El resto de los lugares individuales se completa libremente. Hay exactamente $m_i-1-2k_{i+1}$ individuales en $R$. Las posiciones ya prescriptas no se superponen entre sí ni con los bloques que siguen activos. Las parejas de $R$ pueden ocupar sus lugares en cualquier orden. Podemos así elegir sus identidades para el paso que sale de $R$, sin alterar las condiciones de entrada. En particular, para la derecha solo se usó la masa total y el contenido de las últimas posiciones.

La construcción de BT, §5, vale para cualquier partición fija en bloques de una o dos posiciones. Las cuentas solo usan las longitudes de los bloques, sus retrocesos y (2). Se obtienen las ventanas, la serie y la pureza. Esto prueba el teorema. $\square$

## 3. Comprobar las elecciones para una partición

Para una partición y liberaciones fijas se puede verificar la existencia de los $A_i$ mediante un emparejamiento bipartito. Se trabaja por intervalos maximales $u,\ldots,v$ con $k_i>0$. Para cada liberación en el paso $i$ exigimos que los lugares a liberar sean bloques completos de la partición. Creamos una ficha por bloque requerido al entrar, en total $k_u$ en $u$ y $(k_j-k_{j-1})^+$ al entrar en cada fila posterior $j\le v$. Cada ficha tiene por fecha su fila de entrada.

Por cada bloque $C$ liberado al salir de la fila $i<v$ creamos un destino obligatorio $(C,i)$. Recibe una ficha de fecha a lo sumo $i$ y estrictamente posterior a la liberación anterior del mismo bloque en el intervalo, si la hubo. Añadimos un destino opcional $(C,v)$ para cada bloque de dos completo en $1,\ldots,m_v$. Sus fechas admisibles se definen igual. Buscamos emparejar todas las fichas cubriendo los destinos obligatorios. Esto equivale a un emparejamiento perfecto si se añaden fichas de relleno conectadas solo a los destinos opcionales, hasta igualar el número de destinos. Si faltan destinos, la elección falla.

En efecto, una ficha asignada a $(C,i)$ mantiene activo $C$ desde su fecha de entrada hasta $i$ inclusive. $C$ está completo durante todo ese intervalo, porque lo está al terminarlo. Las fechas prohíben duplicar un mismo bloque en una fila. Los conteos de entrada y salida dan exactamente $k_j$ activos en cada fila. A la inversa, cada período de actividad de un bloque en una solución se traduce en una ficha y su destino. El salto a cero permite empezar de nuevo.

## 4. Descensos positivos unitarios no consecutivos

**Corolario.** Mantenemos las hipótesis numéricas del teorema. Supongamos que cada descenso positivo es de una pareja y no hay dos descensos positivos en filas consecutivas. Para cada uno reservamos el bloque final $m_i-1,m_i$. Completamos la partición tomando pares consecutivos de izquierda a derecha en cada hueco y dejando una posición suelta si hace falta. Sea $c(t)$ el número de bloques de dos completos en las primeras $t$ posiciones. Basta que
$$
 k_v\le c(m_v)
$$
cuando $k_v>0=k_{v+1}$. En especial basta $3k_v\le m_v$ en esas filas. Si hay un solo intervalo de filas con $k_i>0$, la condición sobre $c$ es automática.

**Prueba.** Las reservas son disjuntas por la separación de los descensos. En cada intervalo positivo procedemos de atrás hacia delante. En su última fila $v$ ocupamos cualesquiera $k_v$ bloques completos de dos. Si $0<k_i\le k_{i+1}$ elegimos en $i$ un subconjunto del tamaño pedido entre los activos en $i+1$. Si $k_i>k_{i+1}>0$, añadimos a los de $i+1$ el bloque final reservado de $i$, que no podía estar activo en $i+1$ al faltar su última posición. Vale (1) con $s_i=1$.

Para ver la suficiencia de $3k_v\le m_v$, las posiciones que no se usan en los $c(m_v)$ bloques completos de dos no pueden ser consecutivas, salvo la posible situación en que el prefijo corte un bloque reservado por la mitad y deje una posición suelta justo antes. En ese caso el bloque cortado debía terminar en $m_v+1$ y por tanto había un descenso positivo en $v-1$. En particular, podemos contar a lo sumo $c(m_v)+2$ posiciones no cubiertas. Se obtiene $m_v\le3c(m_v)+2$ y así $\lfloor m_v/3\rfloor\le c(m_v)$.

Si el intervalo positivo es único, todos los bloques reservados terminan después de $m_v$. Solo podría faltar una posición para usar los primeros $2k_v$ lugares si una reserva comienza justo en $m_v=2k_v$. Eso exigiría $k_{v-1}=k_v+1$ y $m_{v-1}=2k_v+1$, imposible. Por tanto la partición hecha desde la izquierda da al menos $k_v$ bloques completos. $\square$

## 5. Si los pesos permiten separar todas las posiciones

**Variante.** Si se refuerza la condición de pesos a
$$
 B\ge D+2r+5 ,
$$
se puede prescindir de la partición fija en el teorema. En cada fila $A_i$ será un conjunto de $k_i$ pares de posiciones consecutivas y disjuntas, manteniendo las reglas de inclusión y de liberación de §1. Las demás hipótesis numéricas se conservan. En particular, en el corolario de §4 ya no hace falta la condición sobre $c(m_v)$.

**Prueba.** En §2 los índices de las posiciones fueron individuales. Una pareja anterior o bien se conserva en las mismas posiciones, o bien se abre sobre una individual en su primera posición. En un salto a cero todas se abren sobre individuales. Así (2) sigue valiendo.

Adaptamos la construcción de BT, §5, a una retícula de $r-1$ posiciones de una marca. Dentro de cada pareja se fija un orden de sus miembros, aunque no se trace el corte entre ellos. En cada fila consideramos incluso el inicio ficticio correspondiente al segundo miembro de cada pareja activa. En la primera fila de marcas usamos $s_1=r$. Cada inicio posterior es el primero congruente módulo uno con la suma de las marcas anteriores en la lista y situado a distancia al menos $M+r+2$ del anterior. Al cambiar de fila cada inicio que se conserva, incluso uno ficticio, retrocede $\{p-q\}$ para las sumas de pesos de marcas anteriores a esa posición. Se conservan los residuos necesarios. Los inicios siguen siendo no negativos y las distancias entre consecutivos están en
$$
 [M+2,M+2r+3).
$$
Una individual empieza en su posición. Una pareja fusionada empieza en su primera posición y cubre como máximo $2M$ de masa. Se ignora el inicio ficticio. Las distancias garantizan huecos no negativos y los residuos los hacen enteros.

Si hay $q$ marcas antes de la última parte marcada, el coste hasta su inicio es a lo sumo $r+q(D+r+3)$. A lo sumo se añade una unidad adherida a la última parte. En consecuencia basta
$$
 r+(r-2)(D+r+3)+1\le n-(r+2).
$$
Se rellenan los huecos como en BT, §5.

Las parejas anteriores cumplen la ventana por (2). Para una individual anterior con unidad adherida que empieza en $x$, la prohibición tiene largo a lo sumo uno. Si sigue existiendo una parte marcada que empieza en esa posición de la lista, su retroceso es menor que uno y su masa es al menos $B$. Si la posición pasa a ser la segunda de una pareja, el inicio de la pareja está a la izquierda de $x$ a distancia menor que $M+2r+4$. Su masa alcanza $2B\ge M+2r+5$, por lo que cubre la prohibición entera. Si desaparece la posición, era la última. Todas las partes marcadas nuevas empiezan antes de $x$. Todo corte nuevo posterior a $x$ es congruente con la masa total nueva, igual que el extremo derecho de la prohibición. Esto basta por la longitud a lo sumo uno. Las restantes verificaciones son las de BT.

En §4 se puede iniciar cada intervalo positivo por su fila final con cualesquiera $k_v$ pares disjuntos de posiciones consecutivas. Existen por $2k_v\le m_v$. Al retroceder, añadir el bloque reservado de una caída positiva podría solaparse en su primer lugar con un bloque de la fila posterior. Para evitarlo tomamos en la fila final los primeros $2k_v$ lugares, repartidos en pares, y en cada paso hacia atrás mantenemos solo pares de ese intervalo positivo. Las reservas de sus descensos son disjuntas entre sí. No tocan los primeros $2k_v$ lugares, por la misma cuenta del fin de §4. Así sirve la construcción sin ninguna condición entre intervalos positivos distintos. $\square$

## 6. Obstrucción del criterio

Dos descensos positivos consecutivos que pretendan liberar cada uno la última pareja exigen a la vez los bloques $m_i-1,m_i$ y $m_i-2,m_i-1$ en la fila $i$. Se solapan en una posición. Hacer variable la partición no repara esa exigencia, pues la segunda pareja ya debe estar activa antes del primer descenso. En ocasiones sirve liberar también por la izquierda. El criterio no garantiza posiciones compatibles para todo perfil.

[Revisión independiente](REVISION_PERFIL_BLOQUES.md).
