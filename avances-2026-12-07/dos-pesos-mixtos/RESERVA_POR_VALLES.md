# Repeticiones de mixtas en cualquier número de filas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Obstrucción al corte universal

Partimos de [Tres sobre dos, §§3–5](TRES_SOBRE_DOS.md). Sean $L=[BB],S=[CC],X=[BC]$, con pesos $\beta\ge\gamma>0$. Para un prefijo de estas letras contamos $n$ letras y $m$ de tipo $B$. Usamos el test de avances en $\{0,1\}^2$ con todas las puras del origen abiertas y todas las del destino cerradas. Esto da aumentos de masa entre cero y $\beta$, por la fórmula $\gamma\Delta n+(\beta-\gamma)\Delta m$. Se permiten todos los empates, y las letras superiores que agregue el resto de la fila no afectan los incrementos locales.

En una transición entre dos marcas sean $n_i,d_i\in\{0,1\}$ los avances de las coordenadas $n,m$ hasta la marca. Para una copia interior binaria, uno significa $XX$, cero significa $LS$ o $SL$. Supongamos que las marcas ya están fijas y que se quiere aceptar simultáneamente **toda** palabra binaria de las filas con la misma elección de esas marcas.

Esto es imposible desde cuatro filas, dentro de ese criterio. En efecto, de $XX$ a puras se fuerza $LS$ si $d_i=0$ y $SL$ si $d_i=1$, al comparar el corte en dos letras. En el sentido contrario se requiere el valor opuesto. No se puede pasar de $LS$ a $SL$ ni al revés porque ese mismo corte cambia en dos el número de letras $B$. Así, $1010$ obliga a $d_1\ne d_2$, $0101$ a $d_2\ne d_3$ y $1001$ a $d_1\ne d_3$. No hay tres bits distintos. Este argumento tampoco depende de los indicadores de las letras superiores.

Las máscaras que realmente se obtienen por umbrales de una misma lista $t_0,\ldots,t_{N-1}$ son otra cuestión. Si se consiguen marcas con $n_i=d_i=1$ en las subidas estrictas de $t_i$ y $n_i=d_i=0$ en las bajadas y los empates, bastan para todas las máscaras simultáneamente. Para cada umbral usamos $XX$ al alcanzarlo y siempre $LS$ donde no se alcanza. Las cuatro transiciones posibles cumplen entonces la tabla de Tres sobre dos. Queda la cuestión de producir las marcas. El siguiente procedimiento evita fijarlas en el núcleo.

## 2. Una pareja de reserva por valle

Sean $t_0,\ldots,t_{N-1}$ enteros no negativos cualesquiera, $M=\max_i t_i$. Tras borrar los empates consecutivos, llamamos $v$ al número de mínimos estrictos interiores. Equivalentemente son las rachas ascendentes precedidas por una bajada. Siempre $v\le\lfloor(N-1)/2\rfloor$.

**Lema.** Hay una lista de $N$ palabras sobre $2M+2v$ letras $B$ y $2M$ letras $C$ que cumple a la vez lo siguiente.

- La fila $i$ contiene $2t_i$ bloques $X$, $M-t_i+v$ parejas $L$ y $M-t_i$ parejas $S$.
- Cada corte de la palabra vieja con todas sus parejas puras abiertas tiene un testigo en la nueva con todas sus parejas puras cerradas y avances en $\{0,1\}^2$.
- Se puede usar en cambio el inventario $2M$ letras $B$ y $2M+2v$ letras $C$, con las $v$ parejas adicionales en el color $C$.

Las parejas de reserva ofrecen cada una un cierre puro por fila. Pueden estar todas cerradas o todas abiertas o elegirse por separado. No se pide ninguna suelta que tenga que conservarse libre.

**Prueba.** Utilizamos $M$ posiciones de dos letras de cada color en orden fijo, con fronteras $0,1,\ldots,M$. En cada fila están activas las primeras $t_i$, con el grupo $XX$. Una posición inactiva usa $LS$ o $SL$. Para una bajada se hace $XX\to LS$ en las posiciones que se desactivan. Para una subida se hace $SL\to XX$ en las que se activan. Ambos pasos sirven de forma local sin desplazamiento. En el primero el único corte interior del origen alcanza el final de $L$ con avance $\beta-\gamma$. En el segundo, las tres fronteras interiores de $CCBB$ alcanzan el final de la primera, primera y segunda $X$, con avances $\beta,\beta-\gamma,\beta$. Mantener cualquier grupo tampoco presenta dificultad.

Si la lista empieza subiendo, las posiciones que se activarán en esa primera racha se dejan inicialmente en $SL$. Todas las demás inactivas comienzan en $LS$. Si empieza bajando, todas las inactivas comienzan en $LS$.

Consideremos una racha ascendente posterior a una bajada, desde el valor $r$ hasta el valor $u>r$. Justo antes del primer paso están en $LS$ todas las posiciones $r+1,\ldots,u$, salvo las parejas de reserva intercaladas entre las posiciones. Queremos leerlas todas como $SL$ sin cambiar la palabra ni sus cortes.

Para ello se colocó inicialmente una pareja $L$ en la frontera $u$ por cada racha que acabará en $u$ y necesitará esta operación. Descomponemos el intervalo en subtramos que acaban en una $L$ de reserva, hasta incluir una de las disponibles en la frontera $u$. En cada subtramo sirve la identidad literal de palabras
$$
 (LS)^h L=L(SL)^h .
$$
También vale para $h=0$ cuando hay varias reservas juntas. Como resultado, una reserva se contabiliza ahora en $r$ en lugar de $u$, y todas las fronteras intermedias conservan su número de reservas. Esto no ha sido un paso de la pila, solo una nueva manera de dividir las parejas en posiciones. Las reservas asignadas a rachas futuras siguen disponibles, ya que solo disminuye el número de la frontera $u$ y allí se apartó una por racha.

Durante la subida se activan las posiciones programadas por $SL\to XX$. Al terminar, toda posición que todavía está inactiva usa de nuevo $LS$. Los empates pueden dejar las palabras sin cambios. Los pasos se concatenan dentro de cada fila porque las masas de los grupos que efectivamente se comparan son iguales de un lado y otro. Queda la inducción completa. Para el color $C$, se coloca una reserva $S$ en la frontera $r$ de cada racha y se usa en el sentido opuesto de recorrido la identidad
$$
 S(LS)^h=(SL)^h S .
$$
Esta vez la reserva pasa de $r$ a $u$. $\square$

Si interesa minimizar las reservas homogéneas dentro de este procedimiento, para la opción $L$ alcanza situar inicialmente en cada frontera $j$ el máximo, sobre todos los prefijos cronológicos de las rachas, del número de rachas que terminan en $j$ menos las que empiezan en $j$, incluyendo el prefijo vacío y omitiendo la racha inicial gratuita. Así siempre hay una al efectuar el retiro. Para $S$ se invierten los dos signos.

## 3. Aplicación a un núcleo con letras superiores

El lema sirve como prefijo de cualquier pila de $N$ filas consecutivas cuyas ventanas tengan ancho al menos $\beta$. En el prefijo se comprueban los avances anteriores y todos los cortes del resto de cada fila se desplazan por la misma masa constante. El núcleo no necesita gastar un lugar de inserción ni alterar su palabra.

Por ejemplo, para la última fila $R$ de $B$ y las de una sucesión de centros superiores, sean $x_i$ las demandas de $X$ y $p_i,z_i$ las letras inferiores consumidas por símbolos superiores, reservas o la ausencia inicial de una $B$. Ponemos
$$
 x'_i=x_i\bmod 2,\qquad
 x'_0=2\ \text{si}\ x_0>0\ \text{es par},\qquad
 t_i=(x_i-x'_i)/2 .
$$
La excepción de $x'_0$ conserva una mixta en $R$ siempre que haya que requerir contacto con una $C$ suelta. Sea $M=\max t_i$ y sea $v$ el número de valles de esa lista. En la opción de reserva $L$ exigimos
$$
 b-2M-2v\ge\max_i(x'_i+p_i),\qquad
 c-2M\ge\max_i(x'_i+z_i).
$$
Para reserva $S$ el descuento de $2v$ pasa al segundo lado. Basta construir las filas del núcleo con los inventarios restantes y demandas $x'_i$, manteniendo los mismos símbolos y reservas y el contacto de $C$ en $R$ si corresponde. El lema recupera exactamente las demandas originales, sin perder ninguna capacidad de pura, pues las cantidades de cada color retiradas fuera de las mixtas son pares en cada fila.

Si el núcleo admite agregar parejas puras comunes al final, se lo puede comprobar con tamaños $\max_i(x'_i+p_i)$ y $\max_i(x'_i+z_i)$, cada uno aumentado en cero o uno para respetar la paridad requerida. En efecto, el desplazamiento al final de cada fila es el ancho del paso, y un corte interior que se pierde al cerrar una pareja puede usar el comienzo de ella con un avance reducido por $\beta$ o $\gamma$. En particular, si hay $h$ centros superiores, las últimas $h$ filas tienen a lo sumo $h-1$ letras superiores y consumen a lo sumo $h-1$ letras de un color inferior por sus parejas con superiores y sus reservas por centros posteriores. La fila $R$ consume una $B$. Cada tamaño del núcleo es así a lo sumo $\max(h-1,1)+3$. Para $h$ fijo y la holgura de inventario indicada se reduce a una tabla finita, sin dependencia de las magnitudes de las $x_i$ ni de las razones de pesos.

La reducción concierne a los perfiles de esas filas. Las cantidades de ternas de la base se cuentan con los inventarios originales. La bajada de $R$ con contacto y el arranque monocromo siguen [Dos sobre dos, §5](DOS_SOBRE_DOS.md). No se afirma que cualquier núcleo resultante tenga una cadena de palabras. Esa proposición adicional depende de los perfiles superiores.

## 4. Optimalidad en prefijos autónomos

Consideremos el mismo test de avances en $\{0,1\}^2$ en una familia de palabras de inventario constante $2M+2p$ letras $B$ y $2M+2q$ letras $C$, con todas las puras disponibles para cierre. En particular todos los bloques tienen dos letras antes de elegir aperturas. Se piden alternativamente $2M,0,2M,0,\ldots,2M$ mixtas con $v$ valles, en $2v+1$ filas. Si $M$ es suficientemente grande según $v$, necesariamente
$$
 p+q\ge v .
$$

En efecto, sea $s=p+q$ y supongamos $s<v$. Todas las filas tienen $2M+s$ bloques. En cada una de las $v+1$ filas de demanda máxima hay solo $s$ bloques que no son $X$. Para $2M+s>(v+1)s$ existe un índice de bloque $j$ que lleva $X$ en todas las filas de máximo. Por ejemplo basta $2M>v(v-1)$.

En la frontera tras $k$ bloques el prefijo tiene $2k$ letras. Su testigo con la nueva fila cerrada solo puede tener la misma longitud par, de modo que el número $m_i(k)$ de letras $B$ allí es no decreciente en $i$. Tomemos las dos fronteras $j-1,j$. En una fila de máximo sus recuentos difieren en uno y alguno es impar. En la fila siguiente de demanda cero los dos son pares. Por lo tanto, entre cada dos máximos sucesivos al menos una de las dos fronteras ha aumentado estrictamente. Como en ambos máximos los dos recuentos difieren en uno, ambos aumentaron estrictamente.

Sin embargo, en una fila de máximo se tiene $-q\le m_i(j)-j\le p$, porque hay $p$ parejas puras de $B$ y $q$ de $C$. La frontera $j$ puede aumentar a lo sumo $s$ entre el primer y el último máximo. Esto contradice $s<v$. La cota concierne a un prefijo autónomo con todas las puras y el test simbólico de dos coordenadas. Permitir marcas variables o cambiar el criterio de pesos puede evitarla.

[Revisión independiente](REVISION_RESERVA_POR_VALLES.md).
