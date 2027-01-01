# Quitar descensos de una unidad con centros de peso grande

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Conservemos el marco de [Sincronizar columnas](SINCRONIZAR_COLUMNAS_EXTERIORES.md), SCE.
Sea $N$ de rango tres sin lazos, con la simplificación ponderada por las multiplicidades.
Los puntos de una recta $A$ son los centros.
Los $e\ge1$ exteriores tienen peso común $b\ge1$.
Los centros pueden tener pesos positivos arbitrarios.
Un centro es simple si todas sus rectas distintas de $A$ tienen dos puntos.
Elijamos un centro $p$ y llamemos transversales a las rectas que lo evitan.
Sea $U$ el número de parejas exteriores cuya recta es transversal.

**Teorema candidato QDU1 a mano.**
Si hay al menos $U$ centros simples de peso al menos $b$ distintos de $p$,
el vector $h$ de independientes de $N^*$ es una O-sucesión pura.
No se requiere que se repitan los pesos ni se acota el número de caídas.
En el §4 reducimos la reserva permitiendo operaciones simultáneas.

En particular bastan $2\binom e2+1$ centros de peso al menos $b$.
En efecto $U\le\binom e2$ y hay a lo sumo $\binom e2$ centros no simples.
Cada uno de ellos utiliza una pareja exterior que no utiliza ningún otro.

SCE1 ya permite centros simples de peso $b$.
Aquí sirven pesos mayores aunque no generen aritméticamente el peso exterior.
La construcción emplea piezas en forma de L para transferir un cuadrado de lado $b$.

## 2. Las listas y el tablero

Usamos [Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2, sin hipótesis de cota.
Ponemos último el rayo $A\setminus\{p\}$ de masa $D$.
Los otros rayos son las rectas por $p$ sin el propio punto.
Cada exterior da una columna de ancho $b$ dentro de la franja de su rayo.
Elijamos cualquier orden de los rayos exteriores y numeremos las columnas desde uno.
Sea $E_i$ la cantidad de exteriores en rayos posteriores al de la columna $i$.
Las alturas del tablero son $D+bE_i$.
Por parejas entre rayos,
$$
                E_1\ge\cdots\ge E_e=0,\qquad \sum_i E_i=U.
$$

Escribamos $[r]=1+t+\cdots+t^{r-1}$ para $r>0$ y $[0]=0$.
Por SCE, §2, cada centro $x\ne p$ da una lista de longitud $e$.
Su base $d$ es el peso de $x$.
Por cada transversal suya con $h$ exteriores incluye los incrementos $0,1,\ldots,h-1$.
Los centros simples dan listas de ceros.
Cada transversal sin centro da otra lista de base cero.
Lleva los mismos incrementos según su cantidad de exteriores y se completa con ceros.

Ahora ordenemos cada lista en forma decreciente en sentido amplio.
Para las entradas $v_1,\ldots,v_e$ se cumple
$$
                  v_e=0,\qquad v_i-v_{i+1}\in\{0,1\}\quad(i<e).
$$
En efecto, cada valor positivo viene acompañado de todos los menores.
La suma de las entradas de todas las listas es $U$, pues cada pareja aporta una unidad.
Para obtener el resultado basta marcar el tablero con el histograma
$$
                   \sum_{\text{listas}}[b]\sum_{i=1}^e[d+bv_i].
$$
La edad es la distancia a una marca alcanzable más próxima, avanzando arriba o a la derecha.

## 3. Construcción y prueba de QDU1

Reservemos $U$ centros simples de peso al menos $b$, distintos de $p$.
Empecemos por los demás centros simples distintos de $p$.
Cada uno da una capa de su altura en las $e$ columnas.
Se marca la esquina superior derecha de cada rectángulo.

Procesemos después, en cualquier orden, las listas con alguna entrada positiva.
Cada una empieza desde una base horizontal.
Para la lista de base $d$ pongamos en la columna $i$ un rectángulo de altura $d+bv_i$.
Se marca su esquina superior derecha.
Un rectángulo de altura cero se omite.

### Restablecer una base horizontal

Mientras queden incrementos positivos, sea $i$ la primera posición con $v_i-v_{i+1}=1$.
Usemos un centro reservado todavía disponible y llamemos $c$ a su peso.

* Agreguemos una capa de altura $c$ en todas las columnas salvo la $i$.
  En esta agreguemos solo $c-b$.
* En cada columna salvo la $i$ marquemos la esquina superior derecha del añadido.
* Bajemos $v_i$ en una unidad.

Como $i$ era el primer descenso, la lista conserva sus saltos en $\{0,1\}$.
Las alturas alcanzadas son una constante común más $bv_j$ en la columna $j$.
Por tanto las cimas se mantienen en orden decreciente con saltos a lo sumo $b$.
Al quitar todos los incrementos se obtiene de nuevo una base horizontal.
Para las listas en conjunto hacen falta exactamente $U$ pasos.

En las columnas $i,i+1$ los añadidos tienen la misma cima.
Dirijamos sus celdas a la única marca de ese par de añadidos.
El histograma asignado en ellos es
$$
         [b][c]+t^b[b][c-b]=2[b][c]-[b]^2 .
$$
La identidad vale también para $c=b$.
En las demás columnas se asigna la propia esquina superior derecha.
Esta capa aporta por tanto $e[b][c]-[b]^2$.

### Escalera superior

Después de todas las listas se alcanza exactamente la altura $D$ en cada columna.
Cada base positiva se usó una vez y cada incremento agregado fue cancelado.
Añadamos $E_i$ cuadrados regulares de lado $b$ en la columna $i$, uno sobre otro.
Se marca su esquina superior derecha.
Así se completa el tablero con las $U$ contribuciones $[b]^2$ que faltaban.

### Contactos horizontales y verticales

Cada celda se dirige a la esquina superior derecha de su rectángulo.
La excepción es la parte izquierda de una L, que usa la marca de la parte derecha.
Basta que la suma de coordenadas del destino no disminuya al subir ni al avanzar a la derecha.
En efecto, toda marca se dirige a sí misma.
Así la distancia al destino asignado es mínima entre todas las marcas alcanzables.

Dentro de una columna, al avanzar a la derecha se mantiene el destino.
Consideremos el cruce a la columna siguiente.
Desde la parte izquierda de una L se entra en la parte derecha de la misma pieza.
En otro caso la abscisa del destino aumenta al menos $b$.
En las capas y listas previas a la escalera, la base en cada paso es no creciente hacia la derecha.
Así la celda de llegada pertenece al mismo paso o a uno posterior.
La cima de ese paso baja a lo sumo $b$ al avanzar una columna.
La ordenada del destino puede por tanto bajar a lo sumo $b$.
En la escalera superior cada cuadrado tiene altura $b$.
Su esquina supera la fila considerada en menos de $b$ unidades.
Esto también protege el cruce en la escalera.

Al subir, solo se requiere cuidado cuando salimos de la parte izquierda de una L.
Su destino está una columna más a la derecha y su ordenada es la de la cima.
En el paso siguiente hay dos posibilidades si seguimos procesando esa lista.

* La columna recibe altura $c'\ge b$ y su propia marca.
  La ganancia vertical compensa el cambio horizontal.
* Recibe otra parte izquierda.
  El destino sigue en la columna siguiente y no baja.

En la construcción con un descenso por paso no se da la segunda posibilidad.
Si la lista termina, el último descenso era necesariamente el primero, entre las columnas uno y dos.
En efecto, antes del último paso la suma de incrementos es uno.
La primera columna de la lista siguiente recibe altura al menos $b$, porque empieza con un incremento positivo.
Si se pasa a la escalera final se tiene $E_1\ge1$, ya que hubo al menos un descenso.
También entonces la altura siguiente es al menos $b$.
Los demás cruces verticales conservan o aumentan ambas coordenadas del destino.

Esto justifica todas las edades asignadas y prueba QDU1. $\square$

## 4. Descensos simultáneos

Para una lista no nula llamemos activos a los índices de descenso.
En cada paso podemos procesar todos los activos cuyo índice anterior no sea activo.
La posición uno no tiene anterior.
Los pares de columnas seleccionados son disjuntos.
Cada descenso procesado desaparece si estaba en la posición uno.
En otro caso se traslada una posición a la izquierda.
Así se conservan los saltos en $\{0,1\}$.
La última operación de una lista tiene un único descenso, en la posición uno.
Los contactos del §3 siguen valiendo y cada par procesado deja un cuadrado pendiente.
Solo se consume un centro simple por paso.

Si los índices activos iniciales son $i_1<\cdots<i_l$, bastan $i_l+l-1$ pasos.
Para verlo, numeremos los descensos en ese orden.
El primero avanza siempre hasta salir.
Mientras exista el descenso $j$, su posición después de $t$ pasos es a lo sumo
$$
                              i_j+j-1-t.
$$
Se demuestra por inducción en $t$.
Si avanza, se resta uno de ambos lados.
Si no puede avanzar, su posición supera en uno la del descenso anterior.
La cota para ese descenso antes del paso es $i_{j-1}+j-2-t$.
Sumando uno y usando $i_{j-1}\le i_j-1$ se obtiene la cota requerida después del paso.
Esto prueba la estimación.

Por tanto en QDU1 se puede sustituir $U$ por la suma sobre las listas no nulas de
$$
                        \min\left(\sum_i v_i,\ i_l+l-1\right).
$$
Cada lista se puede procesar de una u otra manera según el menor de ambos números.
Los centros reservados que finalmente no se necesiten se ponen al principio.
La cantidad de pasos se conoce antes de colocar las marcas.

## 5. Control numérico

El [programa](control_quitar_descensos_de_una_unidad.py) forma geometrías de rango tres.
Designa rectas con al menos dos exteriores y completa las parejas restantes.
Calcula el objetivo por rampas sobre todas las transversales.
Compara con las distancias mínimas obtenidas por recurrencia sobre las dos vecinas de cada celda.
Incluye los dos protocolos de los §§3 y 4 y cinco pesos exteriores entre uno y ocho.

En el [registro](quitar_descensos_de_una_unidad.log) se comparan 360 ejemplos, con 3 130 183 celdas.
Hubo 5 959 pasos, de los cuales 593 quitaron más de un descenso.
Las comparaciones coinciden.
Es un control ilustrativo de una prueba a mano.
