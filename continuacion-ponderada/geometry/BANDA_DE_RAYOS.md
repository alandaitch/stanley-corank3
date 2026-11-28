# Reservar una banda vertical para los rayos

El centro $p$ tiene multiplicidad arbitraria.
Los $W$ puntos exteriores comparten una multiplicidad positiva.
Usaremos peso unitario para esos puntos.
Sea $G$ el tamaño del mayor rayo, que colocamos último.
Los demás rayos tienen tamaños $g_1,\ldots,g_q$ y $k=\sum_i g_i=W-G$.
Pongamos $S=\max_i g_i-1$.
Sean $e$ la cantidad de rectas exteriores, $H$ su máxima longitud y $J=H-2$.

**Teorema.** Cuando $H≥3$, bastan las dos condiciones
$$
G-S≥H,\qquad
e+\sum_i\binom{g_i}{2}-kS
≥\lfloor k/2\rfloor+\binom J2+J-1 .
$$
En particular basta $G≥(H-1)(S+H/2)$.
Las demás rectas exteriores pueden tener cualquier longitud entre dos y $H$.
Con $H=2$ siempre existe la pared, pues basta marcar todo el tablero.

**Construcción.** Sea $Q$ el núcleo simple, tras borrar el centro.
Bajo las hipótesis con $H≥3$, tiene rango tres.
En realidad, si todo $Q$ fuese colineal, también serviría directamente el producto.
Construiremos una pila con $k$ pisos para $Q$.
La composición del piso $v$ debe sumar $W-v$, para $1≤v≤k$.
Cada parte de tamaño $a$ determina un salto de $a$ entre cortes sucesivos.
Los cortes internos $c$ producen esquinas $(W-v-c-1,c-1,v-1)$.
Si cada corte superior encuentra abajo $c$ o $c+1$, los pisos quedan anidados.
Todos los máximos de la pila tienen grado $W-3$.

Utilizamos dos zonas consecutivas en cada composición.
La zona inicial tiene suma fija $S$.
Asignamos los primeros $g_1$ pisos al primer rayo y seguimos en ese orden.
Para los $g_i$ pisos de un rayo, el primer salto recorre $g_i-1,g_i-2,\ldots,0$.
Completamos siempre esta zona con unidades y omitimos las partes cero.
Si $S=0$, toda la zona está vacía.
Entre pisos del mismo rayo, el nuevo primer corte encuentra el previo una unidad después.
Los demás cortes conservan sus posiciones.
Al cambiar de rayo, la zona anterior contenía exclusivamente unidades.
De este modo pueden reiniciarse los saltos sin perder anidación.

El rayo de tamaño $g_i$ aporta exactamente una parte de cada tamaño $2,\ldots,g_i-1$.
Ninguna otra parte no unitaria aparece en la zona inicial.
En cada piso de este rayo, el primer salto alcanza el extremo de su intervalo.
Más precisamente, dentro del rayo sea $d=1,\ldots,g_i$ el índice del piso.
El siguiente corte de rayos se encuentra $g_i-d$ unidades después del piso actual.
El primer salto vale al menos $g_i-d$ cuando éste es positivo.
Para un sitio con abscisa máxima $x=W-v-(\text{primer salto})-1$,
el intervalo admisible de cortes es $[v,W-x-1]$.
Así, la proyección sobre altura y abscisa cabe en la escalera del centro.

**Zona restante.** Tiene suma $G-S+k-v$ en el piso $v$.
Tomamos el tablero abstracto de D′ con $K'=G-S$ filas completas y altura $k$.
Para cada $j≥1$ pedimos
$$R_j=\sum_{L\text{ exterior}}(|L|-j-1)^+.$$
El balance del tablero es
$$b'=K'k+\binom k2-2R_1-\sum_{j=2}^J R_j
=e+\sum_i\binom{g_i}{2}-kS.$$
En efecto, contando pares entre rayos obtenemos
$$\sum_{L\text{ exterior}}\binom{|L|}{2}
=Gk+\binom k2-\sum_i\binom{g_i}{2}.$$
Cada exterior contribuye $\binom{|L|}{2}-1$ a la suma ponderada de necesidades.

Verifiquemos las hipótesis del [lema aritmético de D′](../hall/criterio_firmado.md).
Su demostración usa el balance $b'$ y las necesidades numéricas.
No exige que el tablero residual provenga de otra matroide.
Cada exterior toca el rayo máximo en a lo sumo un punto.
Luego $k≥H-1>J$, y $K'≥J+2$ por hipótesis.
Las diferencias de necesidades son los conteos decrecientes de exteriores suficientemente grandes.
Para $2≤i≤J$, sea $\delta$ el número de exteriores con $|L|≥i+1$.
Como existe una exterior de longitud $H$, se tiene $\delta≥1$.
Cada una tiene al menos $|L|-1$ puntos fuera del rayo máximo.
Las intersecciones de estas $\delta$ rectas tienen a lo sumo un punto por pareja.
Contar incidencias repetidas da
$$
 R_i≤k+\binom\delta2-i\delta.
$$
Por tanto $R_i-k≤\delta+(i+1)\binom\delta2$, como pide D′.
La segunda hipótesis del teorema garantiza su margen de área.
Concluimos que existen cadenas residuales con esas necesidades y su anidación correspondiente.

Cada exterior $L$ aporta globalmente una parte de cada tamaño desde dos hasta $|L|-1$.
En efecto, las partes de tamaño al menos $j+1$ totalizan $R_j$ sobre los pisos.
La diferencia de dos conteos sucesivos fija la cantidad exacta de cada tamaño.
Agregamos estas composiciones al final de las zonas iniciales.
Sus cortes se trasladan $S$ unidades en todos los pisos.
Esto conserva las ventanas anteriores y agrega siempre el corte común en $S$ cuando corresponde.

**Identidad graduada.** Para completar la identificación del polinomio, contemos las partes.
Si un piso tiene suma $w=W-v$ y $c$ partes $a$, su numerador planar vale
$$1-\sum_a y^{w-a}+(c-1)y^w.$$
Se obtiene sumando los rectángulos de su escalera.
El piso está desplazado $v-1$ grados.
Así su contribución a $(1-y)^2H$ depende de las partes y de $v$.
Después de sumar, el coeficiente de cada parte depende sólo de su tamaño,
pues $w+v-1=W-1$.

Como $G≥H$, el rayo mayor es una recta máxima de $Q$.
La suma de todos los pisos vale $kG+\binom k2$.
También cuenta los pares fuera de esa recta principal, incluyendo parejas con un solo extremo allí.
Por unicidad, equivale a $\sum_{L\ne L_0}\binom{|L|}2$.
Cada secundaria ya contribuyó sus partes $2,\ldots,|L|-1$.
Para alcanzar el total falta exactamente una unidad por secundaria.
Podemos pues atribuirle las partes $1,\ldots,|L|-1$.

Multipliquemos ahora la suma de pisos por $1-y$.
Los términos iniciales de los pisos dan $1-y^k$.
Para cada secundaria, sus partes dan $-y^{W-|L|}+y^{W-1}$ por telescopaje.
El coeficiente total en $W-1$ resulta $\sum_{L\ne L_0}|L|-k=\sum_x(d^Q_x-1)$.
Aquí $d^Q_x$ cuenta las rectas de $Q$ incidentes en $x$.
El último coeficiente, en $W$, queda determinado por anulación en $y=1$.
Estos son precisamente los coeficientes del [numerador de incidencia](SEMILINEAL.md) de $Q$.
La proyección ya comprobada permite pegar cualquier multiplicidad de $p$.
Dilatar todo el núcleo admite cualquier peso exterior común. $\square$

**Cota geométrica explícita.** Los $Gk$ pares que tocan al rayo mayor determinan rectas exteriores.
Cada una contiene a lo sumo $H-1$ de esos pares.
Así $e≥Gk/(H-1)$.
La condición explícita implica $e-kS≥kH/2$.
Como $k≥H-1$, este margen cubre $\lfloor k/2\rfloor+\binom J2+J-1$.
Para $H≥3$ también implica $G-S≥H$.
Así se cumplen ambas hipótesis. $\square$

**Control numérico.** `banda_rayos.py` construye incidencias transversales y añade puntos ordinarios sobre el rayo máximo.
Verifica las parejas, cada cruce de pisos, la proyección y el polinomio de $Q$.
Controló 15 geometrías con 1.077 pisos y 77.019 incidencias punto-recta.

## Cualquier ancho residual y relleno de las bandas

La primera condición del teorema puede eliminarse.
Además pueden asignarse rectas exteriores a las bandas de rayos.
Esto reduce las necesidades restantes y libera área para D′.

Ordenemos los $g_i$ en orden no decreciente.
El ancho residual $K'=G-S$ satisface siempre $K'≥1$.
Para el rayo $g$, elijamos intervalos disjuntos, salvo extremos, dentro de $[0,g-1]$.
Cada intervalo $[x,x+a]$ recibe $1+2t$ rectas exteriores distintas, todas de longitud $a+1≥3$.
Exigimos $t(a+1)≤x$.
Cada recta se asigna como máximo una vez.
Sea $D$ el multiconjunto de longitudes restantes, incluyendo las rectas ordinarias.
Sea $J'=\max(\{d-2:d\in D\}\cup\{0\})$.
El nuevo balance es
$$b''=e+\sum_i\binom{g_i}{2}-kS
       +\sum_{L\text{ asignada}}\left(\binom{|L|}{2}-1\right).$$
Para $J'>0$, basta $b''≥\lfloor k/2\rfloor+\binom{J'}2+J'-1$.
Cuando $J'=0$, se llenan los pisos restantes con unidades.
Estas afirmaciones incluyen las bandas sin ninguna recta asignada.

**Distribución de las partes.** El primer salto recorre $h=g-1,\ldots,0$.
En la zona libre $[h,S]$, agregamos todos los cortes enteros inicialmente.
Para un intervalo asignado, pongamos $u=t(a+1)$.
Durante los pisos $h=u+a-1,\ldots,u$, sustituimos unidades consecutivas por una sola parte.
La parte termina en $x+a$ y mide sucesivamente $1,\ldots,a$.
Siempre cabe porque $u≤x$.
Al extenderla hacia la izquierda sólo eliminamos cortes anteriores.
Los cortes nuevos de la banda inicial provienen exclusivamente del movimiento de $h$.
El corte previo en $h+1$ los cubre.

Quedan los pisos $h=u-1,\ldots,0$ dentro del intervalo.
Los agrupamos en $t$ bloques de $a+1$ pisos consecutivos.
En cada bloque las partes dentro del intervalo son $(a-j,j)$, para $j=0,\ldots,a$.
Omitimos las partes cero.
El corte interior se desplaza una unidad hacia la izquierda durante cada bloque.
Los extremos del intervalo se conservan siempre que sean interiores de la composición.
Entre bloques, el intervalo ocupa una sola parte.
Así, cada bloque paga exactamente otras dos rectas de longitud $a+1$.
El primer recorrido pagó una recta de esa longitud.
Nada cambia fuera de estos intervalos, por lo cual los pagos son independientes.

Al cambiar de rayo, todo corte nuevo de la banda pertenece a $[g_{\rm nuevo}-1,S]$.
En el piso anterior, todos los cortes desde $g_{\rm anterior}-1$ seguían presentes.
El orden creciente garantiza la inclusión necesaria.
La proyección mantiene la cota del primer salto porque los intervalos sólo alteran cortes posteriores.
Así obtenemos todas las partes de los rayos y de las rectas asignadas.

**D′ con un bloque angosto.** Usamos las necesidades de las exteriores restantes.
Siempre $J'<k$ porque cada exterior corta el rayo máximo en hasta un punto.
La primera oferta de D′ en el nivel $i$ es
$$h_i=k-(i+1-K')^+≥k-i.$$
En efecto, el índice de la última fila inicial consultada es $J'$.
Hay $K'$ filas completas y luego una fila de cada longitud decreciente.
La fórmula de compresión de D′ da la igualdad.

Fijemos $i≥2$ activo después de una o más rondas.
Sea $c$ el número de ofertas regulares previas bajo $k$ en ese nivel.
Sea $\delta=\#\{d\in D:d≥i+1\}≥1$.
Las necesidades de los dos niveles adyacentes difieren por $\delta-c$.
Supongamos $c≥\delta$.
Además de la primera ronda, quedan al menos las últimas $\delta-1$ ofertas inferiores a $k$.
Con $r$ de esas rondas pendientes, aún hacen falta $(i+1)r$ filas.
Una oferta inferior a $k$ tiene a lo sumo $h_i+i$ filas disponibles.
El argumento de vida de D′ da entonces una oferta de al menos $(i+1)r-i$.
Como aún queda necesidad positiva, resulta
$$R_i≥k-i+1+(\delta-1)+(i+1)\binom{\delta-1}{2}.$$
En cambio, las $\delta$ exteriores restantes verifican la misma cuenta de incidencias anterior:
$$R_i≤k+\binom\delta2-i\delta.$$
La diferencia entre las dos cotas es $1+i\binom\delta2>0$.
Luego $c<\delta$, y persiste la desigualdad estricta necesaria.
En la primera ronda las necesidades positivas ya decrecen estrictamente.
La demostración de desperdicio, las reservas y la existencia de ofertas usan solamente $J'<k$ y el balance.
En particular, si queda alguna fila completa, las $k-1$ longitudes inferiores existen originalmente.
La amortización correspondiente sigue valiendo para todo $K'≥1$.
Así se obtienen las cadenas residuales bajo el margen indicado.

Finalmente, el cálculo del numerador usa solamente la partición en recta principal y secundarias.
No depende de que la recta principal sea máxima entre todas las rectas de $Q$.
Por tanto también cubre $G<H$. $\square$

**Control.** `banda_rellena.py` construye las incidencias, todos los pisos y ambas sucesiones de cortes.
Compara los numeradores graduados completos.
Cubrió 49 geometrías, 8.790 pisos y 3.672 asignaciones.
El ancho residual era pequeño en 22 geometrías, incluyendo nueve con ancho uno.
Antes de asignar las rectas, faltaba presupuesto en 34 casos.
