# Reparto global de incrementos entre centros del mismo peso

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Sea $N$ simple de rango tres con dos conjuntos disjuntos de puntos que lo cubren.
Los $m\ge2$ centros de $T$ tienen peso común $a$.
Los $n\ge1$ exteriores de $Q$ tienen peso común $w$.
Ambos pesos son enteros positivos sin restricción relativa.
Ninguna recta que toque $Q$ contiene dos centros.
Llamamos rectas de $Q$ a las de su restricción, incluidas las parejas.
Una recta tiene color uno si en $N$ contiene un centro y cero en otro caso.
Escribimos $b$ para el número de rectas de $Q$ y $b_1$ para el de color uno.

**Teorema candidato.** Supongamos
$$m\ge\min(n-1,b_1).$$
El vector $h$ del dual de la expansión ponderada es una O-sucesión pura
en cada uno de los siguientes casos.

1. Las rectas de $Q$ de tamaño al menos tres son todas de un color.
   Las parejas pueden tener cualquier color. También se admite que no haya rectas grandes.
2. Ambos colores tienen rectas de tamaño al menos tres. Sean $K\ge K'$ los máximos
   por color y $M$ el segundo mayor tamaño global, con multiplicidad.
   Con $J=K+K'-3$ y $L=K-M$ basta
   $$
    b\ge\lfloor(n-1)/2\rfloor+\binom{J+1}2-\binom{L+1}2. \tag{1}
   $$
   En particular basta $n\ge J(J+1)$.

Admitimos rango tres dentro de $T$. El teorema no limita el número de rectas que
pueden pasar por un mismo centro. Aprovecha que se pueden intercambiar sus incrementos.
En [Columnas de rayos](COLUMNAS_RAYOS.md) se conservaban los de cada centro.

## 2. Una condición suficiente

Consideramos filas $s=1,\ldots,n$ de incrementos enteros no negativos.
La suma de la fila es $n-s$. Se exige que cada prefijo de columnas pierda cero
o una unidad de una fila a la siguiente.
Hay exactamente $m$ columnas de color uno y se admiten columnas adicionales de color cero.
En todas las filas y columnas de un color en conjunto pedimos como entradas positivas
una copia de $1,\ldots,l-1$ por cada recta de ese color y tamaño $l$.

Esto basta por el argumento de [Columnas de rayos, §2](COLUMNAS_RAYOS.md)
y [Extensión de centros, §2](EXTENSION_CENTROS.md). Damos el detalle.
En la fila $s$ se reemplaza cada incremento $g$ de color $e$ por $ea+wg$.
Se omiten las partes nulas. La suma es $D_s=ma+(n-s)w$.
Cada corte propio $c$ define el rectángulo $[0,c)\times[0,D_s-c)$ en exponentes enteros.
La unión de esos rectángulos ocupa las alturas $(s-1)w,\ldots,sw-1$.
El mismo prefijo en la fila anterior da un corte entre $c$ y $c+w$.
Sigue siendo propio y cubre el rectángulo. Hay al menos dos partes positivas.
Los maximales de cada losa tienen grado $ma+nw-3$.

Al borrar los exteriores en un orden real se obtiene una contracción por exterior.
Las partes de esa contracción son las masas restantes de sus rectas incidentes.
Hay una por cada centro, que parte de base $a$.
Al recorrer una recta de color uno con $l$ exteriores, aporta al centro
incrementos $l-1,\ldots,0$. Sin centro se omite el último cero.
Las demás partes con centro sin incremento quedan determinadas por haber $mn$
partes con centro en total. Así coincide el multiconjunto global de partes.
Para partes positivas $d_1,\ldots,d_h$ de suma $D_s$, la serie de la escalera satisface
$$
 (1-t)^2 H=1-\sum_j t^{D_s-d_j}+(h-1)t^{D_s}.
$$
El factor de la losa es $t^{(s-1)w}(1+\cdots+t^{w-1})$.
Como $D_s+(s-1)w$ es constante, coincide la suma de las series de contracción
con esos factores. Por la partición según el primer exterior del soporte generador,
queda añadir la serie de $T$ desplazada por $nw$.

Si $T$ tiene rango dos no resta nada.
En rango tres usamos [el caso simple](../../continuacion-2026-11-27/informe.md)
con cada celda dilatada a un cubo de lado $a$, a partir de la altura $nw$.
La dilatación da la serie correcta por la expansión uniforme y sus maximales tienen
el grado indicado. Antes de dilatar, toda proyección tiene grado a lo sumo $m-3$.
Cabe en la escalera de $m$ unos. Al dilatar cabe en la última fila, de $m$ partes $a$.

## 3. De cadenas de un color a columnas

Para cada color $e$ pedimos cadenas de etiquetas enteras positivas estrictamente
decrecientes. La suma de las etiquetas en posición $i\ge1$ de ese color debe ser
$$
 R_i^e=\sum_{C\text{ de color }e} (|C|-1-i)^+.
$$
Los términos ausentes valen cero. Cada etiqueta requiere una capacidad al menos igual
a su valor, dos capacidades para la primera etiqueta de cada cadena.
Todas las capacidades usadas son distintas y pertenecen a $1,\ldots,n-1$.

En la fila $s$, cada cadena con primera etiqueta al menos $s$ pide un bloque de tamaño
uno más el número de etiquetas suyas mayores o iguales a $s$.
La suma de esos tamaños es a lo sumo $n-s$ por las capacidades.
La cantidad de bloques de tamaño al menos $i+1$ de color $e$, sumada sobre las filas,
es $R_i^e$. Por diferencias se cumplen los pedidos de cada tamaño desde dos.

Usamos $n-1$ posiciones fijas. En la primera fila cada bloque de tamaño $h$
ocupa una posición principal con valor $h$ y reserva $h-1$ posiciones vacías
inmediatamente a su derecha. Las posiciones sobrantes valen uno.
Un bloque pierde a lo sumo una unidad por paso.
Si hay pérdidas, cada bloque afectado salvo el último coloca la unidad perdida
en una posición suya todavía sin usar. El último la elimina.
Una principal reducida a uno queda como unidad suelta.
Si no hay pérdidas, quitamos una unidad suelta. Existe por la cota de la fila siguiente.
Cada prefijo pierde cero o uno. Ninguna posición se vuelve a ocupar tras vaciarse.

Las apariciones de uno suman $b$ porque el peso de todas las entradas es
$\binom n2=\sum_C\binom{|C|}2$ y ya se cumplieron las mayores.
En cada principal exigimos para su primer uno el color de la cadena.
Este uno existe porque la primera etiqueta no supera $n-2$.
Hay suficientes unos por color, pues cada cadena usa al menos una aparición de dos.
En cada posición los unos forman un intervalo. Asignamos los colores de los demás
unos hasta completar $b_1$ de color uno, con a lo sumo un cambio por intervalo.
En una principal empezamos por su color obligado.
Esto es posible distribuyendo cualquier número entre cero y la suma de las
capacidades restantes de los intervalos.

Para realizar un cambio entre dos unos sustituimos la posición por dos columnas contiguas.
Si el prefijo anterior pierde cero en ese paso, la unidad pasa de izquierda a derecha.
Si pierde uno, pasa de derecha a izquierda. El prefijo intermedio pierde uno o cero,
respectivamente. Fuera del paso de cambio se conserva la regla porque la otra columna
está vacía en ambas filas. Así cada posición usa a lo sumo una columna de color uno.
Cada una de estas columnas contiene algún uno. Por tanto se usan hasta $\min(n-1,b_1)$.
Agregamos columnas de incrementos nulos hasta tener $m$ de color uno.

Si $Q$ es colineal con $n\ge3$, basta la cadena $n-2,\ldots,1$ del color de su recta.
Si no hay rectas de tamaño al menos tres, no hacen falta cadenas.
En adelante $Q$ tiene rango tres y hay algún tamaño al menos tres.

## 4. El algoritmo de pagos

Adaptamos [D′, §§2 y 3](../../continuacion-2026-11-27/informe.md).
Ordenamos los colores con alguna recta grande por tamaño máximo decreciente.
Sea $K$ el mayor tamaño y $M$ el segundo global. Definimos $L=K-M$.
Si sólo hay un color con rectas grandes, ponemos $J=K-2$.
Si hay dos, usamos el $J$ de §1. En ambos casos probaremos suficiencia de (1).

La demanda inicial del color $e$ en el nivel $i$ es $R_i^e$.
Llamamos $p_e$ al último nivel con demanda positiva, o cero si no queda.
Atendemos una vez cada color en el orden indicado y luego cualquier color pendiente.
Las capacidades libres se ordenan como $f_0>f_1>\cdots$.

- Sea $p=p_e>0$ y sean $\nu_i$ los restos del color elegido.
  Se necesita $f_p$. Ponemos $u_i=f_p+p-i$ para $0\le i\le p$.
- Elegimos el mayor prefijo $1,\ldots,q$ con $\nu_i\ge u_i$.
  Pagamos $u_i$ en ese prefijo. Si $q>0$ retiramos $f_0,\ldots,f_q$.
- En los niveles restantes, de $p$ a $q+1$, pagamos el resto de cada uno.
  Retiramos la menor capacidad libre suficiente por pago, dos veces si es el primero
  de la cadena, es decir, el nivel uno. Llamamos reservas a estas capacidades.
- Los pagos ordenados por nivel creciente forman una cadena. Restamos lo pagado
  y actualizamos $p_e$.

### 4.1. Decrecimiento

Supongamos que las rondas previas fueron posibles. Para un nivel $i\ge2$ todavía
positivo, sea $B$ el número de rectas de su color con tamaño al menos $i+2$.
Si se hicieron $c$ rondas de ese color, la diferencia $\nu_{i-1}-\nu_i$ es el número
de rectas de ese color de tamaño al menos $i+1$ menos $c$, pues ambos niveles
fueron regulares en esas rondas. Probamos $c<B$.

Para el primer color se tiene
$$R_i^e\le n-(i+1)B+\binom B2.$$
En efecto, las repeticiones de puntos en esas $B$ rectas se acotan por sus pares.
Para el segundo color, contando fuera de una recta máxima del primero, se tiene
$$R_i^e\le n-K-iB+\binom B2.$$
El primer pago regular en el nivel fue $n-1-i$ para el primer color
y al menos $n-K-i$ para el otro. La primera ronda retiró a lo sumo $K-1$
capacidades y $f_p+p$ es al menos el número de capacidades libres.
Si $c\ge B$, en los $B-1$ pagos siguientes se pagan en total al menos
$$ B-1+(i+1)\binom{B-1}2.$$
En efecto, cuando faltan $d$ de esos pagos se requieren al menos $(i+1)d$
capacidades libres, luego $u_i\ge1+(i+1)(d-1)$.
En ambos colores la suma con el primer pago ya alcanza la cota superior de $R_i^e$.
Es una contradicción.

Así los restos positivos decrecen estrictamente, sin ceros intermedios.
La primera salida tiene resto inferior a su oferta. Como las ofertas decrecen de uno
en uno, cada salida cabe en su $f_i$ y en el nivel uno también en $f_0$.
Elegir la menor capacidad suficiente conserva una asignación por intercambio.
Los pagos de la ronda decrecen estrictamente. Sólo falta justificar $f_p$.

### 4.2. La reserva inicial exacta

Al empezar cualquier ronda pendiente hay a lo sumo $J-p$ reservas.
En efecto, cada nivel desaparecido aporta a lo sumo una, excepto el nivel uno
de un color terminado, que puede aportar dos. A lo sumo un color ha terminado.
El sumando adicional ya figura en $J$ cuando hay dos colores.
Además $J\le n-2$ porque dos rectas distintas tienen a lo sumo un punto en común.
En particular, la primera ronda dispone de $f_p$.

En esa ronda los $L$ niveles superiores, de $K-2$ a $M-1$ en orden descendente,
tienen necesidades $1,\ldots,L$. Si $L>0$, la oferta en $M-1$ es $n-M>L$.
Por tanto esos niveles salen. Ocupan exactamente las capacidades $1,\ldots,L$
en ese orden. Si el nivel uno sale dos veces, sólo contamos aquí su primera reserva.
Las $L$ reservas iniciales no reciben cargos entre sí en la cuenta siguiente.

### 4.3. La cota de desperdicio

Supongamos una primera ronda fallida, con $r\le p$ capacidades libres.
Ponderamos doble el nivel uno. La demanda ponderada inicial más $b$ es $\binom n2$,
por la suma $1+\cdots+(l-1)$ de cada recta. Sea $W$ la capacidad retirada menos
lo pagado con esa ponderación. Sea $X$ la cantidad de pares de una reserva
y una capacidad libre mayor. Toda capacidad menor que una libre está libre o reservada.
De ahí
$$
 \text{demanda ponderada restante}=\binom{r+1}2+X+W-b.
$$

Una ronda con $q>0$ desperdicia en su tramo regular
$1+\sum_{i=0}^q(f_i-u_i)$. La unidad inicial cuesta en total hasta
$\lfloor(n-1)/2\rfloor$, pues cada una requiere retirar dos capacidades.
Los $f_i-u_i$ huecos entre $f_i$ y $f_p$ son reservas previas.
Les cargamos una unidad a cada una, asociada con $f_i$.
Una salida que paga $v$ con capacidad $d$ carga una unidad a cada reserva de $[v,d)$.
En efecto, todas esas capacidades estuvieron reservadas, por minimalidad de $d$
y porque ninguna retirada regular dejó libre una capacidad mayor.
Los cargos de cada reserva usan capacidades mayores distintas.

Numeremos las reservas por orden de retiro desde $\ell=1$.
Para la reserva $\ell$ consideremos la primera ronda posterior en la que quedan
a lo sumo $p'$ capacidades libres mayores que ella, donde $p'$ es el número
de niveles activos del color atendido en esa ronda. La fallida garantiza su existencia.
Antes de esa ronda sólo las salidas podían cargar la reserva, incluso dentro
de la ronda donde nació. En efecto, un cargo regular exigiría $f_{p'}$ menor
que la reserva. Si al comienzo de la ronda elegida había $z'$ reservas, hubo hasta
$z'-\ell$ cargos anteriores, o hasta $z'-L$ para una de las iniciales.
A partir de entonces hay hasta $p'$ capacidades mayores, contando también
las que aporten a $X$. Como $z'+p'\le J$, se obtiene
$$
 W+X\le\lfloor(n-1)/2\rfloor+\sum_{\ell=1}^{J-p}(J-\ell)
       -\binom L2
 =\lfloor(n-1)/2\rfloor+\binom J2-\binom p2-\binom L2.
$$
La fallida viene después de la ronda inicial, luego $p\le J-L$.
La demanda ponderada restante es a lo sumo
$\lfloor(n-1)/2\rfloor+\binom J2+p-\binom L2-b\le0$ por (1).
Es imposible. Cada ronda retira capacidades, por lo que se termina.
Esto prueba la condición suficiente de §3.

## 5. Cuando basta un color para los tamaños grandes

Mostramos que (1) es automática con $J=K-2$.
Con $H=M-2$ su término después del piso es
$$
 \binom{J+1}2-\binom{L+1}2=H(K-M)+\binom{H+1}2\le K^2/2-K.
$$
La última cota también sale de $\binom{K-1}2\le K^2/2-K$.
Usamos tres estimaciones sobre $b$.

- $b\ge n$ por la matriz de incidencia de puntos por rectas.
  Su producto por su traspuesta es la matriz de unos más una diagonal
  estrictamente positiva, pues cada punto pertenece a dos o más rectas.
- $b\ge(K-1)(M-1)+2$ por los pares que unen las dos rectas mayores
  fuera de su posible intersección. Cada par da una recta distinta.
- $b\ge 1+K^2(n-K)/(n-1)$. Fijemos una recta máxima.
  Para cada otra que la corte, sea $d$ su número de puntos fuera de ella.
  Entonces $\sum d=K(n-K)$ y $\sum d(d-1)\le(n-K)(n-K-1)$.
  Cauchy da la cota.

Si $n\le2K$ usamos la segunda con $\lfloor(n-1)/2\rfloor\le K-1$
y $H(K-M)+\binom{H+1}2\le H(K-1)$.
Para $2K\le n\le K^2$ la tercera da
$b-n/2\ge1+K^2(1-K/n)-n/2$.
Esta función es cóncava y en ambos extremos vale $1+K^2/2-K$.
Para $n\ge K^2$ basta la primera cota. Esto termina la prueba.
La primera cota prueba también el caso particular de §1 para dos colores.

## 6. Límite

La desigualdad (1) paga una cota superior de desperdicio.
Por ejemplo, en un plano proyectivo de orden $q$ con ambos colores presentes
en las rectas y $q$ grande, $J=2q-1$, $L=0$ y $b=n=q^2+q+1$.
La estimación deja de servir. Esto no descarta las cadenas.
Tampoco se resolvió el caso de pocos centros por este argumento.

## 7. Control

[Programa](control_reparto_global_de_incrementos.py) y [registro](reparto_global_de_incrementos.log).
El programa enumera familias de subconjuntos de tamaño al menos tres sin pares
repetidos sobre uno a siete puntos. Completa con parejas, conserva los perfiles
de tamaños y reparte los colores por tamaño con todas las multiplicidades.
En los 749 perfiles cubiertos comprueba los incrementos, los prefijos y la cota de columnas.
Comprueba además la serie para centros colineales, uno distinto por recta marcada
y al menos dos en total, con $(a,w)=(3,7),(11,2)$.
Deja fuera 107 perfiles por (1).
Como dato adicional, en los perfiles de planos proyectivos de órdenes
$2,3,5,7,11,13$ obtiene columnas para cada cantidad de rectas marcadas,
incluso donde (1) no alcanza. La prueba candidata es a mano.

[Revisión independiente](REVISION_REPARTO_GLOBAL_DE_INCREMENTOS.md).
